#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x54f31e5a

# Compiled with Coconut version 3.4.0-post_dev140
# This file was compiled from ../../prelude-source/tests/test_ecc.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Crypto.PubKey.ECC, the Edwards and Montgomery curves, and their X.509."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
    _coconut_pop_path = False
    _coconut_other_header = None
    if _coconut_cached__coconut__ is None or getattr(_coconut_cached__coconut__, "_coconut_header_info", None) != _coconut_header_info and _coconut_os.path.dirname(_coconut_cached__coconut__.__file__ or "") != _coconut_file_dir:
        # (when the header in sys.modules is another package's, compiled by another version of Coconut or with other options,
        #  use the header that was already loaded for this package if there is one, since running it again would give
        #  this module different built-ins than the rest of its package, and put the other package's header back afterwards)
        _coconut_other_header = _coconut_cached__coconut__
        if _coconut_other_header is not None:
            _coconut_sys.modules['_coconut_cached__coconut__'] = _coconut_other_header
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_loaded_header = _coconut_headers.get(_coconut_header_info, _coconut_headers.get(_coconut_file_dir))
        if _coconut_loaded_header is not None:
            _coconut_sys.modules['__coconut__'] = _coconut_loaded_header
        else:
            _coconut_sys.modules.pop('__coconut__', None)
            _coconut_sys.path.insert(0, _coconut_file_dir)
            _coconut_pop_path = True
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
            if not _coconut_module_name:
                _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
                if not (_coconut_module_name[:1].isalpha() and _coconut_module_name.replace("_", "").isalnum() and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py"))):
                    _coconut_module_name = None
            if _coconut_module_name:
                _coconut_full_module_name = str(_coconut_module_name + ".__coconut__")
                import __coconut__ as _coconut__coconut__
                _coconut__coconut__.__name__ = _coconut_full_module_name
                for _coconut_v in vars(_coconut__coconut__).values():
                    if getattr(_coconut_v, "__module__", None) == '__coconut__':
                        try:
                            _coconut_v.__module__ = _coconut_full_module_name
                        except AttributeError:
                            _coconut_v_type = type(_coconut_v)
                            if getattr(_coconut_v_type, "__module__", None) == '__coconut__':
                                _coconut_v_type.__module__ = _coconut_full_module_name
                _coconut_sys.modules[_coconut_full_module_name] = _coconut__coconut__
from __coconut__ import *  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_unionable, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_lazy_list, _coconut_isinstance, _coconut_checkable, _coconut_matched_class, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_chain, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotated, _coconut_lazy_annotated_method, _coconut_lazy_annotated_in, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
if not TYPE_CHECKING:
    if _coconut_pop_path:
        _coconut_sys.path.pop(0)
        _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
        if _coconut_loaded_header is not None:
            _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
            _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
            _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
    if _coconut_other_header is not None:
        _coconut_sys.modules['__coconut__'] = _coconut_other_header
if not TYPE_CHECKING:
    try:
        __file__ = _coconut_os.path.abspath(__file__) if __file__ else __file__
    except NameError:
        pass
    else:
        if __file__ and '__coconut_cache__' in __file__:
            _coconut_file_comps = []
            while __file__:
                __file__, _coconut_file_comp = _coconut_os.path.split(__file__)
                if not _coconut_file_comp:
                    _coconut_file_comps.append(__file__)
                    break
                if _coconut_file_comp != '__coconut_cache__':
                    _coconut_file_comps.append(_coconut_file_comp)
            __file__ = _coconut_os.path.join(*reversed(_coconut_file_comps))

# Compiled Coconut: -----------------------------------------------------------



import base64  #3 (line in Coconut source)
if TYPE_CHECKING:  #4 (line in Coconut source)
    import typing as T  #4 (line in Coconut source)
else:  #4 (line in Coconut source)
    try:  #4 (line in Coconut source)
        T = _coconut.typing  #4 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #4 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #4 (line in Coconut source)

import pytest  #6 (line in Coconut source)

from prelude.base.io import unIO  #8 (line in Coconut source)
from prelude.base.show import show  #9 (line in Coconut source)
from prelude.base.types import Just  #10 (line in Coconut source)
from prelude.base.types import Left  #10 (line in Coconut source)
from prelude.base.types import maybe  #10 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Crypto.Error")  # NOQA (all of it is tested)  #11 (line in Coconut source)
from prelude.Crypto.Error import *  # NOQA (all of it is tested)  #11 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (all of it is tested)  #11 (line in Coconut source)
from prelude.Crypto.Hash import hashWith  #12 (line in Coconut source)
from prelude.Crypto.Hash.Algorithms import SHA256  #13 (line in Coconut source)
from prelude.Crypto.PubKey import Curve448  #14 (line in Coconut source)
from prelude.Crypto.PubKey import Curve25519  #14 (line in Coconut source)
from prelude.Crypto.PubKey import Ed448  #14 (line in Coconut source)
from prelude.Crypto.PubKey import Ed25519  #14 (line in Coconut source)
from prelude.Crypto.PubKey.ECC import ECDSA  #15 (line in Coconut source)
from prelude.Crypto.PubKey.ECC.DH import calculatePublic  #16 (line in Coconut source)
from prelude.Crypto.PubKey.ECC.DH import generatePrivate  #16 (line in Coconut source)
from prelude.Crypto.PubKey.ECC.DH import getShared  #16 (line in Coconut source)
from prelude.Crypto.PubKey.ECC.Generate import generate  #17 (line in Coconut source)
from prelude.Crypto.PubKey.ECC.Generate import generateQ  #17 (line in Coconut source)
_coconut_star_import_1 = _coconut_star_import(_coconut.globals(), "prelude.Crypto.PubKey.ECC.Prim")  # NOQA (all of it is tested)  #18 (line in Coconut source)
from prelude.Crypto.PubKey.ECC.Prim import *  # NOQA (all of it is tested)  #18 (line in Coconut source)
_coconut_star_import_1.finish()  # NOQA (all of it is tested)  #18 (line in Coconut source)
_coconut_star_import_2 = _coconut_star_import(_coconut.globals(), "prelude.Crypto.PubKey.ECC.Types")  # NOQA (all of it is tested)  #19 (line in Coconut source)
from prelude.Crypto.PubKey.ECC.Types import *  # NOQA (all of it is tested)  #19 (line in Coconut source)
_coconut_star_import_2.finish()  # NOQA (all of it is tested)  #19 (line in Coconut source)
_coconut_star_import_3 = _coconut_star_import(_coconut.globals(), "prelude.Data.X509")  # NOQA (all of it is tested)  #20 (line in Coconut source)
from prelude.Data.X509 import *  # NOQA (all of it is tested)  #20 (line in Coconut source)
_coconut_star_import_3.finish()  # NOQA (all of it is tested)  #20 (line in Coconut source)
from prelude.Data.X509.Memory import readKeyFileFromMemory  #21 (line in Coconut source)
from prelude.Data.X509.Memory import readPubKeyFileFromMemory  #21 (line in Coconut source)
from prelude.tests.helpers import raised  #22 (line in Coconut source)


# (test_rsa has P-256; the larger binary curves work in the same way, but slowly)
_CURVES = [SEC_p192k1(), SEC_p256k1(), SEC_p521r1(), SEC_t113r1(), SEC_t163k1()]  #26 (line in Coconut source)


@pytest.mark.parametrize("name", _CURVES, ids=show)  #29 (line in Coconut source)
def test_points(name):  #30 (line in Coconut source)
    curve = getCurveByName(name)  #31 (line in Coconut source)
    g, n = T.cast(Point, common_curve(curve).ecc_g), common_curve(curve).ecc_n  #32 (line in Coconut source)
    assert isPointValid(curve, g) and isPointInSubgroup(curve, g)  #33 (line in Coconut source)
    assert not isPointValid(curve, g._replace(x=g.x ^ 1))  #34 (line in Coconut source)
    sums = list(scan(lambda p, _: pointAdd(curve, p, g), range(8), PointO()))  #35 (line in Coconut source)
    assert sums == [pointMul(curve, k, g) for k in range(9)]  #36 (line in Coconut source)
    assert pointDouble(curve, g) == sums[2]  #37 (line in Coconut source)
    assert pointMul(curve, n, g) == PointO()  #38 (line in Coconut source)
    assert pointMul(curve, n - 1, g) == pointMul(curve, -1, g) == pointNegate(curve, g)  #39 (line in Coconut source)
    assert pointAdd(curve, g, pointNegate(curve, g)) == PointO()  #40 (line in Coconut source)
    assert pointAddTwoMuls(curve, 3, g, 4, sums[1]) == sums[7]  #41 (line in Coconut source)
    assert all(  #42 (line in Coconut source)
        (decodePoint(curve, encode(curve, p)) == CryptoPassed(p)  #43 (line in Coconut source)
        for p in sums[1:]  #44 (line in Coconut source)
        for encode in (encodePoint, encodePointCompressed)))  #45 (line in Coconut source)



@pytest.mark.parametrize("name", _CURVES, ids=show)  #49 (line in Coconut source)
def test_signatures(name):  #50 (line in Coconut source)
    curve = getCurveByName(name)  #51 (line in Coconut source)
    public, private = unIO(generate(curve))  #52 (line in Coconut source)
    signed = unIO(ECDSA.signExtendedDigest(private, hashWith(SHA256(), b"hi")))  #53 (line in Coconut source)
    assert ECDSA.verify(SHA256(), public, signed.signature, b"hi")  #54 (line in Coconut source)
    assert not ECDSA.verify(SHA256(), public, signed.signature, b"ho")  #55 (line in Coconut source)
    assert ECDSA.recover(SHA256(), curve, signed, b"hi") == Just(public)  #56 (line in Coconut source)
    n = common_curve(curve).ecc_n  #57 (line in Coconut source)
    assert not any(  #58 (line in Coconut source)
        (ECDSA.verify(SHA256(), public, ECDSA.Signature(r, s), b"hi")  #59 (line in Coconut source)
        for r, s in ((0, 1), (1, 0), (n, 1), (1, n))))  #60 (line in Coconut source)
    other = unIO(generatePrivate(curve))  #62 (line in Coconut source)
    assert getShared(curve, other, public.public_q) == (  #63 (line in Coconut source)
        getShared(curve, private.private_d, calculatePublic(curve, other)))  #64 (line in Coconut source)



_P256 = getCurveByName(SEC_p256r1())  #68 (line in Coconut source)
_KEY = ECDSA.PrivateKey(  #69 (line in Coconut source)
    _P256, 0xC9AFA9D845BA75166B5C215767B1D6934E50C3DB36E89B127B8A622B120F6721)  #70 (line in Coconut source)


def test_deterministic():  #74 (line in Coconut source)
    """RFC 6979, A.2.5"""  #75 (line in Coconut source)
    digest = hashWith(SHA256(), b"sample")  #76 (line in Coconut source)
    assert ECDSA.deterministicNonce(SHA256(), _KEY, digest, Just) == (  #77 (line in Coconut source)
        0xA6E3C57DD01ABE90086538398355DD4C3B17AA873382B0F24D6129493D8AAD60)  #78 (line in Coconut source)
    signature = ECDSA.deterministicNonce(  #80 (line in Coconut source)
        SHA256(), _KEY, digest, _coconut_complex_partial(ECDSA.signDigestWith, {1: _KEY, 2: digest}, 3, ()))  #81 (line in Coconut source)
    assert signature.sign_r == (  #83 (line in Coconut source)
        0xEFD48B2AACB6A8FD1140DD9CD45E81D69D2C877B56AAF991C34D0EA84EAF3716)  #84 (line in Coconut source)
    # (of s and -s, the smaller, as in Haskell, which isn't what's in the RFC)
    n = common_curve(_P256).ecc_n  #87 (line in Coconut source)
    s = 0xF7CB1C942D657C41D436C7A1B6E29F65F3E900DBB9AFF4064DC4AB2F843ACDA8  #88 (line in Coconut source)
    assert signature.sign_s == min(s, n - s)  #89 (line in Coconut source)
    public = ECDSA.PublicKey(_P256, generateQ(_P256, _KEY.private_d))  #90 (line in Coconut source)
    assert ECDSA.verifyDigest(public, signature, digest)  #91 (line in Coconut source)
    assert ECDSA.verifyDigest(public, signature._replace(sign_s=s), digest)  #92 (line in Coconut source)
    assert str(_KEY.private_d) not in show(_KEY) + repr(_KEY)  #93 (line in Coconut source)



def test_bad_points():  #96 (line in Coconut source)
    curve, g = _P256, T.cast(Point, common_curve(_P256).ecc_g)  #97 (line in Coconut source)
    text = encodePoint(curve, g)  #98 (line in Coconut source)
    assert [  #99 (line in Coconut source)
        (isinstance)(decodePoint(curve, b), CryptoFailed)  #100 (line in Coconut source)
        for b in (b"", b"\x00", b"\x05" + text[1:], text[:-1], text[:-1] + b"\x00")  #101 (line in Coconut source)
        ] == [True,] * 5  #102 (line in Coconut source)
    assert (isinstance)(raised(_coconut_implicit_lambda(lambda _=None: getShared(curve, 5, g._replace(x=g.x ^ 1)))), (  #103 (line in Coconut source)
        CryptoException))  #104 (line in Coconut source)



def test_failures():  #108 (line in Coconut source)
    bad: CryptoFailable[T.Any] = Ed25519.publicKey(b"short")  #109 (line in Coconut source)
    assert bad == CryptoFailed(CryptoError_PublicKeySizeInvalid())  #110 (line in Coconut source)
    assert eitherCryptoError(bad) == Left(CryptoError_PublicKeySizeInvalid())  #111 (line in Coconut source)
    assert (  #112 (line in Coconut source)
        onCryptoFailure(show, const("fine"), bad) == "CryptoError_PublicKeySizeInvalid")  #113 (line in Coconut source)
    assert (isinstance)(raised(_coconut_implicit_lambda(lambda _=None: throwCryptoError(bad))), CryptoException)  #115 (line in Coconut source)
    assert (isinstance)(raised(_coconut_implicit_lambda(lambda _=None: unIO(throwCryptoErrorIO(bad)))), CryptoException)  #116 (line in Coconut source)
    assert maybe(0, len, maybeCryptoError(Ed25519.publicKey(bytes(32)))) == 32  #117 (line in Coconut source)


# Edwards curves:



_ED25519 = bytes.fromhex(  #123 (line in Coconut source)
    "4ccd089b28ff96da9db6c346ec114e0f5b8a319f35aba624da8cf6ed4fb8a6fb")  #124 (line in Coconut source)


_SIGNED = [(  #128 (line in Coconut source)
        # RFC 8032's second example
        Ed25519,  #131 (line in Coconut source)
        _ED25519,  #132 (line in Coconut source)
        b"\x72",  #133 (line in Coconut source)
        "3d4017c3e843895a92b70aa74d1b7ebc9c982ccf2ec4968cc0cd55f12af4660c",  #134 (line in Coconut source)
        "92a009a9f0d4cab8720e820b5f642540a2b27b5416503f8fb3762223ebdb69da"  #135 (line in Coconut source)
        + "085ac1e43e15996e458f3613d0f11d8c387b2eaeb4302aeeb00d291612bb0c00"), (  #136 (line in Coconut source)
        # OpenSSL's
        Ed448,  #140 (line in Coconut source)
        bytes(range(57)),  #141 (line in Coconut source)
        b"hello",  #142 (line in Coconut source)
        "18d0a70e42a742dfb561279893385061d7b4dad8f6feed4791eaab66b2f4a4f02fc09462a8bfb184"  #143 (line in Coconut source)
        + "2d0bac60e8a1b3e55ba2407f33226f3800",  #144 (line in Coconut source)
        "74f867f4a5fe3173c2f7f89ceafeffe9c1094a43c12b2c6f6f9209b81ff68414c5f4ccd4285ac071"  #145 (line in Coconut source)
        + "9d84bce2c80ad72da76f233cb2fe4d2200fa8b608a616f7e5a35fa5cdd17470014b526943dfd55"  #146 (line in Coconut source)
        + "d618dccc7d41d32a9ac687a3fcee88b8cbf527f8e6d0dd5e834fe6c85e8f47e7f22900")]  #147 (line in Coconut source)


@pytest.mark.parametrize(  #152 (line in Coconut source)
    "curve, secret, message, public, signature", _SIGNED, ids=["Ed25519", "Ed448"])  #153 (line in Coconut source)
def test_edwards(curve, secret, message, public, signature):  #155 (line in Coconut source)
    key = throwCryptoError(curve.secretKey(secret))  #156 (line in Coconut source)
    pub = curve.toPublic(key)  #157 (line in Coconut source)
    signed = curve.sign(key, pub, message)  #158 (line in Coconut source)
    assert (bytes(pub).hex(), bytes(signed).hex()) == (public, signature)  #159 (line in Coconut source)
    assert curve.verify(pub, message, signed)  #160 (line in Coconut source)
    assert not curve.verify(pub, message + b"!", signed)  #161 (line in Coconut source)
    assert not any(  #162 (line in Coconut source)
        (curve.verify(pub, message, throwCryptoError(curve.signature(b)))  #163 (line in Coconut source)
        for b in (bytes(len(signed)), b"\xff" * len(signed))))  #164 (line in Coconut source)
    assert secret.hex() not in show(key) + repr(key) + str(key)  #166 (line in Coconut source)
    new = unIO(curve.generateSecretKey())  #167 (line in Coconut source)
    mine = curve.toPublic(new)  #168 (line in Coconut source)
    assert curve.verify(mine, b"", curve.sign(new, mine, b""))  #169 (line in Coconut source)
    # a key's signature can't be made with another's public key, which would
    # give the secret away
    assert curve.sign(new, pub, b"") == curve.sign(new, mine, b"")  #172 (line in Coconut source)



_SHARED = [(  #175 (line in Coconut source)
        Curve25519,  #177 (line in Coconut source)
        32,  #178 (line in Coconut source)
        "358072d6365880d1aeea329adf9121383851ed21a28e3b75e965d0d2cd166254",  #179 (line in Coconut source)
        "9663aa1da97e848a914a436d04163dfbb89178f107f1b5b77ed3854203382854"), (  #180 (line in Coconut source)
        Curve448,  #183 (line in Coconut source)
        56,  #184 (line in Coconut source)
        "0ed67b03d17aeb25a19d66518441e746220d612819248cbf65a7d05d1513ff15032bad4a001434ae"  #185 (line in Coconut source)
        + "f7354ebcc4f9ed6708e484ea8bb645a9",  #186 (line in Coconut source)
        "a0d671860a4edfa81ba07bd639e3952857b3c23d3707a57a8388eb846f8280e621776a93074dfc07"  #187 (line in Coconut source)
        + "6e7a8a3ffe038609a582b8e0f2327b84")]  #188 (line in Coconut source)


@pytest.mark.parametrize("curve, size, public, shared", _SHARED, ids=["X25519", "X448"])  #193 (line in Coconut source)
def test_montgomery(curve, size, public, shared):  #194 (line in Coconut source)
    """As OpenSSL has them."""  #195 (line in Coconut source)
    a = throwCryptoError(curve.secretKey(bytes(range(size))))  #196 (line in Coconut source)
    b = throwCryptoError(curve.secretKey(bytes(range(size, 2 * size))))  #197 (line in Coconut source)
    assert bytes(curve.toPublic(b)).hex() == public  #198 (line in Coconut source)
    assert bytes(curve.dh(curve.toPublic(b), a)).hex() == shared  #199 (line in Coconut source)
    assert curve.dh(curve.toPublic(a), b) == curve.dh(curve.toPublic(b), a)  #200 (line in Coconut source)
    new = unIO(curve.generateSecretKey())  #201 (line in Coconut source)
    assert len(bytes(new)) == size and new != a  #202 (line in Coconut source)


# Keys in files, which OpenSSL made:



def _pem(name: str, text: str) -> bytes:  #208 (line in Coconut source)
    return f"-----BEGIN {name}-----\n{text}\n-----END {name}-----\n".encode()  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pem)  #208 (line in Coconut source)


