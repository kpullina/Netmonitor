package defpackage;

/* JADX INFO: compiled from: r8-map-id-422b0b2915eca2ca5299d3309fc761c9c7056117566c7b447caae22e1a7922e4 */
/* JADX INFO: loaded from: classes3.dex */
public final /* synthetic */ class sm0 implements s34 {
    public static final sm0 a = null;
    private static final yt7 descriptor = null;

    static {
        sm0 r0 = new sm0();
        a = r0;
        et6 r1 = new et6("com.parizene.api.search.model.Cell", r0, 7);
        r1.j("radio", false);
        r1.j("lac", false);
        r1.j("cid", false);
        r1.j("lat", false);
        r1.j("lon", false);
        r1.j("range", false);
        r1.j("cell_id", true);
        descriptor = r1;
    }

    @Override // defpackage.s34
    public final lw4[] childSerializers() {
        lw4 r4 = cr5.D(eo0.a);
        ko4 r1 = ko4.a;
        h73 r2 = h73.a;
        return new lw4[]{bc8.a, r1, mc5.a, r2, r2, r1, r4};
    }

    @Override // defpackage.lw4
    public final Object deserialize(gl1 r22) {
        r22.getClass();
        yt7 r0 = descriptor;
        y31 r1 = r22.b(r0);
        int r10 = 0;
        int r12 = 0;
        int r19 = 0;
        String r11 = null;
        long r13 = 0;
        double r15 = 0.0d;
        double r17 = 0.0d;
        boolean r5 = true;
        go0 r6 = null;
    L3:
        if (r5 == false) goto L16;
        int r7 = r1.w(r0);
        switch(r7) {
            case -1: goto L15;
            case 0: goto L14;
            case 1: goto L13;
            case 2: goto L12;
            case 3: goto L11;
            case 4: goto L10;
            case 5: goto L9;
            case 6: goto L8;
            default: goto L6;
        };
    L6:
        pe6.f(r7);
        return null;
    L9:
        r19 = r1.m(r0, 5);
        r10 = r10 | 32;
        goto L3
    L10:
        r17 = r1.E(r0, 4);
        r10 = r10 | 16;
        goto L3
    L11:
        r15 = r1.E(r0, 3);
        r10 = r10 | 8;
        goto L3
    L12:
        r13 = r1.r(r0, 2);
        r10 = r10 | 4;
        goto L3
    L13:
        r12 = r1.m(r0, 1);
        r10 = r10 | 2;
        goto L3
    L14:
        r11 = r1.j(r0, 0);
        r10 = r10 | 1;
        goto L3
    L15:
        r5 = false;
        goto L3
    L8:
        r6 = (go0) r1.o(r0, 6, eo0.a, r6);
        r10 = r10 | 64;
        goto L3
    L16:
        r1.a(r0);
        return new um0(r10, r11, r12, r13, r15, r17, r19, r6);
    }

    @Override // defpackage.lw4
    public final yt7 getDescriptor() {
        return descriptor;
    }

    @Override // defpackage.lw4
    public final void serialize(qf3 r5, Object r6) {
        um0 r7 = (um0) r6;
        r5.getClass();
        r7.getClass();
        yt7 r4 = descriptor;
        z31 r8 = r5.b(r4);
        String r0 = r7.a;
        go0 r1 = r7.g;
        r8.p(r4, 0, r0);
        r8.A(1, r7.b, r4);
        r8.g(r4, 2, r7.c);
        r8.l(r4, 3, r7.d);
        r8.l(r4, 4, r7.e);
        r8.A(5, r7.f, r4);
        if (r8.e(r4, 6) == true) goto L6;
        if (r1 != null) goto L6;
    L7:
        r8.a(r4);
        return;
    L6:
        r8.q(r4, 6, eo0.a, r1);
        goto L7
    }

    @Override // defpackage.s34
    public final lw4[] typeParametersSerializers() {
        return m57.k;
    }
}
