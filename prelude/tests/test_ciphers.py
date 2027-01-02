#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x3a067052

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/tests/test_ciphers.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Tests for Crypto.Cipher.AES, ChaCha, and ChaChaPoly1305, Crypto.MAC.Poly1305 and CMAC,
Crypto.Data.Padding, Crypto.Skein, and Web.ClientSession.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



import hashlib  #6 (line in Coconut source)
if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

import pytest  #9 (line in Coconut source)

import prelude.Crypto.Cipher.ChaCha as ChaCha  #11 (line in Coconut source)
import prelude.Crypto.Cipher.ChaChaPoly1305 as ChaChaPoly  #12 (line in Coconut source)
import prelude.Crypto.MAC.Poly1305 as Poly1305  #13 (line in Coconut source)
import prelude.tests.cipher_vectors as vectors  #14 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude")  # NOQA (all of it is tested)  #15 (line in Coconut source)
from prelude import *  # NOQA (all of it is tested)  #15 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (all of it is tested)  #15 (line in Coconut source)
_coconut_star_import_1 = _coconut_star_import(_coconut.globals(), "prelude.Crypto.Cipher.AES")  # NOQA (all of it is tested)  #16 (line in Coconut source)
from prelude.Crypto.Cipher.AES import *  # NOQA (all of it is tested)  #16 (line in Coconut source)
_coconut_star_import_1.finish()  # NOQA (all of it is tested)  #16 (line in Coconut source)
_coconut_star_import_2 = _coconut_star_import(_coconut.globals(), "prelude.Crypto.Cipher.Types")  # NOQA (all of it is tested)  #17 (line in Coconut source)
from prelude.Crypto.Cipher.Types import *  # NOQA (all of it is tested)  #17 (line in Coconut source)
_coconut_star_import_2.finish()  # NOQA (all of it is tested)  #17 (line in Coconut source)
_coconut_star_import_3 = _coconut_star_import(_coconut.globals(), "prelude.Crypto.Data.Padding")  # NOQA (all of it is tested)  #18 (line in Coconut source)
from prelude.Crypto.Data.Padding import *  # NOQA (all of it is tested)  #18 (line in Coconut source)
_coconut_star_import_3.finish()  # NOQA (all of it is tested)  #18 (line in Coconut source)
_coconut_star_import_4 = _coconut_star_import(_coconut.globals(), "prelude.Crypto.Error")  # NOQA (all of it is tested)  #19 (line in Coconut source)
from prelude.Crypto.Error import *  # NOQA (all of it is tested)  #19 (line in Coconut source)
_coconut_star_import_4.finish()  # NOQA (all of it is tested)  #19 (line in Coconut source)
from prelude.Crypto.MAC.CMAC import cmac  #20 (line in Coconut source)
from prelude.Crypto.MAC.CMAC import subKeys  #20 (line in Coconut source)
_coconut_star_import_5 = _coconut_star_import(_coconut.globals(), "prelude.Crypto.Skein")  # NOQA (all of it is tested)  #21 (line in Coconut source)
from prelude.Crypto.Skein import *  # NOQA (all of it is tested)  #21 (line in Coconut source)
_coconut_star_import_5.finish()  # NOQA (all of it is tested)  #21 (line in Coconut source)
from prelude.Data.Maybe import fromMaybe  #22 (line in Coconut source)
from prelude.Data.Maybe import isNothing  #22 (line in Coconut source)
from prelude.System.Environment import lookupEnv  #23 (line in Coconut source)
from prelude.tests.helpers import raised  #24 (line in Coconut source)
import prelude.Web.ClientSession as Session  #25 (line in Coconut source)


hexed = bytes.fromhex  #28 (line in Coconut source)


@_coconut_tco  #31 (line in Coconut source)
def aes(key: str) -> AES:  #31 (line in Coconut source)
    _coconut_where_sizes_0: dict[int, type[AES]] = {32: AES128, 48: AES192, 64: AES256}  #33 (line in Coconut source)
    _coconut_where_size_0 = _coconut_where_sizes_0[len(key)]  #34 (line in Coconut source)


    return _coconut_tail_call_of(throwCryptoError)(cipherInit(_coconut_where_size_0, hexed(key)))  #32 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(aes)  #31 (line in Coconut source)