_FILES = [(  #212 (line in Coconut source)
        "MC4CAQAwBQYDK2VwBCIEIEzNCJso/5banbbDRuwRTg9bijGfNaumJNqM9u1PuKb7",  #214 (line in Coconut source)
        "MCowBQYDK2VwAyEAPUAXw+hDiVqStwqnTRt+vJyYLM8uxJaMwM1V8Sr0Zgw=",  #215 (line in Coconut source)
        PrivKeyEd25519(throwCryptoError(Ed25519.secretKey(_ED25519))),  #216 (line in Coconut source)
        lambda k: PubKeyEd25519(Ed25519.toPublic(k))), (  #217 (line in Coconut source)
        "MEcCAQAwBQYDK2VxBDsEOQABAgMEBQYHCAkKCwwNDg8QERITFBUWFxgZGhscHR4fICEiIyQlJicoKSor"  #220 (line in Coconut source)
        + "LC0uLzAxMjM0NTY3OA==",  #221 (line in Coconut source)
        "MEMwBQYDK2VxAzoAGNCnDkKnQt+1YSeYkzhQYde02tj2/u1HkeqrZrL0pPAvwJRiqL+xhC0LrGDoobPl"  #222 (line in Coconut source)
        + "W6JAfzMibzgA",  #223 (line in Coconut source)
        PrivKeyEd448(throwCryptoError(Ed448.secretKey(bytes(range(57))))),  #224 (line in Coconut source)
        lambda k: PubKeyEd448(Ed448.toPublic(k))), (  #225 (line in Coconut source)
        "MC4CAQAwBQYDK2VuBCIEIAABAgMEBQYHCAkKCwwNDg8QERITFBUWFxgZGhscHR4f",  #228 (line in Coconut source)
        "MCowBQYDK2VuAyEAj0DFrbaPJWJK5bIU6nZ6bslNgp09e14a0bpvPiE4KF8=",  #229 (line in Coconut source)
        PrivKeyX25519(throwCryptoError(Curve25519.secretKey(bytes(range(32))))),  #230 (line in Coconut source)
        lambda k: PubKeyX25519(Curve25519.toPublic(k))), (  #231 (line in Coconut source)
        "MEYCAQAwBQYDK2VvBDoEOAABAgMEBQYHCAkKCwwNDg8QERITFBUWFxgZGhscHR4fICEiIyQlJicoKSor"  #234 (line in Coconut source)
        + "LC0uLzAxMjM0NTY3",  #235 (line in Coconut source)
        "MEIwBQYDK2VvAzkAPG/R0Clg4NnpMwj8ZXNhQcMNsweXf4G3sQmW5R5T9XPlyGYhIF/0kSCdO3zXkzQo"  #236 (line in Coconut source)
        + "F3uk3vrhTcE=",  #237 (line in Coconut source)
        PrivKeyX448(throwCryptoError(Curve448.secretKey(bytes(range(56))))),  #238 (line in Coconut source)
        lambda k: PubKeyX448(Curve448.toPublic(k)))]  #239 (line in Coconut source)


