package defpackage;

import android.net.NetworkInfo;
import android.provider.Settings;
import java.io.Serializable;
import java.util.Iterator;
import java.util.LinkedHashMap;
import java.util.List;
import javax.net.ssl.SSLHandshakeException;

/* JADX INFO: compiled from: r8-map-id-422b0b2915eca2ca5299d3309fc761c9c7056117566c7b447caae22e1a7922e4 */
/* JADX INFO: loaded from: /workspace/scratch/ea064e1a91b7/analysis_tools/classes3.dex */
public final class uh5 {
    public final sc1 a;
    public final kc1 b;
    public final lp c;
    public final sc d;
    public final tq3 e;
    public final e73 f;
    public final p61 g;
    public final tf1 h;
    public final d54 i;
    public final pp0 j;
    public final e64 k;
    public final e64 l;
    public final v57 m;

    public uh5(sc1 sc1Var, kc1 kc1Var, lp lpVar, sc scVar, tq3 tq3Var, e73 e73Var, p61 p61Var, tf1 tf1Var, d54 d54Var, pp0 pp0Var, e64 e64Var, e64 e64Var2) {
        sc1Var.getClass();
        lpVar.getClass();
        scVar.getClass();
        tq3Var.getClass();
        p61Var.getClass();
        tf1Var.getClass();
        pp0Var.getClass();
        this.a = sc1Var;
        this.b = kc1Var;
        this.c = lpVar;
        this.d = scVar;
        this.e = tq3Var;
        this.f = e73Var;
        this.g = p61Var;
        this.h = tf1Var;
        this.i = d54Var;
        this.j = pp0Var;
        this.k = e64Var;
        this.l = e64Var2;
        this.m = ge1.b0(gu3.c(new xj1(new w9((byte) 6, (ya1) null, this), (byte) 2), new rj0((byte) 1, null, this)), sc1Var, new x98(5000L, Long.MAX_VALUE), kl5.a);
    }