@_coconut_tco  #37 (line in Coconut source)
def iv_of(cipher: BlockCipher, iv: str) -> IV:  #37 (line in Coconut source)
    return _coconut_tail_call_of(fromMaybe)(nullIV(cipher), makeIV(cipher, hexed(iv)))  #38 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iv_of)  #37 (line in Coconut source)


@pytest.mark.parametrize("key, iv, message, encrypted", vectors.CBC)  #41 (line in Coconut source)
@_coconut_lazy_annotated  #42 (line in Coconut source)
def test_cbc(key, iv, message, encrypted) -> None:  #42 (line in Coconut source)
    cipher = aes(key)  #43 (line in Coconut source)
    start = iv_of(cipher, iv)  #44 (line in Coconut source)
    assert cbcEncrypt(cipher, start, hexed(message)).hex() == encrypted  #45 (line in Coconut source)
    assert cbcDecrypt(cipher, start, hexed(encrypted)).hex() == message  #46 (line in Coconut source)
    # The first block of CBC is ECB of it, xor the iv (which is 0 here).
    assert ecbEncrypt(cipher, hexed(message)).hex() == encrypted  #48 (line in Coconut source)
    # Many blocks at once go another way.
    many = [hexed(m) * 50 for m in (message, encrypted)]  #50 (line in Coconut source)
    assert ecbEncrypt(cipher, many[0]) == many[1]  #51 (line in Coconut source)
    assert ecbDecrypt(cipher, many[1]) == many[0]  #52 (line in Coconut source)



@pytest.mark.parametrize("key, iv, message, encrypted", vectors.CTR)  #55 (line in Coconut source)
@_coconut_lazy_annotated  #56 (line in Coconut source)
def test_ctr(key, iv, message, encrypted) -> None:  #56 (line in Coconut source)
    cipher = aes(key)  #57 (line in Coconut source)
    start = iv_of(cipher, iv)  #58 (line in Coconut source)
    assert ctrCombine(cipher, start, hexed(message)).hex() == encrypted  #59 (line in Coconut source)
    assert ctrCombine(cipher, start, hexed(encrypted)).hex() == message  #60 (line in Coconut source)



@pytest.mark.parametrize("key1, key2, iv, message, encrypted", vectors.XTS)  #63 (line in Coconut source)
@_coconut_lazy_annotated  #64 (line in Coconut source)
def test_xts(key1, key2, iv, message, encrypted) -> None:  #64 (line in Coconut source)
    ciphers = aes(key1), aes(key2)  #65 (line in Coconut source)
    start = iv_of(ciphers[0], iv)  #66 (line in Coconut source)
    assert xtsEncrypt(ciphers, start, 0, hexed(message)).hex() == encrypted  #67 (line in Coconut source)
    assert xtsDecrypt(ciphers, start, 0, hexed(encrypted)).hex() == message  #68 (line in Coconut source)
    assert xtsDecrypt(ciphers, start, 1, hexed(encrypted[32:])).hex() == message[32:]  #69 (line in Coconut source)



ccm_modes: dict[int, CCM_M] = {  #72 (line in Coconut source)
    4: CCM_M4(), 6: CCM_M6(), 8: CCM_M8(), 10: CCM_M10(),  #73 (line in Coconut source)
    12: CCM_M12(), 14: CCM_M14(), 16: CCM_M16()}  #74 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #72 (line in Coconut source)


@pytest.mark.parametrize(  #78 (line in Coconut source)
    "mode, key, iv, header, message, encrypted, size, tag", [  #79 (line in Coconut source)
        *(("gcm", *row) for row in vectors.GCM),  #81 (line in Coconut source)
        *(("ocb", *row) for row in vectors.OCB),  #82 (line in Coconut source)
        *(("ccm", *row) for row in vectors.CCM)])  #83 (line in Coconut source)
