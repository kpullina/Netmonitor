package defpackage;

import java.util.List;

/* JADX INFO: compiled from: r8-map-id-422b0b2915eca2ca5299d3309fc761c9c7056117566c7b447caae22e1a7922e4 */
/* JADX INFO: loaded from: classes3.dex */
public final /* synthetic */ class n66 implements s34 {
    public static final n66 a = null;
    private static final yt7 descriptor = null;

    static {
        n66 r0 = new n66();
        a = r0;
        et6 r1 = new et6("com.parizene.api.search.model.Network", r0, 6);
        r1.j("mcc", false);
        r1.j("mnc", false);
        r1.j("country", true);
        r1.j("name", true);
        r1.j("cells", false);
        r1.j("plmnId", true);
        descriptor = r1;
    }

    /* JADX WARN: Multi-variable type inference failed */
    @Override // defpackage.s34
    public final lw4[] childSerializers() {
        mz4[] r4 = q66.g;
        ko4 r1 = ko4.a;
        bc8 r2 = bc8.a;
        return new lw4[]{r1, r1, cr5.D(r2), cr5.D(r2), r4[4].getValue(), cr5.D(r2)};
    }

    @Override // defpackage.lw4
    public final Object deserialize(gl1 r15) {
        r15.getClass();
        yt7 r14 = descriptor;
        y31 r16 = r15.b(r14);
        mz4[] r0 = q66.g;
        boolean r4 = true;
        int r6 = 0;
        int r7 = 0;
        int r8 = 0;
        String r9 = null;
        String r10 = null;
        List r11 = null;
        String r12 = null;
    L3:
        if (r4 == false) goto L15;
        int r5 = r16.w(r14);
        switch(r5) {
            case -1: goto L14;
            case 0: goto L13;
            case 1: goto L12;
            case 2: goto L11;
            case 3: goto L10;
            case 4: goto L9;
            case 5: goto L8;
            default: goto L6;
        };
    L6:
        pe6.f(r5);
        return null;
    L9:
        r11 = (List) r16.y(r14, 4, (lw4) r0[4].getValue(), r11);
        r6 = r6 | 16;
        goto L3
    L10:
        r10 = (String) r16.o(r14, 3, bc8.a, r10);
        r6 = r6 | 8;
        goto L3
    L11:
        r9 = (String) r16.o(r14, 2, bc8.a, r9);
        r6 = r6 | 4;
        goto L3
    L12:
        r8 = r16.m(r14, 1);
        r6 = r6 | 2;
        goto L3
    L13:
        r7 = r16.m(r14, 0);
        r6 = r6 | 1;
        goto L3
    L14:
        r4 = false;
        goto L3
    L8:
        r12 = (String) r16.o(r14, 5, bc8.a, r12);
        r6 = r6 | 32;
        goto L3
    L15:
        r16.a(r14);
        return new q66(r6, r7, r8, r9, r10, r11, r12);
    }

    @Override // defpackage.lw4
    public final yt7 getDescriptor() {
        return descriptor;
    }

    @Override // defpackage.lw4
    public final void serialize(qf3 r7, Object r8) {
        q66 r9 = (q66) r8;
        r7.getClass();
        r9.getClass();
        yt7 r6 = descriptor;
        z31 r10 = r7.b(r6);
        mz4[] r0 = q66.g;
        int r1 = r9.a;
        String r2 = r9.f;
        String r3 = r9.d;
        String r4 = r9.c;
        r10.A(0, r1, r6);
        r10.A(1, r9.b, r6);
        if (r10.e(r6, 2) == true) goto L6;
        if (r4 != null) goto L6;
    L8:
        if (r10.e(r6, 3) == true) goto L11;
        if (r3 != null) goto L11;
    L12:
        r10.k(r6, 4, (lw4) r0[4].getValue(), r9.e);
        if (r10.e(r6, 5) == true) goto L16;
        if (r2 != null) goto L16;
    L17:
        r10.a(r6);
        return;
    L16:
        r10.q(r6, 5, bc8.a, r2);
    L11:
        r10.q(r6, 3, bc8.a, r3);
    L6:
        r10.q(r6, 2, bc8.a, r4);
        goto L8
    }

    @Override // defpackage.s34
    public final lw4[] typeParametersSerializers() {
        return m57.k;
    }
}