    /* JADX WARN: Failed to calculate best type for var: r3v10 ??
    jadx.core.utils.exceptions.JadxRuntimeException: Type update failed for variable: r3v10 ??, new type: org.json.JSONObject
    	at jadx.core.dex.visitors.typeinference.TypeUpdate.apply(TypeUpdate.java:109)
    	at jadx.core.dex.visitors.typeinference.TypeUpdate.apply(TypeUpdate.java:59)
    	at jadx.core.dex.visitors.typeinference.TypeInferenceVisitor.calculateFromBounds(TypeInferenceVisitor.java:147)
    	at jadx.core.dex.visitors.typeinference.TypeInferenceVisitor.setBestType(TypeInferenceVisitor.java:125)
    	at jadx.core.dex.visitors.typeinference.TypeInferenceVisitor.lambda$runTypePropagation$2(TypeInferenceVisitor.java:103)
    	at java.base/java.util.ArrayList.forEach(ArrayList.java:1596)
    	at jadx.core.dex.visitors.typeinference.TypeInferenceVisitor.runTypePropagation(TypeInferenceVisitor.java:103)
    	at jadx.core.dex.visitors.typeinference.TypeInferenceVisitor.visit(TypeInferenceVisitor.java:75)
    Caused by: java.lang.NullPointerException: Cannot invoke "jadx.core.dex.instructions.args.InsnArg.getType()" because "arg" is null
    	at jadx.core.dex.visitors.typeinference.TypeUpdate.verifyType(TypeUpdate.java:210)
    	at jadx.core.dex.visitors.typeinference.TypeUpdate.queueTypeUpdate(TypeUpdate.java:171)
    	at jadx.core.dex.visitors.typeinference.TypeUpdate.sameFirstArgListener(TypeUpdate.java:454)
    	at jadx.core.dex.visitors.typeinference.TypeUpdate.requestUpdate(TypeUpdate.java:310)
    	at jadx.core.dex.visitors.typeinference.TypeUpdate.runUpdate(TypeUpdate.java:124)
    	at jadx.core.dex.visitors.typeinference.TypeUpdate.apply(TypeUpdate.java:91)
    	... 7 more
     */
    /* JADX WARN: Failed to calculate best type for var: r3v14 ??
    jadx.core.utils.exceptions.JadxRuntimeException: Type update failed for variable: r3v14 ??, new type: org.json.JSONObject
    	at jadx.core.dex.visitors.typeinference.TypeUpdate.apply(TypeUpdate.java:109)
    	at jadx.core.dex.visitors.typeinference.TypeUpdate.apply(TypeUpdate.java:59)
    	at jadx.core.dex.visitors.typeinference.TypeInferenceVisitor.calculateFromBounds(TypeInferenceVisitor.java:147)
    	at jadx.core.dex.visitors.typeinference.TypeInferenceVisitor.setBestType(TypeInferenceVisitor.java:125)
    	at jadx.core.dex.visitors.typeinference.TypeInferenceVisitor.lambda$runTypePropagation$2(TypeInferenceVisitor.java:103)
    	at java.base/java.util.ArrayList.forEach(ArrayList.java:1596)
    	at jadx.core.dex.visitors.typeinference.TypeInferenceVisitor.runTypePropagation(TypeInferenceVisitor.java:103)
    	at jadx.core.dex.visitors.typeinference.TypeInferenceVisitor.visit(TypeInferenceVisitor.java:75)
    Caused by: java.lang.NullPointerException: Cannot invoke "jadx.core.dex.instructions.args.InsnArg.getType()" because "arg" is null
    	at jadx.core.dex.visitors.typeinference.TypeUpdate.verifyType(TypeUpdate.java:210)
    	at jadx.core.dex.visitors.typeinference.TypeUpdate.queueTypeUpdate(TypeUpdate.java:171)
    	at jadx.core.dex.visitors.typeinference.TypeUpdate.sameFirstArgListener(TypeUpdate.java:454)
    	at jadx.core.dex.visitors.typeinference.TypeUpdate.requestUpdate(TypeUpdate.java:310)
    	at jadx.core.dex.visitors.typeinference.TypeUpdate.runUpdate(TypeUpdate.java:124)
    	at jadx.core.dex.visitors.typeinference.TypeUpdate.apply(TypeUpdate.java:91)
    	... 7 more
     */
    /* JADX WARN: Failed to calculate best type for var: r3v15 ??
    jadx.core.utils.exceptions.JadxRuntimeException: Type update failed for variable: r3v15 ??, new type: org.json.JSONObject
    	at jadx.core.dex.visitors.typeinference.TypeUpdate.apply(TypeUpdate.java:109)
    	at jadx.core.dex.visitors.typeinference.TypeUpdate.apply(TypeUpdate.java:59)
    	at jadx.core.dex.visitors.typeinference.TypeInferenceVisitor.calculateFromBounds(TypeInferenceVisitor.java:147)
    	at jadx.core.dex.visitors.typeinference.TypeInferenceVisitor.setBestType(TypeInferenceVisitor.java:125)
    	at jadx.core.dex.visitors.typeinference.TypeInferenceVisitor.lambda$runTypePropagation$2(TypeInferenceVisitor.java:103)
    	at java.base/java.util.ArrayList.forEach(ArrayList.java:1596)
    	at jadx.core.dex.visitors.typeinference.TypeInferenceVisitor.runTypePropagation(TypeInferenceVisitor.java:103)
    	at jadx.core.dex.visitors.typeinference.TypeInferenceVisitor.visit(TypeInferenceVisitor.java:75)
    Caused by: java.lang.NullPointerException: Cannot invoke "jadx.core.dex.instructions.args.InsnArg.getType()" because "arg" is null
    	at jadx.core.dex.visitors.typeinference.TypeUpdate.verifyType(TypeUpdate.java:210)
    	at jadx.core.dex.visitors.typeinference.TypeUpdate.queueTypeUpdate(TypeUpdate.java:171)
    	at jadx.core.dex.visitors.typeinference.TypeUpdate.sameFirstArgListener(TypeUpdate.java:454)
    	at jadx.core.dex.visitors.typeinference.TypeUpdate.requestUpdate(TypeUpdate.java:310)
    	at jadx.core.dex.visitors.typeinference.TypeUpdate.runUpdate(TypeUpdate.java:124)
    	at jadx.core.dex.visitors.typeinference.TypeUpdate.apply(TypeUpdate.java:91)
    	... 7 more
     */
    /* JADX WARN: Failed to calculate best type for var: r3v22 ??
    jadx.core.utils.exceptions.JadxRuntimeException: Type update failed for variable: r3v22 ??, new type: org.json.JSONObject
    	at jadx.core.dex.visitors.typeinference.TypeUpdate.apply(TypeUpdate.java:109)
    	at jadx.core.dex.visitors.typeinference.TypeUpdate.apply(TypeUpdate.java:59)
    	at jadx.core.dex.visitors.typeinference.TypeInferenceVisitor.calculateFromBounds(TypeInferenceVisitor.java:147)
    	at jadx.core.dex.visitors.typeinference.TypeInferenceVisitor.setBestType(TypeInferenceVisitor.java:125)
    	at jadx.core.dex.visitors.typeinference.TypeInferenceVisitor.lambda$runTypePropagation$2(TypeInferenceVisitor.java:103)
    	at java.base/java.util.ArrayList.forEach(ArrayList.java:1596)
    	at jadx.core.dex.visitors.typeinference.TypeInferenceVisitor.runTypePropagation(TypeInferenceVisitor.java:103)
    	at jadx.core.dex.visitors.typeinference.TypeInferenceVisitor.visit(TypeInferenceVisitor.java:75)
    Caused by: java.lang.NullPointerException: Cannot invoke "jadx.core.dex.instructions.args.InsnArg.getType()" because "arg" is null
    	at jadx.core.dex.visitors.typeinference.TypeUpdate.verifyType(TypeUpdate.java:210)
    	at jadx.core.dex.visitors.typeinference.TypeUpdate.queueTypeUpdate(TypeUpdate.java:171)
    	at jadx.core.dex.visitors.typeinference.TypeUpdate.sameFirstArgListener(TypeUpdate.java:454)
    	at jadx.core.dex.visitors.typeinference.TypeUpdate.requestUpdate(TypeUpdate.java:310)
    	at jadx.core.dex.visitors.typeinference.TypeUpdate.runUpdate(TypeUpdate.java:124)
    	at jadx.core.dex.visitors.typeinference.TypeUpdate.apply(TypeUpdate.java:91)
    	... 7 more
     */
    /* JADX WARN: Failed to calculate best type for var: r5v10 ??
    jadx.core.utils.exceptions.JadxRuntimeException: Type update failed for variable: r5v10 ??, new type: boolean
    	at jadx.core.dex.visitors.typeinference.TypeUpdate.apply(TypeUpdate.java:109)
    	at jadx.core.dex.visitors.typeinference.TypeUpdate.apply(TypeUpdate.java:59)
    	at jadx.core.dex.visitors.typeinference.TypeInferenceVisitor.calculateFromBounds(TypeInferenceVisitor.java:147)
    	at jadx.core.dex.visitors.typeinference.TypeInferenceVisitor.setBestType(TypeInferenceVisitor.java:125)
    	at jadx.core.dex.visitors.typeinference.TypeInferenceVisitor.lambda$runTypePropagation$2(TypeInferenceVisitor.java:103)
    	at java.base/java.util.ArrayList.forEach(ArrayList.java:1596)
    	at jadx.core.dex.visitors.typeinference.TypeInferenceVisitor.runTypePropagation(TypeInferenceVisitor.java:103)
    	at jadx.core.dex.visitors.typeinference.TypeInferenceVisitor.visit(TypeInferenceVisitor.java:75)
    Caused by: java.lang.NullPointerException: Cannot invoke "jadx.core.dex.instructions.args.InsnArg.getType()" because "arg" is null
    	at jadx.core.dex.visitors.typeinference.TypeUpdate.verifyType(TypeUpdate.java:210)
    	at jadx.core.dex.visitors.typeinference.TypeUpdate.queueTypeUpdate(TypeUpdate.java:171)
    	at jadx.core.dex.visitors.typeinference.TypeUpdate.sameFirstArgListener(TypeUpdate.java:454)
    	at jadx.core.dex.visitors.typeinference.TypeUpdate.requestUpdate(TypeUpdate.java:310)
    	at jadx.core.dex.visitors.typeinference.TypeUpdate.runUpdate(TypeUpdate.java:124)
    	at jadx.core.dex.visitors.typeinference.TypeUpdate.apply(TypeUpdate.java:91)
    	... 7 more
     */
    /* JADX WARN: Failed to calculate best type for var: r5v11 ??
    jadx.core.utils.exceptions.JadxRuntimeException: Type update failed for variable: r5v11 ??, new type: boolean
    	at jadx.core.dex.visitors.typeinference.TypeUpdate.apply(TypeUpdate.java:109)
    	at jadx.core.dex.visitors.typeinference.TypeUpdate.apply(TypeUpdate.java:59)
    	at jadx.core.dex.visitors.typeinference.TypeInferenceVisitor.calculateFromBounds(TypeInferenceVisitor.java:147)
    	at jadx.core.dex.visitors.typeinference.TypeInferenceVisitor.setBestType(TypeInferenceVisitor.java:125)
    	at jadx.core.dex.visitors.typeinference.TypeInferenceVisitor.lambda$runTypePropagation$2(TypeInferenceVisitor.java:103)
    	at java.base/java.util.ArrayList.forEach(ArrayList.java:1596)
    	at jadx.core.dex.visitors.typeinference.TypeInferenceVisitor.runTypePropagation(TypeInferenceVisitor.java:103)
    	at jadx.core.dex.visitors.typeinference.TypeInferenceVisitor.visit(TypeInferenceVisitor.java:75)
    Caused by: java.lang.NullPointerException: Cannot invoke "jadx.core.dex.instructions.args.InsnArg.getType()" because "arg" is null
    	at jadx.core.dex.visitors.typeinference.TypeUpdate.verifyType(TypeUpdate.java:210)
    	at jadx.core.dex.visitors.typeinference.TypeUpdate.queueTypeUpdate(TypeUpdate.java:171)
    	at jadx.core.dex.visitors.typeinference.TypeUpdate.sameFirstArgListener(TypeUpdate.java:454)
    	at jadx.core.dex.visitors.typeinference.TypeUpdate.requestUpdate(TypeUpdate.java:310)
    	at jadx.core.dex.visitors.typeinference.TypeUpdate.runUpdate(TypeUpdate.java:124)
    	at jadx.core.dex.visitors.typeinference.TypeUpdate.apply(TypeUpdate.java:91)
    	... 7 more
     */
    /*  JADX ERROR: Types fix failed
        jadx.core.utils.exceptions.JadxRuntimeException: Type update failed for variable: r14v4 ??, new type: boolean
        	at jadx.core.dex.visitors.typeinference.TypeUpdate.apply(TypeUpdate.java:109)
        	at jadx.core.dex.visitors.typeinference.TypeUpdate.apply(TypeUpdate.java:59)
        	at jadx.core.dex.visitors.typeinference.FixTypesVisitor.tryPossibleTypes(FixTypesVisitor.java:186)
        	at jadx.core.dex.visitors.typeinference.FixTypesVisitor.deduceType(FixTypesVisitor.java:245)
        	at jadx.core.dex.visitors.typeinference.FixTypesVisitor.tryDeduceTypes(FixTypesVisitor.java:224)
        	at jadx.core.dex.visitors.typeinference.FixTypesVisitor.visit(FixTypesVisitor.java:94)
        Caused by: java.lang.NullPointerException: Cannot invoke "jadx.core.dex.instructions.args.InsnArg.getType()" because "arg" is null
        	at jadx.core.dex.visitors.typeinference.TypeUpdate.verifyType(TypeUpdate.java:210)
        	at jadx.core.dex.visitors.typeinference.TypeUpdate.queueTypeUpdate(TypeUpdate.java:171)
        	at jadx.core.dex.visitors.typeinference.TypeUpdate.sameFirstArgListener(TypeUpdate.java:454)
        	at jadx.core.dex.visitors.typeinference.TypeUpdate.requestUpdate(TypeUpdate.java:310)
        	at jadx.core.dex.visitors.typeinference.TypeUpdate.runUpdate(TypeUpdate.java:124)
        	at jadx.core.dex.visitors.typeinference.TypeUpdate.apply(TypeUpdate.java:91)
        	... 5 more
        */
    public final java.lang.Object a(defpackage.sx4 r20, boolean r21, za1 r22) {
        /*
            Method dump skipped, instruction units count: 661
            To view this dump add '--comments-level debug' option
        */
        throw new UnsupportedOperationException("Method not decompiled: defpackage.uh5.a(sx4, boolean, za1):java.lang.Object");
    }