@_coconut_lazy_annotated  #86 (line in Coconut source)
def test_aead(mode, key, iv, header, message, encrypted, size, tag) -> None:  #86 (line in Coconut source)
    modes: dict[str, AEADMode] = {  #87 (line in Coconut source)
        "gcm": AEAD_GCM(),  #88 (line in Coconut source)
        "ocb": AEAD_OCB_TAG(size),  #89 (line in Coconut source)
        "ccm": AEAD_CCM(len(message) // 2, ccm_modes[size], CCM_L2())}  #90 (line in Coconut source)
    aead = throwCryptoError(aeadInit(modes[mode], aes(key), hexed(iv)))  #92 (line in Coconut source)
    expected = AuthTag(hexed(tag))  #93 (line in Coconut source)
    data, secret, aad = hexed(message), hexed(encrypted), hexed(header)  #94 (line in Coconut source)
    assert aeadSimpleEncrypt(aead, aad, data, size) == (expected, secret)  #95 (line in Coconut source)
    assert aeadSimpleDecrypt(aead, aad, secret, expected) == Just(data)  #96 (line in Coconut source)
    # Anything that's been changed isn't decrypted.
    wrong = AuthTag(bytes([expected.unAuthTag[0] ^ 1,]) + expected.unAuthTag[1:])  #98 (line in Coconut source)
    assert aeadSimpleDecrypt(aead, aad, secret, wrong) == Nothing()  #99 (line in Coconut source)
    assert aeadSimpleDecrypt(aead, aad + b"x", secret, expected) == Nothing()  #100 (line in Coconut source)
    # In pieces.
    headed = aeadAppendHeader(aeadAppendHeader(aead, aad[:5]), aad[5:])  #102 (line in Coconut source)
    first, middle = aeadEncrypt(headed, data[:16])  #103 (line in Coconut source)
    second, end = aeadEncrypt(middle, data[16:])  #104 (line in Coconut source)
    assert (first + second, aeadFinalize(end, size)) == (secret, expected)  #105 (line in Coconut source)



def test_modes() -> None:  #108 (line in Coconut source)
    cipher = aes("00" * 16)  #109 (line in Coconut source)
    message = bytes(range(100))  #110 (line in Coconut source)
    start = iv_of(cipher, "ff" * 15 + "fe")  #111 (line in Coconut source)
    assert cfbDecrypt(cipher, start, cfbEncrypt(cipher, start, message)) == message  #112 (line in Coconut source)
    # The counter starts over at 0.
    assert ivAdd(start, 3) == iv_of(cipher, "00" * 15 + "01")  #114 (line in Coconut source)
    stream = ctrCombine(cipher, start, bytes(48))  #115 (line in Coconut source)
    assert stream[32:] == ecbEncrypt(cipher, bytes(16))  #116 (line in Coconut source)
    assert isNothing(makeIV(cipher, b"short"))  #117 (line in Coconut source)
    assert "multiple of block size" in str(raised(lambda: ecbEncrypt(cipher, b"1")))  #118 (line in Coconut source)
    assert "multiple of block size" in str(raised(lambda: cbcDecrypt(cipher, start, b"1")))  #119 (line in Coconut source)
    assert cipherName(AES192) == "AES192"  #120 (line in Coconut source)
    assert cipherKeySize(AES256) == KeySizeFixed(32)  #121 (line in Coconut source)
    assert blockSize(AES128) == 16  #122 (line in Coconut source)
    assert "00" not in repr(cipher)  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_modes)  #108 (line in Coconut source)


def test_what_does_not_fit() -> None:  #126 (line in Coconut source)
    cipher = aes("00" * 16)  #127 (line in Coconut source)
    failures = [  #128 (line in Coconut source)
        cipherInit(AES128, bytes(15)),  #129 (line in Coconut source)
        aeadInit(AEAD_GCM(), cipher, b""),  #130 (line in Coconut source)
        aeadInit(AEAD_OCB(), cipher, bytes(16)),  #131 (line in Coconut source)
        aeadInit(AEAD_OCB_TAG(17), cipher, bytes(12)),  #132 (line in Coconut source)
        aeadInit(AEAD_CCM(3, CCM_M8(), CCM_L2()), cipher, bytes(12)),  #133 (line in Coconut source)
        aeadInit(AEAD_CCM(2**16, CCM_M8(), CCM_L2()), cipher, bytes(13)),  #134 (line in Coconut source)
        ChaChaPoly.key(bytes(31)),  #135 (line in Coconut source)
        ChaChaPoly.nonce12(bytes(8)),  #136 (line in Coconut source)
        ChaChaPoly.nonce24(bytes(12)),  #137 (line in Coconut source)
        ChaChaPoly.nonce8(bytes(3), bytes(8)),  #138 (line in Coconut source)
        Poly1305.key(bytes(16)),  #139 (line in Coconut source)
        Poly1305.authTag(bytes(15))]  #140 (line in Coconut source)
    assert list(map(T.cast(T.Any, eitherCryptoError), failures)) == [  #142 (line in Coconut source)
        Left(CryptoError_KeySizeInvalid()),  #143 (line in Coconut source)
        Left(CryptoError_IvSizeInvalid()),  #144 (line in Coconut source)
        Left(CryptoError_IvSizeInvalid()),  #145 (line in Coconut source)
        Left(CryptoError_AuthenticationTagSizeInvalid()),  #146 (line in Coconut source)
        Left(CryptoError_IvSizeInvalid()),  #147 (line in Coconut source)
        Left(CryptoError_ParameterInvalid()),  #148 (line in Coconut source)
        Left(CryptoError_KeySizeInvalid()),  #149 (line in Coconut source)
        Left(CryptoError_IvSizeInvalid()),  #150 (line in Coconut source)
        Left(CryptoError_IvSizeInvalid()),  #151 (line in Coconut source)
        Left(CryptoError_IvSizeInvalid()),  #152 (line in Coconut source)
        Left(CryptoError_MacKeyInvalid()),  #153 (line in Coconut source)
        Left(CryptoError_AuthenticationTagSizeInvalid())]  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_what_does_not_fit)  #126 (line in Coconut source)


