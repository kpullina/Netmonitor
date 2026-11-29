package edu.lab.cellreader;

import android.Manifest;
import android.app.Activity;
import android.content.*;
import android.content.pm.PackageManager;
import android.os.*;
import android.telephony.*;
import android.widget.*;
import java.util.*;
import java.io.*;
import java.nio.charset.StandardCharsets;

public final class Reader extends Activity {
    private TextView output;
    private Button save;
    private String csv;
    @Override public void onCreate(Bundle state) {
        super.onCreate(state);
        LinearLayout body=new LinearLayout(this);
        body.setOrientation(LinearLayout.VERTICAL);
        body.setPadding(28,72,28,32);
        Button read=new Button(this);read.setText("Получить CellInfo");body.addView(read);
        save=new Button(this);save.setText("Сохранить CSV для карты");body.addView(save);
        ScrollView scroll=new ScrollView(this);body.addView(scroll);output=new TextView(this);scroll.addView(output);
        setContentView(body);save.setEnabled(false);
        read.setOnClickListener(v->{
            if(checkSelfPermission(Manifest.permission.ACCESS_FINE_LOCATION)!=PackageManager.PERMISSION_GRANTED)
                requestPermissions(new String[]{Manifest.permission.ACCESS_COARSE_LOCATION,Manifest.permission.ACCESS_FINE_LOCATION},1);
            else observe();
        });
        save.setOnClickListener(v->startActivityForResult(new Intent(Intent.ACTION_CREATE_DOCUMENT)
          .setType("text/csv").addCategory(Intent.CATEGORY_OPENABLE).putExtra(Intent.EXTRA_TITLE,"android_cells.csv"),2));
    }
    @Override public void onRequestPermissionsResult(int code,String[] perms,int[] results){
        super.onRequestPermissionsResult(code,perms,results);
        if(code==1 && checkSelfPermission(Manifest.permission.ACCESS_FINE_LOCATION)==PackageManager.PERMISSION_GRANTED) observe();
        else output.setText("Нет разрешения на точное местоположение.");
    }
    private void observe(){
        csv=null;save.setEnabled(false);
        try{
            TelephonyManager tm=getSystemService(TelephonyManager.class);
            List<CellInfo> list=tm==null?null:tm.getAllCellInfo();
            if(list==null||list.isEmpty()){output.setText("Android не предоставил наблюдений.");return;}
            StringBuilder view=new StringBuilder(), rows=new StringBuilder("radio;mcc;mnc;area;cid;lat;lon;description\n");
            int valid=0;
            for(CellInfo info:list){
                String net,mcc,mnc;int area;long cid;
                if(info instanceof CellInfoGsm){
                    CellIdentityGsm id=((CellInfoGsm)info).getCellIdentity();
                    net="G";mcc=id.getMccString();mnc=id.getMncString();area=id.getLac();cid=id.getCid();
                }else if(info instanceof CellInfoLte){
                    CellIdentityLte id=((CellInfoLte)info).getCellIdentity();
                    net="L";mcc=id.getMccString();mnc=id.getMncString();area=id.getTac();cid=id.getCi();
                }else if(info instanceof CellInfoWcdma){
                    CellIdentityWcdma id=((CellInfoWcdma)info).getCellIdentity();
                    net="W";mcc=id.getMccString();mnc=id.getMncString();area=id.getLac();cid=id.getCid();
                }else if(info instanceof CellInfoNr){
                    CellIdentityNr id=(CellIdentityNr)((CellInfoNr)info).getCellIdentity();
                    net="N";mcc=id.getMccString();mnc=id.getMncString();area=id.getTac();cid=id.getNci();
                }else{view.append("Другой тип CellInfo\n");continue;}
                if(mcc==null||mnc==null||area==Integer.MAX_VALUE||cid==Long.MAX_VALUE||(!net.equals("N")&&cid==Integer.MAX_VALUE)){
                    view.append(net+" · неполная идентификация\n");continue;
                }
                long age=Math.max(0,(SystemClock.elapsedRealtimeNanos()-info.getTimeStamp())/1000000000L);
                String desc="Android "+net+" · "+(info.isRegistered()?"зарегистрирована":"соседняя")+" · возраст "+age+" с";
                int signal=info.getCellSignalStrength().getDbm();
                if(signal!=Integer.MAX_VALUE)desc+=" · "+signal+" dBm";
                view.append(desc+"\nMCC "+mcc+"  MNC "+mnc+"  LAC/TAC "+area+"  Cell ID "+cid+"\n\n");
                rows.append(net+";"+mcc+";"+mnc+";"+area+";"+cid+";;;"+desc+"\n");valid++;
            }
            output.setText(view.toString());if(valid>0){csv=rows.toString();save.setEnabled(true);}
        }catch(RuntimeException e){output.setText("Источник Android недоступен: "+e.getClass().getSimpleName());}
    }
    @Override public void onActivityResult(int code,int result,Intent data){
        super.onActivityResult(code,result,data);
        if(code!=2||result!=RESULT_OK||data==null||data.getData()==null||csv==null)return;
        try(OutputStream out=getContentResolver().openOutputStream(data.getData())){
            if(out==null)throw new IOException();
            out.write(csv.getBytes(StandardCharsets.UTF_8));
            Toast.makeText(this,"CSV сохранён",Toast.LENGTH_SHORT).show();
        }catch(IOException e){output.append("\nНе удалось сохранить CSV.");}
    }
}