    /* JADX WARN: Code duplicated, block: B:7:0x0013  */
    public final Object b(String str, Throwable th, za1 za1Var) {
        qh5 qh5Var;
        if (za1Var instanceof qh5) {
            qh5Var = (qh5) za1Var;
            int i = qh5Var.o;
            if ((i & Integer.MIN_VALUE) != 0) {
                qh5Var.o = i - Integer.MIN_VALUE;
            } else {
                qh5Var = new qh5(this, za1Var);
            }
        } else {
            qh5Var = new qh5(this, za1Var);
        }
        Object objO = qh5Var.m;
        int i2 = qh5Var.o;
        ya1 ya1Var = null;
        if (i2 == 0) {
            gqa.A0(objO);
            uo1 uo1VarP = oq4.p(this.a, this.b, (vc1) null, new rh5(str, ya1Var, (byte) 0), 2);
            qh5Var.l = th;
            qh5Var.o = 1;
            objO = uo1VarP.o(qh5Var);
            tc1 tc1Var = tc1.b;
            if (objO == tc1Var) {
                return tc1Var;
            }
        } else {
            if (i2 != 1) {
                dk9.u("call to 'resume' before 'invoke' with coroutine");
                return null;
            }
            th = qh5Var.l;
            gqa.A0(objO);
        }
        boolean zBooleanValue = ((Boolean) objO).booleanValue();
        ((zp3) this.f.get()).a(new Exception("isTlsSupported=" + zBooleanValue, th));
        return z09.a;
    }