@pytest.mark.parametrize("rounds, size, stream", vectors.CHACHA)  #158 (line in Coconut source)
@_coconut_lazy_annotated  #159 (line in Coconut source)
def test_chacha(rounds, size, stream) -> None:  #159 (line in Coconut source)
    state = ChaCha.initialize(rounds, bytes(size), bytes(8))  #160 (line in Coconut source)
    assert ChaCha.generate(state, 128)[0].hex() == stream  #161 (line in Coconut source)
    first, second = ChaCha.generate(state, 5)  #162 (line in Coconut source)
    assert ChaCha.getCounter64(second) == 1  #163 (line in Coconut source)
    rest = ChaCha.generate(second, 123)[0]  #164 (line in Coconut source)
    assert (first + rest).hex() == stream  #165 (line in Coconut source)
    later = ChaCha.setCounter32(1, state)  #166 (line in Coconut source)
    assert ChaCha.combine(later, bytes(64))[0].hex() == stream[128:]  #167 (line in Coconut source)



def test_chacha_counters() -> None:  #170 (line in Coconut source)
    state = ChaCha.initialize(20, bytes(32), bytes(8))  #171 (line in Coconut source)
    last = ChaCha.setCounter64(2**32 - 1, state)  #172 (line in Coconut source)
    assert ChaCha.getCounter32(last) == 2**32 - 1  #173 (line in Coconut source)
    both, after = ChaCha.generate(last, 128)  #174 (line in Coconut source)
    assert ChaCha.getCounter64(after) == 2**32 + 1  #175 (line in Coconut source)
    assert ChaCha.generate(ChaCha.setCounter64(2**32, state), 64)[0] == both[64:]  #176 (line in Coconut source)
    message, encrypted = vectors.XCHACHA  #177 (line in Coconut source)
    extended = ChaCha.initializeX(  #178 (line in Coconut source)
        20, bytes(range(0x80, 0xA0)), bytes(range(0x40, 0x57)) + b"\x58")  #179 (line in Coconut source)
    assert ChaCha.combine(extended, message)[0].hex() == encrypted  #181 (line in Coconut source)
    wrong = [  #182 (line in Coconut source)
        lambda: ChaCha.initialize(20, bytes(20), bytes(8)),  #183 (line in Coconut source)
        lambda: ChaCha.initialize(20, bytes(32), bytes(24)),  #184 (line in Coconut source)
        lambda: ChaCha.initialize(10, bytes(32), bytes(8)),  #185 (line in Coconut source)
        lambda: ChaCha.initializeX(20, bytes(16), bytes(24))]  #186 (line in Coconut source)
    assert [type(raised(thunk)) for thunk in wrong] == [ErrorCall,] * 4  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_chacha_counters)  #170 (line in Coconut source)


