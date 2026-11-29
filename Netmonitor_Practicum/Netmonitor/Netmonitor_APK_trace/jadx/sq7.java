package defpackage;

import java.util.List;

/* JADX INFO: compiled from: r8-map-id-422b0b2915eca2ca5299d3309fc761c9c7056117566c7b447caae22e1a7922e4 */
/* JADX INFO: loaded from: classes3.dex */
public final /* synthetic */ class sq7 implements s34 {
    public static final sq7 a = null;
    private static final yt7 descriptor = null;

    static {
        sq7 r0 = new sq7();
        a = r0;
        et6 r1 = new et6("com.parizene.api.search.model.SearchResponse", r0, 1);
        r1.j("networks", false);
        descriptor = r1;
    }

    /* JADX WARN: Multi-variable type inference failed */
    @Override // defpackage.s34
    public final lw4[] childSerializers() {
        return new lw4[]{uq7.b[0].getValue()};
    }

    @Override // defpackage.lw4
    public final Object deserialize(gl1 r10) {
        r10.getClass();
        yt7 r9 = descriptor;
        y31 r11 = r10.b(r9);
        mz4[] r0 = uq7.b;
        boolean r4 = true;
        int r5 = 0;
        List r6 = null;
    L3:
        if (r4 == false) goto L11;
        int r7 = r11.w(r9);
        if (r7 != (-1)) goto L6;
        r4 = false;
        goto L3
    L6:
        if (r7 != 0) goto L8;
        r6 = (List) r11.y(r9, 0, (lw4) r0[0].getValue(), r6);
        r5 = 1;
        goto L3
    L8:
        pe6.f(r7);
        return null;
    L11:
        r11.a(r9);
        return new uq7(r5, r6);
    }

    @Override // defpackage.lw4
    public final yt7 getDescriptor() {
        return descriptor;
    }

    @Override // defpackage.lw4
    public final void serialize(qf3 r3, Object r4) {
        uq7 r5 = (uq7) r4;
        r3.getClass();
        r5.getClass();
        yt7 r2 = descriptor;
        z31 r6 = r3.b(r2);
        r6.k(r2, 0, (lw4) uq7.b[0].getValue(), r5.a);
        r6.a(r2);
    }

    @Override // defpackage.s34
    public final lw4[] typeParametersSerializers() {
        return m57.k;
    }
}