    /* JADX WARN: Code duplicated, block: B:53:0x0104  */
    /* JADX WARN: Code duplicated, block: B:59:0x0137  */
    /* JADX WARN: Code duplicated, block: B:61:0x0145  */
    /* JADX WARN: Code duplicated, block: B:65:0x0160 A[LOOP:0: B:63:0x015a->B:65:0x0160, LOOP_END] */
    /* JADX WARN: Code duplicated, block: B:69:0x017b  */
    /* JADX WARN: Code duplicated, block: B:74:0x0199  */
    /* JADX WARN: Code duplicated, block: B:78:0x01b3  */
    /* JADX WARN: Code duplicated, block: B:79:0x01b6  */
    /* JADX WARN: Code duplicated, block: B:81:0x01b9  */
    /* JADX WARN: Code duplicated, block: B:84:0x01ee  */
    /* JADX WARN: Code duplicated, block: B:8:0x0018  */
    /* JADX WARN: Code duplicated, block: B:91:? A[RETURN, SYNTHETIC] */
    /* JADX WARN: Code duplicated, block: B:92:? A[RETURN, SYNTHETIC] */
    /* JADX WARN: Multi-variable type inference failed */
    public final Object c(sx4 sx4Var, za1 za1Var) {
        sh5 sh5Var;
        sx4 sx4Var2;
        Object objM;
        String str;
        String str2;
        Object obj;
        String str3;
        uh5 uh5Var;
        Serializable serializable;
        Object objD;
        Object obj2;
        j87 j87Var;
        j87 j87Var2;
        Throwable thA;
        Object obj3;
        j87 j87Var3;
        List list;
        Iterator it;
        int size;
        Object value;
        uf1 uf1Var;
        LinkedHashMap linkedHashMap;
        vb vbVar;
        if (za1Var instanceof sh5) {
            sh5Var = (sh5) za1Var;
            int i = sh5Var.v;
            if ((i & Integer.MIN_VALUE) != 0) {
                sh5Var.v = i - Integer.MIN_VALUE;
            } else {
                sh5Var = new sh5(this, za1Var);
            }
        } else {
            sh5Var = new sh5(this, za1Var);
        }
        sh5 sh5Var2 = sh5Var;
        Object obj4 = sh5Var2.t;
        int i2 = sh5Var2.v;
        tf1 tf1Var = this.h;
        boolean z = true;
        Integer numValueOf = null;
        Serializable serializable2 = tc1.b;
        try {
            if (i2 == 0) {
                gqa.A0(obj4);
                NetworkInfo activeNetworkInfo = this.g.b.getActiveNetworkInfo();
                if (!(activeNetworkInfo != null ? activeNetworkInfo.isConnected() : false)) {
                    return new kc7(new x86());
                }
                if (!tf1Var.a()) {
                    return new kc7(new sn4());
                }
                e64 e64Var = this.k;
                sx4Var2 = sx4Var;
                sh5Var2.l = sx4Var2;
                sh5Var2.v = 1;
                objM = e64Var.m(sh5Var2);
                if (objM != serializable2) {
                }
                return serializable2;
            }
            if (i2 == 1) {
                sx4Var2 = sh5Var2.l;
                gqa.A0(obj4);
                objM = ((lc7) obj4).b;
            } else {
                if (i2 == 2) {
                    String str4 = sh5Var2.o;
                    str2 = sh5Var2.n;
                    str = sh5Var2.m;
                    sx4 sx4Var3 = sh5Var2.l;
                    gqa.A0(obj4);
                    obj = ((lc7) obj4).b;
                    str3 = str4;
                    sx4Var2 = sx4Var3;
                    String str5 = str;
                    if (obj instanceof kc7) {
                        obj = null;
                    }
                    String str6 = (String) obj;
                    double d = sx4Var2.a;
                    double d2 = sx4Var2.b;
                    sh5Var2.l = null;
                    sh5Var2.m = null;
                    sh5Var2.n = str2;
                    sh5Var2.o = null;
                    sh5Var2.v = 3;
                    uh5Var = this;
                    serializable = serializable2;
                    objD = uh5Var.c.d(str2, d, d2, str5, str3, str6, sh5Var2);
                    if (objD == serializable) {
                        return serializable;
                    }
                    obj2 = objD;
                    j87Var = new j87();
                    j87Var2 = new j87();
                    if (!(obj2 instanceof kc7)) {
                        list = ((uq7) obj2).a;
                        if (!list.isEmpty()) {
                            tf1Var.b();
                        }
                        j87Var.b = new Integer(list.size());
                        it = list.iterator();
                        size = 0;
                        while (it.hasNext()) {
                            size += ((q66) it.next()).e.size();
                        }
                        j87Var2.b = new Integer(size);
                    }
                    thA = lc7.a(obj2);
                    if (thA != null) {
                        sh5Var2.l = numValueOf;
                        sh5Var2.m = numValueOf;
                        sh5Var2.n = numValueOf;
                        sh5Var2.o = numValueOf;
                        sh5Var2.p = obj2;
                        sh5Var2.q = j87Var;
                        sh5Var2.r = j87Var2;
                        sh5Var2.s = obj2;
                        sh5Var2.v = 4;
                        if (uh5Var.b(str2, thA, sh5Var2) == serializable) {
                            return serializable;
                        }
                        obj3 = obj2;
                        j87Var3 = j87Var;
                    }
                    boolean z2 = (obj2 instanceof kc7) ^ z;
                    Integer num = (Integer) j87Var.b;
                    Integer num2 = (Integer) j87Var2.b;
                    value = tf1Var.c.getValue();
                    if (value instanceof uf1) {
                        uf1Var = (uf1) value;
                    } else {
                        uf1Var = numValueOf;
                    }
                    if (uf1Var != 0) {
                        numValueOf = Integer.valueOf(uf1Var.a);
                    }
                    linkedHashMap = new LinkedHashMap();
                    linkedHashMap.put("success", Boolean.valueOf(z2));
                    linkedHashMap.put("networks size", num);
                    linkedHashMap.put("cells size", num2);
                    linkedHashMap.put("credits left count", numValueOf);
                    linkedHashMap.put("consumed credits", Boolean.TRUE);
                    yb ybVar = uh5Var.d;
                    ybVar.getClass();
                    vbVar = ybVar.a;
                    if (vbVar != null) {
                        vb.p(vbVar, "map - load cell towers around me", linkedHashMap, 4);
                    }
                    return obj2;
                }
                if (i2 == 3) {
                    String str7 = sh5Var2.n;
                    gqa.A0(obj4);
                    objD = ((lc7) obj4).b;
                    str2 = str7;
                    serializable = serializable2;
                    uh5Var = this;
                    obj2 = objD;
                    j87Var = new j87();
                    j87Var2 = new j87();
                    if (!(obj2 instanceof kc7)) {
                        list = ((uq7) obj2).a;
                        if (!list.isEmpty()) {
                            tf1Var.b();
                        }
                        j87Var.b = new Integer(list.size());
                        it = list.iterator();
                        size = 0;
                        while (it.hasNext()) {
                            size += ((q66) it.next()).e.size();
                        }
                        j87Var2.b = new Integer(size);
                    }
                    thA = lc7.a(obj2);
                    if (thA != null && (thA instanceof SSLHandshakeException)) {
                        sh5Var2.l = numValueOf;
                        sh5Var2.m = numValueOf;
                        sh5Var2.n = numValueOf;
                        sh5Var2.o = numValueOf;
                        sh5Var2.p = obj2;
                        sh5Var2.q = j87Var;
                        sh5Var2.r = j87Var2;
                        sh5Var2.s = obj2;
                        sh5Var2.v = 4;
                        if (uh5Var.b(str2, thA, sh5Var2) == serializable) {
                            return serializable;
                        }
                        obj3 = obj2;
                        j87Var3 = j87Var;
                    }
                    boolean z3 = (obj2 instanceof kc7) ^ z;
                    Integer num3 = (Integer) j87Var.b;
                    Integer num4 = (Integer) j87Var2.b;
                    value = tf1Var.c.getValue();
                    if (value instanceof uf1) {
                        uf1Var = (uf1) value;
                    } else {
                        uf1Var = numValueOf;
                    }
                    if (uf1Var != 0) {
                        numValueOf = Integer.valueOf(uf1Var.a);
                    }
                    linkedHashMap = new LinkedHashMap();
                    linkedHashMap.put("success", Boolean.valueOf(z3));
                    linkedHashMap.put("networks size", num3);
                    linkedHashMap.put("cells size", num4);
                    linkedHashMap.put("credits left count", numValueOf);
                    linkedHashMap.put("consumed credits", Boolean.TRUE);
                    yb ybVar2 = uh5Var.d;
                    ybVar2.getClass();
                    vbVar = ybVar2.a;
                    if (vbVar != null) {
                        vb.p(vbVar, "map - load cell towers around me", linkedHashMap, 4);
                    }
                    return obj2;
                }
                if (i2 != 4) {
                    dk9.u("call to 'resume' before 'invoke' with coroutine");
                    return null;
                }
                j87 j87Var4 = sh5Var2.r;
                j87Var3 = sh5Var2.q;
                obj3 = sh5Var2.p;
                gqa.A0(obj4);
                uh5Var = this;
                numValueOf = null;
                j87Var2 = j87Var4;
                z = true;
            }
            j87Var = j87Var3;
            obj2 = obj3;
            boolean z4 = (obj2 instanceof kc7) ^ z;
            Integer num5 = (Integer) j87Var.b;
            Integer num6 = (Integer) j87Var2.b;
            value = tf1Var.c.getValue();
            if (value instanceof uf1) {
                uf1Var = (uf1) value;
            } else {
                uf1Var = numValueOf;
            }
            if (uf1Var != 0) {
                numValueOf = Integer.valueOf(uf1Var.a);
            }
            linkedHashMap = new LinkedHashMap();
            linkedHashMap.put("success", Boolean.valueOf(z4));
            linkedHashMap.put("networks size", num5);
            linkedHashMap.put("cells size", num6);
            linkedHashMap.put("credits left count", numValueOf);
            linkedHashMap.put("consumed credits", Boolean.TRUE);
            yb ybVar3 = uh5Var.d;
            ybVar3.getClass();
            vbVar = ybVar3.a;
            if (vbVar != null) {
                vb.p(vbVar, "map - load cell towers around me", linkedHashMap, 4);
            }
            return obj2;
            gqa.A0(objM);
            str = (String) objM;
            String strB = this.e.b.b("search_by_location_url");
            String string = Settings.Secure.getString(this.i.b.getContentResolver(), "android_id");
            if (string == null || string.length() == 0) {
                string = null;
            }
            sh5Var2.l = sx4Var2;
            sh5Var2.m = str;
            sh5Var2.n = strB;
            sh5Var2.o = string;
            sh5Var2.v = 2;
            Serializable serializableM = this.l.m(sh5Var2);
            if (serializableM != serializable2) {
                str2 = strB;
                obj = serializableM;
                str3 = string;
                String str8 = str;
                if (obj instanceof kc7) {
                    obj = null;
                }
                String str9 = (String) obj;
                double d3 = sx4Var2.a;
                double d4 = sx4Var2.b;
                sh5Var2.l = null;
                sh5Var2.m = null;
                sh5Var2.n = str2;
                sh5Var2.o = null;
                sh5Var2.v = 3;
                uh5Var = this;
                serializable = serializable2;
                objD = uh5Var.c.d(str2, d3, d4, str8, str3, str9, sh5Var2);
                if (objD == serializable) {
                    return serializable;
                }
                obj2 = objD;
                j87Var = new j87();
                j87Var2 = new j87();
                if (!(obj2 instanceof kc7)) {
                    list = ((uq7) obj2).a;
                    if (!list.isEmpty()) {
                        tf1Var.b();
                    }
                    j87Var.b = new Integer(list.size());
                    it = list.iterator();
                    size = 0;
                    while (it.hasNext()) {
                        size += ((q66) it.next()).e.size();
                    }
                    j87Var2.b = new Integer(size);
                }
                thA = lc7.a(obj2);
                if (thA != null) {
                    sh5Var2.l = numValueOf;
                    sh5Var2.m = numValueOf;
                    sh5Var2.n = numValueOf;
                    sh5Var2.o = numValueOf;
                    sh5Var2.p = obj2;
                    sh5Var2.q = j87Var;
                    sh5Var2.r = j87Var2;
                    sh5Var2.s = obj2;
                    sh5Var2.v = 4;
                    if (uh5Var.b(str2, thA, sh5Var2) == serializable) {
                        return serializable;
                    }
                    obj3 = obj2;
                    j87Var3 = j87Var;
                    j87Var = j87Var3;
                    obj2 = obj3;
                }
                boolean z5 = (obj2 instanceof kc7) ^ z;
                Integer num7 = (Integer) j87Var.b;
                Integer num8 = (Integer) j87Var2.b;
                value = tf1Var.c.getValue();
                if (value instanceof uf1) {
                    uf1Var = (uf1) value;
                } else {
                    uf1Var = numValueOf;
                }
                if (uf1Var != 0) {
                    numValueOf = Integer.valueOf(uf1Var.a);
                }
                linkedHashMap = new LinkedHashMap();
                linkedHashMap.put("success", Boolean.valueOf(z5));
                linkedHashMap.put("networks size", num7);
                linkedHashMap.put("cells size", num8);
                linkedHashMap.put("credits left count", numValueOf);
                linkedHashMap.put("consumed credits", Boolean.TRUE);
                yb ybVar4 = uh5Var.d;
                ybVar4.getClass();
                vbVar = ybVar4.a;
                if (vbVar != null) {
                    vb.p(vbVar, "map - load cell towers around me", linkedHashMap, 4);
                }
                return obj2;
            }
            return serializable2;
        } catch (Exception e) {
            ((zp3) this.f.get()).a(e);
            return new kc7(new sp3(e));
        }
    }