def test_chacha_poly() -> None:  #191 (line in Coconut source)
    v = {name: hexed(x) for name, x in vectors.CHACHA_POLY.items()}  #192 (line in Coconut source)
    aead = throwCryptoError(  #193 (line in Coconut source)
        ChaChaPoly.aeadChacha20poly1305Init(v["a5key"], v["a5nonce"]))  #194 (line in Coconut source)
    tag = AuthTag(v["a5tag"])  #196 (line in Coconut source)
    assert aeadSimpleEncrypt(aead, v["a5aad"], v["a5plain"], 16) == (  #197 (line in Coconut source)
        tag, v["a5cipher"])  #198 (line in Coconut source)
    pieces = [v["a5aad"][:5], b"", v["a5aad"][5:]]  #200 (line in Coconut source)
    headed = reduce(aeadAppendHeader, pieces, aead)  #201 (line in Coconut source)
    plain, end = aeadDecrypt(headed, v["a5cipher"])  #202 (line in Coconut source)
    assert (plain, aeadFinalize(end, 16)) == (v["a5plain"], tag)  #203 (line in Coconut source)
    k = throwCryptoError(ChaChaPoly.key(v["key"]))  #204 (line in Coconut source)
    nonce = throwCryptoError(ChaChaPoly.nonce8(b"\x07\0\0\0", v["iv"]))  #205 (line in Coconut source)
    extended = throwCryptoError(ChaChaPoly.nonce24(bytes(range(0x40, 0x58))))  #206 (line in Coconut source)

    def both(start: ChaChaPoly.State) -> T.Any:  #208 (line in Coconut source)
        headed = ChaChaPoly.finalizeAAD(ChaChaPoly.appendAAD(v["aad"], start))  #209 (line in Coconut source)
        encrypted, after = ChaChaPoly.encrypt(v["plaintext"], headed)  #210 (line in Coconut source)
        assert ChaChaPoly.decrypt(encrypted, headed) == (v["plaintext"], after)  #211 (line in Coconut source)
        return encrypted, bytes(ChaChaPoly.finalize(after))  #212 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(both, None, lambda: {"ChaChaPoly": lambda: ChaChaPoly, "T": lambda: T})  #208 (line in Coconut source)


    assert both(ChaChaPoly.initialize(k, nonce)) == (v["ciphertext"], v["tag"])  #214 (line in Coconut source)
    assert both(ChaChaPoly.initializeX(k, extended)) == (v["ciphertextX"], v["tagX"])  #215 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_chacha_poly)  #191 (line in Coconut source)


def test_nonces() -> None:  #218 (line in Coconut source)
    @_coconut_tco  #219 (line in Coconut source)
    def after(nonce: CryptoFailable[ChaChaPoly.Nonce]) -> bytes:  #219 (line in Coconut source)
        return _coconut_tail_call_of(bytes)(  #219 (line in Coconut source)
            ChaChaPoly.incrementNonce(throwCryptoError(nonce)))  #220 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(after, None, lambda: {"CryptoFailable": lambda: CryptoFailable, "ChaChaPoly": lambda: ChaChaPoly, "bytes": lambda: bytes})  #219 (line in Coconut source)


    assert after(ChaChaPoly.nonce12(b"\xff\x01" + bytes(10))) == b"\0\x02" + bytes(10)  #223 (line in Coconut source)
    assert after(ChaChaPoly.nonce12(b"\xff" * 12)) == bytes(12)  #224 (line in Coconut source)
    assert after(ChaChaPoly.nonce8(b"\xff" * 4, b"\xff" * 8)) == b"\xff" * 4 + bytes(8)  #225 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_nonces)  #218 (line in Coconut source)


