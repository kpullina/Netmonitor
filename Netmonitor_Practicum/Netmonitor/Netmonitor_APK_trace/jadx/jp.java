package defpackage;

import com.unity3d.services.core.network.core.OkHttp3Client;
import okhttp3.Call;
import okhttp3.HttpUrl;
import okhttp3.Request;
import okhttp3.Response;
import okhttp3.ResponseBody;

/* JADX INFO: compiled from: r8-map-id-422b0b2915eca2ca5299d3309fc761c9c7056117566c7b447caae22e1a7922e4 */
/* JADX INFO: loaded from: classes3.dex */
public final class jp extends kf8 implements b24 {
    public boolean l;
    public final /* synthetic */ String m;
    public final /* synthetic */ double n;
    public final /* synthetic */ double o;
    public final /* synthetic */ lp p;
    public final /* synthetic */ String q;
    public final /* synthetic */ String r;
    public final /* synthetic */ String s;

    /* JADX WARN: 'super' call moved to the top of the method (can break code semantics) */
    public jp(String str, double d, double d2, lp lpVar, String str2, String str3, String str4, ya1 ya1Var) {
        super(2, ya1Var);
        this.m = str;
        this.n = d;
        this.o = d2;
        this.p = lpVar;
        this.q = str2;
        this.r = str3;
        this.s = str4;
    }

    @Override // defpackage.x60
    public final ya1 create(Object obj, ya1 ya1Var) {
        return new jp(this.m, this.n, this.o, this.p, this.q, this.r, this.s, ya1Var);
    }

    @Override // defpackage.b24
    public final Object invoke(Object obj, Object obj2) {
        return ((jp) create((sc1) obj, (ya1) obj2)).invokeSuspend(z09.a);
    }

    @Override // defpackage.x60
    public final Object invokeSuspend(Object obj) throws Throwable {
        kc7 kc7Var;
        Object uq7Var;
        String strString;
        boolean z = this.l;
        try {
            if (!z) {
                gqa.A0(obj);
                String str = this.m;
                if (str.length() == 0) {
                    return new lc7(new kc7(new IllegalArgumentException("URL cannot be empty")));
                }
                double d = this.n;
                if (d <= 90.0d && d >= -90.0d) {
                    double d2 = this.o;
                    if (d2 <= 180.0d && d2 >= -180.0d) {
                        try {
                            HttpUrl.Builder builderNewBuilder = HttpUrl.Companion.get(str).newBuilder();
                            String str2 = this.q;
                            String str3 = this.r;
                            builderNewBuilder.addQueryParameter("latitude", String.valueOf(d));
                            builderNewBuilder.addQueryParameter("longitude", String.valueOf(d2));
                            if (str2 != null) {
                                builderNewBuilder.addQueryParameter("device_id", str2);
                            }
                            if (str3 != null) {
                                builderNewBuilder.addQueryParameter("fid", str3);
                            }
                            Request.Builder builderUrl = new Request.Builder().url(builderNewBuilder.build());
                            builderUrl.addHeader("X-Firebase-AppCheck", this.s);
                            Call callNewCall = this.p.b.newCall(builderUrl.build());
                            this.l = true;
                            obj = oi9.t(callNewCall, this);
                            tc1 tc1Var = tc1.b;
                            if (obj == tc1Var) {
                                return tc1Var;
                            }
                        } catch (Exception e) {
                            mr8.a.k(e, "Invalid URL", new Object[0]);
                            return new lc7(new kc7(new IllegalArgumentException("Invalid URL", e)));
                        }
                    }
                }
                return new lc7(new kc7(new IllegalArgumentException("Latitude or longitude out of bounds")));
            }
            if (!z) {
                dk9.u("call to 'resume' before 'invoke' with coroutine");
                return null;
            }
            gqa.A0(obj);
            Response response = (Response) obj;
            if (response.isSuccessful()) {
                ResponseBody responseBodyBody = response.body();
                if (responseBodyBody != null && (strString = responseBodyBody.string()) != null) {
                    uq7Var = (uq7) bl1.d(new th((byte) 2)).b(uq7.Companion.serializer(), strString);
                }
                return new lc7(new kc7(new Exception("Empty response body")));
            }
            if (response.code() == 401) {
                kc7Var = new kc7(new o09());
            } else if (response.code() == 404) {
                uq7Var = new uq7();
            } else {
                kc7Var = new kc7(new Exception("HTTP error code: " + response.code()));
            }
            uq7Var = kc7Var;
        } catch (Exception e2) {
            mr8.a.k(e2, OkHttp3Client.MSG_CONNECTION_FAILED, new Object[0]);
            kc7Var = new kc7(e2);
        }
        return new lc7(uq7Var);
    }
}