    /* JADX WARN: Code duplicated, block: B:44:0x0103  */
    /* JADX WARN: Code duplicated, block: B:7:0x0013  */
    public final Object d(pn0 pn0Var, za1 za1Var) {
        th5 th5Var;
        Object y34Var;
        j87 j87Var;
        j87 j87Var2;
        j87 j87Var3;
        j87 j87Var4;
        Object obj;
        LinkedHashMap linkedHashMap;
        vb vbVar;
        if (za1Var instanceof th5) {
            th5Var = (th5) za1Var;
            int i = th5Var.r;
            if ((i & Integer.MIN_VALUE) != 0) {
                th5Var.r = i - Integer.MIN_VALUE;
            } else {
                th5Var = new th5(this, za1Var);
            }
        } else {
            th5Var = new th5(this, za1Var);
        }
        Object obj2 = th5Var.p;
        int i2 = th5Var.r;
        Object obj3 = tc1.b;
        if (i2 == 0) {
            gqa.A0(obj2);
            NetworkInfo activeNetworkInfo = this.g.b.getActiveNetworkInfo();
            if (!(activeNetworkInfo != null ? activeNetworkInfo.isConnected() : false)) {
                return new kc7(new x86());
            }
            j87 j87Var5 = new j87();
            j87 j87Var6 = new j87();
            th5Var.l = j87Var5;
            th5Var.m = j87Var6;
            th5Var.r = 1;
            Object objE = this.c.e(pn0Var, th5Var);
            if (objE != obj3) {
                y34Var = objE;
                j87Var = j87Var6;
                j87Var2 = j87Var5;
            }
            return obj3;
        }
        if (i2 == 1) {
            j87Var = th5Var.m;
            j87Var2 = th5Var.l;
            gqa.A0(obj2);
            y34Var = ((lc7) obj2).b;
        } else {
            if (i2 != 2) {
                dk9.u("call to 'resume' before 'invoke' with coroutine");
                return null;
            }
            obj = th5Var.n;
            j87Var4 = th5Var.m;
            j87Var3 = th5Var.l;
            gqa.A0(obj2);
        }
        y34Var = obj;
        j87Var = j87Var4;
        j87Var2 = j87Var3;
        Boolean bool = (Boolean) j87Var2.b;
        Boolean bool2 = (Boolean) j87Var.b;
        linkedHashMap = new LinkedHashMap();
        linkedHashMap.put("success", Boolean.valueOf(!(y34Var instanceof kc7)));
        linkedHashMap.put("empty", bool);
        linkedHashMap.put("valid", bool2);
        yb ybVar = this.d;
        ybVar.getClass();
        vbVar = ybVar.a;
        if (vbVar != null) {
            vb.p(vbVar, "map - search by parameters", linkedHashMap, 4);
        }
        return y34Var;
        if (!(y34Var instanceof kc7)) {
            a54 a54Var = (a54) y34Var;
            a54Var.getClass();
            y34Var = new y34(a54Var.a, a54Var.b, a54Var.c);
        }
        if (!(y34Var instanceof kc7)) {
            y34 y34Var2 = (y34) y34Var;
            j87Var2.b = Boolean.valueOf(y34Var2.d());
            j87Var.b = Boolean.valueOf(y34Var2.e());
        }
        Throwable thA = lc7.a(y34Var);
        if (thA != null && (thA instanceof SSLHandshakeException)) {
            th5Var.l = j87Var2;
            th5Var.m = j87Var;
            th5Var.n = y34Var;
            th5Var.o = y34Var;
            th5Var.r = 2;
            if (b("https://api.netmonitor.ing/v1/searchByParameters", thA, th5Var) != obj3) {
                j87Var3 = j87Var2;
                j87Var4 = j87Var;
                obj = y34Var;
                y34Var = obj;
                j87Var = j87Var4;
                j87Var2 = j87Var3;
            }
            return obj3;
        }
        Boolean bool3 = (Boolean) j87Var2.b;
        Boolean bool4 = (Boolean) j87Var.b;
        linkedHashMap = new LinkedHashMap();
        linkedHashMap.put("success", Boolean.valueOf(!(y34Var instanceof kc7)));
        linkedHashMap.put("empty", bool3);
        linkedHashMap.put("valid", bool4);
        yb ybVar2 = this.d;
        ybVar2.getClass();
        vbVar = ybVar2.a;
        if (vbVar != null) {
            vb.p(vbVar, "map - search by parameters", linkedHashMap, 4);
        }
        return y34Var;
    }
}