@pytest.mark.parametrize("which, pattern, size, tag", vectors.POLY1305)  #228 (line in Coconut source)
@_coconut_lazy_annotated  #229 (line in Coconut source)
def test_poly1305(which, pattern, size, tag) -> None:  #229 (line in Coconut source)
    @_coconut_tco  #230 (line in Coconut source)
    def some(n: int) -> bytes:  #230 (line in Coconut source)
        return _coconut_tail_call_of(bytes)(((i * 7 + 3) % 256 for i in range(n)))  #230 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(some, None, lambda: {"int": lambda: int, "bytes": lambda: bytes})  #230 (line in Coconut source)


    keys = [bytes(range(64, 96)), b"\xff" * 32, b"\1" + bytes(31), some(32)]  #232 (line in Coconut source)
    messages = [bytes(size), b"\xff" * size, some(size)]  #233 (line in Coconut source)
    k = throwCryptoError(Poly1305.key(keys[which]))  #234 (line in Coconut source)
    message = messages[pattern]  #235 (line in Coconut source)
    assert bytes(Poly1305.auth(k, message)).hex() == tag  #236 (line in Coconut source)
    pieces = [message[:3], message[3:30], message[30:]]  #237 (line in Coconut source)
    in_pieces = Poly1305.finalize(Poly1305.updates(Poly1305.initialize(k), pieces))  #238 (line in Coconut source)
    assert Poly1305.authTag(hexed(tag)) == CryptoPassed(in_pieces)  #239 (line in Coconut source)



def test_cmac() -> None:  #242 (line in Coconut source)
    # NIST's examples for AES-128 (and RFC 4493's).
    cipher = aes("2b7e151628aed2a6abf7158809cf4f3c")  #244 (line in Coconut source)
    message = hexed(  #245 (line in Coconut source)
        "6bc1bee22e409f96e93d7e117393172aae2d8a571e03ac9c9eb76fac45af8e51"  #246 (line in Coconut source)
        + "30c81c46a35ce411e5fbc1191a0a52eff69f2445df4f9b17ad2b417be66c3710")  #247 (line in Coconut source)
    assert [bytes(cmac(cipher, message[:n])).hex() for n in (0, 16, 40, 64)] == [  #249 (line in Coconut source)
        "bb1d6929e95937287fa37d129b756746",  #250 (line in Coconut source)
        "070a16b46b4d4144f79bdd9dd04a287c",  #251 (line in Coconut source)
        "dfa66747de9ae63030ca32611497c827",  #252 (line in Coconut source)
        "51f0bebf7e3b9d92fc49741779363cfe"]  #253 (line in Coconut source)
    assert [k.hex() for k in subKeys(cipher)] == [  #255 (line in Coconut source)
        "fbeed618357133667c85e08f7236a8de",  #256 (line in Coconut source)
        "f7ddac306ae266ccf90bc11ee46d513b"]  #257 (line in Coconut source)
    assert cmac(cipher, b"a") != cmac(cipher, b"b")  #259 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_cmac)  #242 (line in Coconut source)


def test_padding() -> None:  #262 (line in Coconut source)
    assert pad(PKCS7(4), b"abc") == b"abc\1"  #263 (line in Coconut source)
    assert pad(PKCS7(4), b"abcd") == b"abcd" + b"\4" * 4  #264 (line in Coconut source)
    assert pad(PKCS5(), b"") == b"\x08" * 8  #265 (line in Coconut source)
    assert pad(ZERO(4), b"abcde") == b"abcde\0\0\0"  #266 (line in Coconut source)
    assert pad(ZERO(4), b"abcd") == b"abcd"  #267 (line in Coconut source)
    assert [unpad(PKCS7(4), b) for b in (b"abc\1", b"ab\2\2", b"ab\1\2", b"abc\0", b"a")] == [  #268 (line in Coconut source)
        Just(b"abc"), Just(b"ab"), Nothing(), Nothing(), Nothing()]  #269 (line in Coconut source)
    assert [unpad(ZERO(4), b) for b in (b"abcd", b"ab\0\0")] == [  #271 (line in Coconut source)
        Just(b"abcd"),  #272 (line in Coconut source)
        Nothing()]  #273 (line in Coconut source)
    assert type(raised(lambda: pad(PKCS7(256), b""))) is ErrorCall  #275 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_padding)  #262 (line in Coconut source)