@pytest.mark.parametrize(  #244 (line in Coconut source)
    "private, public, key, to_public", _FILES, ids=["Ed25519", "Ed448", "X25519", "X448"])  #245 (line in Coconut source)
def test_key_files(private, public, key, to_public):  #247 (line in Coconut source)
    assert readKeyFileFromMemory(_pem("PRIVATE KEY", private)) == [key,]  #248 (line in Coconut source)
    assert readPubKeyFileFromMemory(_pem("PUBLIC KEY", public)) == [to_public(key[0]),]  #249 (line in Coconut source)



_SEC1 = (  #252 (line in Coconut source)
    "MIGkAgEBBDAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAq1SpjOsfCtKgBwYFK4EEACKh"  #253 (line in Coconut source)
    + "ZANiAATYoX5VuOL0e8Np/ZYWaVzic9zk4weDCmX1pKmqiWfJh67qetNlZ3oTv9ZcP+WmaTm9xTVCxSE6UTRd"  #254 (line in Coconut source)
    + "uoIgq7I8cWWaTYULO7r/jQNb0IpZ6zIJnJapBJ5NfUNc9nVxO8g=")  #255 (line in Coconut source)

_CERTIFICATE = base64.b64decode(  #258 (line in Coconut source)
    "MIIBFjCByaADAgECAgEBMAUGAytlcDAPMQ0wCwYDVQQDDAR0ZXN0MB4XDTIwMDEwMTAwMDAwMFoXDTQwMDEwMTAw"  #259 (line in Coconut source)
    + "MDAwMFowDzENMAsGA1UEAwwEdGVzdDB2MBAGByqGSM49AgEGBSuBBAAiA2IABNihflW44vR7w2n9lhZpXOJz"  #260 (line in Coconut source)
    + "3OTjB4MKZfWkqaqJZ8mHrup602VnehO/1lw/5aZpOb3FNULFITpRNF26giCrsjxxZZpNhQs7uv+NA1vQilnr"  #261 (line in Coconut source)
    + "MgmclqkEnk19Q1z2dXE7yDAFBgMrZXADQQDeBOFxXEZDrqENbrvxmncfQtuE59u5GF4HMAkcLOPnEhl901Jb"  #262 (line in Coconut source)
    + "v1+Ujctvx0mskGjiqSyoaJ1JcaJ+3I+iKKYM")  #263 (line in Coconut source)


def test_curve_files():  #267 (line in Coconut source)
    d = 12345678901234567890  #268 (line in Coconut source)
    assert readKeyFileFromMemory(_pem("EC PRIVATE KEY", _SEC1)) == [  #269 (line in Coconut source)
        PrivKeyEC(SEC_p384r1(), d),]  #270 (line in Coconut source)
    curve = getCurveByName(SEC_p384r1())  #272 (line in Coconut source)
    assert certPubKey(_CERTIFICATE) == (  #273 (line in Coconut source)
        PubKeyEC(SEC_p384r1(), encodePoint(curve, generateQ(curve, d))))  #274 (line in Coconut source)
    assert (isinstance)(raised(_coconut_implicit_lambda(lambda _=None: certPubKey(_CERTIFICATE[:99]))), ValueError)  #276 (line in Coconut source)
    assert str(d) not in show(PrivKeyEC(SEC_p384r1(), d))  #277 (line in Coconut source)
