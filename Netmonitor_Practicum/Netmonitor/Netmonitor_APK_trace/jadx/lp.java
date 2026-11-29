package defpackage;

import okhttp3.OkHttpClient;

/* JADX INFO: compiled from: r8-map-id-422b0b2915eca2ca5299d3309fc761c9c7056117566c7b447caae22e1a7922e4 */
/* JADX INFO: loaded from: classes.dex */
public final class lp {
    public final kc1 a;
    public final OkHttpClient b;

    public lp(kc1 kc1Var, OkHttpClient okHttpClient) {
        this.a = kc1Var;
        this.b = okHttpClient;
    }

    /* JADX WARN: Code duplicated, block: B:7:0x0013  */
    public final Object a(String str, pn0 pn0Var, za1 za1Var) {
        ep epVar;
        if (za1Var instanceof ep) {
            epVar = (ep) za1Var;
            int i = epVar.n;
            if ((i & Integer.MIN_VALUE) != 0) {
                epVar.n = i - Integer.MIN_VALUE;
            } else {
                epVar = new ep(this, za1Var);
            }
        } else {
            epVar = new ep(this, za1Var);
        }
        Object objC0 = epVar.l;
        int i2 = epVar.n;
        if (i2 == 0) {
            gqa.A0(objC0);
            fp fpVar = new fp(str, pn0Var, this, null);
            epVar.n = 1;
            objC0 = oq4.c0(this.a, fpVar, epVar);
            tc1 tc1Var = tc1.b;
            if (objC0 == tc1Var) {
                return tc1Var;
            }
        } else {
            if (i2 != 1) {
                dk9.u("call to 'resume' before 'invoke' with coroutine");
                return null;
            }
            gqa.A0(objC0);
        }
        return ((lc7) objC0).b;
    }

    /* JADX WARN: Code duplicated, block: B:7:0x0013  */
    public final Object b(pn0 pn0Var, za1 za1Var) {
        dp dpVar;
        if (za1Var instanceof dp) {
            dpVar = (dp) za1Var;
            int i = dpVar.n;
            if ((i & Integer.MIN_VALUE) != 0) {
                dpVar.n = i - Integer.MIN_VALUE;
            } else {
                dpVar = new dp(this, za1Var);
            }
        } else {
            dpVar = new dp(this, za1Var);
        }
        Object obj = dpVar.l;
        int i2 = dpVar.n;
        if (i2 != 0) {
            if (i2 == 1) {
                gqa.A0(obj);
                return ((lc7) obj).b;
            }
            dk9.u("call to 'resume' before 'invoke' with coroutine");
            return null;
        }
        gqa.A0(obj);
        dpVar.n = 1;
        Object objA = a("https://api.netmonitor.ing/v1/cell", pn0Var, dpVar);
        Object obj2 = tc1.b;
        return objA == obj2 ? obj2 : objA;
    }

    /* JADX WARN: Code duplicated, block: B:8:0x0016  */
    public final Object c(String str, double d, double d2, String str2, String str3, String str4, za1 za1Var) {
        gp gpVar;
        if (za1Var instanceof gp) {
            gpVar = (gp) za1Var;
            int i = gpVar.n;
            if ((i & Integer.MIN_VALUE) != 0) {
                gpVar.n = i - Integer.MIN_VALUE;
            } else {
                gpVar = new gp(this, za1Var);
            }
        } else {
            gpVar = new gp(this, za1Var);
        }
        gp gpVar2 = gpVar;
        Object objC0 = gpVar2.l;
        int i2 = gpVar2.n;
        if (i2 == 0) {
            gqa.A0(objC0);
            hp hpVar = new hp(str, d, d2, this, str3, str4, str2, null);
            gpVar2.n = 1;
            objC0 = oq4.c0(this.a, hpVar, gpVar2);
            tc1 tc1Var = tc1.b;
            if (objC0 == tc1Var) {
                return tc1Var;
            }
        } else {
            if (i2 != 1) {
                dk9.u("call to 'resume' before 'invoke' with coroutine");
                return null;
            }
            gqa.A0(objC0);
        }
        return ((lc7) objC0).b;
    }

    /* JADX WARN: Code duplicated, block: B:8:0x0016  */
    public final Object d(String str, double d, double d2, String str2, String str3, String str4, za1 za1Var) {
        ip ipVar;
        if (za1Var instanceof ip) {
            ipVar = (ip) za1Var;
            int i = ipVar.n;
            if ((i & Integer.MIN_VALUE) != 0) {
                ipVar.n = i - Integer.MIN_VALUE;
            } else {
                ipVar = new ip(this, za1Var);
            }
        } else {
            ipVar = new ip(this, za1Var);
        }
        ip ipVar2 = ipVar;
        Object objC0 = ipVar2.l;
        int i2 = ipVar2.n;
        if (i2 == 0) {
            gqa.A0(objC0);
            jp jpVar = new jp(str, d, d2, this, str3, str4, str2, null);
            ipVar2.n = 1;
            objC0 = oq4.c0(this.a, jpVar, ipVar2);
            tc1 tc1Var = tc1.b;
            if (objC0 == tc1Var) {
                return tc1Var;
            }
        } else {
            if (i2 != 1) {
                dk9.u("call to 'resume' before 'invoke' with coroutine");
                return null;
            }
            gqa.A0(objC0);
        }
        return ((lc7) objC0).b;
    }

    /* JADX WARN: Code duplicated, block: B:7:0x0013  */
    public final Object e(pn0 pn0Var, za1 za1Var) {
        kp kpVar;
        if (za1Var instanceof kp) {
            kpVar = (kp) za1Var;
            int i = kpVar.n;
            if ((i & Integer.MIN_VALUE) != 0) {
                kpVar.n = i - Integer.MIN_VALUE;
            } else {
                kpVar = new kp(this, za1Var);
            }
        } else {
            kpVar = new kp(this, za1Var);
        }
        Object obj = kpVar.l;
        int i2 = kpVar.n;
        if (i2 != 0) {
            if (i2 == 1) {
                gqa.A0(obj);
                return ((lc7) obj).b;
            }
            dk9.u("call to 'resume' before 'invoke' with coroutine");
            return null;
        }
        gqa.A0(obj);
        kpVar.n = 1;
        Object objA = a("https://api.netmonitor.ing/v1/searchByParameters", pn0Var, kpVar);
        Object obj2 = tc1.b;
        return objA == obj2 ? obj2 : objA;
    }
}