@pytest.mark.parametrize("state, output, key, message, digest", vectors.SKEIN)  #278 (line in Coconut source)
@_coconut_lazy_annotated  #279 (line in Coconut source)
def test_skein(state, output, key, message, digest) -> None:  #279 (line in Coconut source)
    alg = Skein(state, output)  #280 (line in Coconut source)
    assert skeinMAC(alg, hexed(key), hexed(message)).hex() == digest  #281 (line in Coconut source)
    data = hexed(message)  #282 (line in Coconut source)
    ctx = reduce(  #283 (line in Coconut source)
        skeinUpdate, [data[:31], data[31:96], b"", data[96:]], skeinInit(alg, hexed(key)))  #284 (line in Coconut source)
    assert skeinFinalize(ctx).hex() == digest  #286 (line in Coconut source)



def test_skein_names() -> None:  #289 (line in Coconut source)
    assert skeinHash(Skein_512_256(), b"abc") == skeinHash(Skein(512, 256), b"abc")  #290 (line in Coconut source)
    assert len(skeinHash(Skein_1024_384(), b"")) == 48  #291 (line in Coconut source)
    # A result that takes more than one block.
    assert (  #293 (line in Coconut source)
        len(set((skeinHash(Skein(256, 1024), b"")[i:i + 32] for i in range(0, 128, 32))))  #294 (line in Coconut source)
        == 4)  #295 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_skein_names)  #289 (line in Coconut source)


def test_long_messages() -> None:  #299 (line in Coconut source)
    # From OpenSSL, by way of crypton's tests.
    @_coconut_tco  #301 (line in Coconut source)
    def pattern(a: int, b: int, n: int) -> bytes:  #301 (line in Coconut source)
        return _coconut_tail_call_of(bytes)(  #301 (line in Coconut source)
            ((i * a + b) % 256 for i in range(n)))  #302 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(pattern, None, lambda: {"int": lambda: int, "bytes": lambda: bytes})  #301 (line in Coconut source)


    cipher = aes(bytes(range(0x40, 0x50)).hex())  #305 (line in Coconut source)
    aead = throwCryptoError(  #306 (line in Coconut source)
        aeadInit(AEAD_GCM(), cipher, bytes((0xF0 - i for i in range(12)))))  #307 (line in Coconut source)
    assert LONG_GCM == [(  #309 (line in Coconut source)
            aad, size, tag.unAuthTag.hex(), hashlib.sha256(encrypted).hexdigest())  #311 (line in Coconut source)
        for aad, size, _, _ in LONG_GCM  #313 (line in Coconut source)
        for tag, encrypted in [aeadSimpleEncrypt(  #314 (line in Coconut source)
            aead, pattern(3, 1, aad), pattern(7, 3, size), 16),]]  #315 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_long_messages)  #299 (line in Coconut source)


LONG_GCM = [(  #320 (line in Coconut source)
        0,  #322 (line in Coconut source)
        0,  #323 (line in Coconut source)
        "b74b23403614ec896e0cbe06b8727980",  #324 (line in Coconut source)
        "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"), (  #325 (line in Coconut source)
        0,  #328 (line in Coconut source)
        97,  #329 (line in Coconut source)
        "da50ecfaede5e4ca519d42e30bf76b96",  #330 (line in Coconut source)
        "5491f4cc3036a17ebeeb16a35974e0aca75153091b12ccd201709fc1a13b0331"), (  #331 (line in Coconut source)
        0,  #334 (line in Coconut source)
        289,  #335 (line in Coconut source)
        "3545d640af6c5d5ac273938e4f9e6f08",  #336 (line in Coconut source)
        "ce08826c1030d8daf801d74785d34bbe25b543525090a9298f48c41c16900cee"), (  #337 (line in Coconut source)
        0,  #340 (line in Coconut source)
        1024,  #341 (line in Coconut source)
        "835edf28202e9f21eed1dc5c993d51a5",  #342 (line in Coconut source)
        "472952faa4e7ebea8c5795a68b1bf0df048ea6d7120cb17d259f00feab674f22"), (  #343 (line in Coconut source)
        20,  #346 (line in Coconut source)
        0,  #347 (line in Coconut source)
        "28f8faef7cf967847b7d04a63b20605c",  #348 (line in Coconut source)
        "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"), (  #349 (line in Coconut source)
        20,  #352 (line in Coconut source)
        97,  #353 (line in Coconut source)
        "24285123bc1e28ec9d4f989785b48c33",  #354 (line in Coconut source)
        "5491f4cc3036a17ebeeb16a35974e0aca75153091b12ccd201709fc1a13b0331"), (  #355 (line in Coconut source)
        20,  #358 (line in Coconut source)
        289,  #359 (line in Coconut source)
        "4e477c8c3c62d6bae0b7621761853a78",  #360 (line in Coconut source)
        "ce08826c1030d8daf801d74785d34bbe25b543525090a9298f48c41c16900cee"), (  #361 (line in Coconut source)
        20,  #364 (line in Coconut source)
        1024,  #365 (line in Coconut source)
        "6ebb6d024fd1f02a86eef6bdf4e79d21",  #366 (line in Coconut source)
        "472952faa4e7ebea8c5795a68b1bf0df048ea6d7120cb17d259f00feab674f22")]  #367 (line in Coconut source)


# Web.ClientSession:

key = either(error, ident, Session.initKey(bytes(range(96))))  #374 (line in Coconut source)


def test_sessions() -> None:  #377 (line in Coconut source)
    iv: T.Any = Session.mkIV(bytes(range(16)))  #378 (line in Coconut source)
    cookie = Session.encrypt(key, iv.x, b"user=7")  #379 (line in Coconut source)
    assert cookie == b"bE03S3x7CHu67AzwWDldjidzypcLYhRsFVuROa4nb+AAAQIDBAUGBwgJCgsMDQ4PpS4Ckj7/", TYPE_CHECKING or _coconut_assert_msg('cookie == b"bE03S3x7CHu67AzwWDldjidzypcLYhRsFVuROa4nb+AAAQIDBAUGBwgJCgsMDQ4PpS4Ckj7/"', 'cookie', cookie)  #380 (line in Coconut source)
    assert Session.decrypt(key, cookie) == Just(b"user=7")  #384 (line in Coconut source)
    fresh = unIO(Session.encryptIO(key, b""))  #385 (line in Coconut source)
    assert fresh != unIO(Session.encryptIO(key, b""))  #386 (line in Coconut source)
    assert Session.decrypt(key, fresh) == Just(b"")  #387 (line in Coconut source)
    other: T.Any = unIO(Session.randomKey)  #388 (line in Coconut source)
    assert [  #389 (line in Coconut source)
        Session.decrypt(k, c) for k, c in [  #390 (line in Coconut source)
            (other[1], cookie),  #391 (line in Coconut source)
            (key, b"A" + cookie[1:]),  #392 (line in Coconut source)
            (key, b"!"),  #393 (line in Coconut source)
            (key, b""),  #394 (line in Coconut source)
            (key, cookie[:40])]  #395 (line in Coconut source)
        ] == [Nothing(),] * 5  #397 (line in Coconut source)
    assert isNothing(Session.mkIV(b"short"))  #398 (line in Coconut source)
    assert Session.initKey(b"") == Left("Web.ClientSession.initKey: length of 0 /= 96.")  #399 (line in Coconut source)
    assert repr(key) == "<Web.ClientSession.Key>"  #400 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_sessions)  #377 (line in Coconut source)


def test_keys_that_are_kept(tmp_path, monkeypatch, capsys) -> None:  #403 (line in Coconut source)
    path = str(tmp_path / "key.aes")  #404 (line in Coconut source)
    first = unIO(Session.getKey(path))  #405 (line in Coconut source)
    assert unIO(Session.getKey(path)) == first != key  #406 (line in Coconut source)
    (tmp_path / "key.aes").write_bytes(b"broken")  #407 (line in Coconut source)
    assert unIO(Session.getKey(path)) != first  #408 (line in Coconut source)
    assert len((tmp_path / "key.aes").read_bytes()) == 96  #409 (line in Coconut source)
    monkeypatch.setenv("SESSION_KEY", "not a key")  #410 (line in Coconut source)
    made = unIO(Session.getKeyEnv("SESSION_KEY"))  #411 (line in Coconut source)
    assert unIO(Session.getKeyEnv("SESSION_KEY")) == made  #412 (line in Coconut source)
    value: T.Any = unIO(lookupEnv("SESSION_KEY"))  #413 (line in Coconut source)
    assert capsys.readouterr().out == f"SESSION_KEY={value.x}\n"  #414 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_keys_that_are_kept)  #403 (line in Coconut source)
