#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x604d99fc

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_crypto.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Crypto.* and Data.ByteArray."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



if TYPE_CHECKING:  #3 (line in Coconut source)
    import typing as T  #3 (line in Coconut source)
else:  #3 (line in Coconut source)
    try:  #3 (line in Coconut source)
        T = _coconut.typing  #3 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #3 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #3 (line in Coconut source)
import random  #4 (line in Coconut source)

import pytest  #6 (line in Coconut source)

import prelude.Crypto.KDF.HKDF as HKDF  #8 (line in Coconut source)
import prelude.Crypto.KDF.PBKDF2 as PBKDF2  #9 (line in Coconut source)
import prelude.Crypto.KDF.Scrypt as Scrypt  #10 (line in Coconut source)
import prelude.Crypto.MAC.HMAC as HMAC  #11 (line in Coconut source)
import prelude.Data.ByteArray as BA  #12 (line in Coconut source)
from prelude import Just  #13 (line in Coconut source)
from prelude import Left  #13 (line in Coconut source)
from prelude import Right  #13 (line in Coconut source)
from prelude import nothing  #13 (line in Coconut source)
from prelude import show  #13 (line in Coconut source)
from prelude import unIO  #13 (line in Coconut source)
from prelude.Crypto.Hash import Blake2b  #14 (line in Coconut source)
from prelude.Crypto.Hash import Blake2b_160  #14 (line in Coconut source)
from prelude.Crypto.Hash import Blake2b_224  #14 (line in Coconut source)
from prelude.Crypto.Hash import Blake2b_256  #14 (line in Coconut source)
from prelude.Crypto.Hash import Blake2b_384  #14 (line in Coconut source)
from prelude.Crypto.Hash import Blake2b_512  #14 (line in Coconut source)
from prelude.Crypto.Hash import Blake2s  #14 (line in Coconut source)
from prelude.Crypto.Hash import Blake2s_160  #14 (line in Coconut source)
from prelude.Crypto.Hash import Blake2s_224  #14 (line in Coconut source)
from prelude.Crypto.Hash import Blake2s_256  #14 (line in Coconut source)
from prelude.Crypto.Hash import MD5  #14 (line in Coconut source)
from prelude.Crypto.Hash import RIPEMD160  #14 (line in Coconut source)
from prelude.Crypto.Hash import SHA1  #14 (line in Coconut source)
from prelude.Crypto.Hash import SHA224  #14 (line in Coconut source)
from prelude.Crypto.Hash import SHA256  #14 (line in Coconut source)
from prelude.Crypto.Hash import SHA384  #14 (line in Coconut source)
from prelude.Crypto.Hash import SHA3_224  #14 (line in Coconut source)
from prelude.Crypto.Hash import SHA3_256  #14 (line in Coconut source)
from prelude.Crypto.Hash import SHA3_384  #14 (line in Coconut source)
from prelude.Crypto.Hash import SHA3_512  #14 (line in Coconut source)
from prelude.Crypto.Hash import SHA512  #14 (line in Coconut source)
from prelude.Crypto.Hash import SHA512t_224  #14 (line in Coconut source)
from prelude.Crypto.Hash import SHA512t_256  #14 (line in Coconut source)
from prelude.Crypto.Hash import SHAKE128  #14 (line in Coconut source)
from prelude.Crypto.Hash import SHAKE256  #14 (line in Coconut source)
from prelude.Crypto.Hash import digestFromByteString  #14 (line in Coconut source)
from prelude.Crypto.Hash import hashBlockSize  #14 (line in Coconut source)
from prelude.Crypto.Hash import hashDigestSize  #14 (line in Coconut source)
from prelude.Crypto.Hash import hashFinalize  #14 (line in Coconut source)
from prelude.Crypto.Hash import hashInitWith  #14 (line in Coconut source)
from prelude.Crypto.Hash import hashUpdate  #14 (line in Coconut source)
from prelude.Crypto.Hash import hashUpdates  #14 (line in Coconut source)
from prelude.Crypto.Hash import hashWith  #14 (line in Coconut source)
from prelude.Crypto.Hash import hashlazy  #14 (line in Coconut source)
from prelude.Crypto.MAC.HMAC import hmac  #50 (line in Coconut source)
from prelude.Crypto.OTP import OTP6  #51 (line in Coconut source)
from prelude.Crypto.OTP import OTP8  #51 (line in Coconut source)
from prelude.Crypto.OTP import TOTPParams  #51 (line in Coconut source)
from prelude.Crypto.OTP import TwoSteps  #51 (line in Coconut source)
from prelude.Crypto.OTP import defaultTOTPParams  #51 (line in Coconut source)
from prelude.Crypto.OTP import hotp  #51 (line in Coconut source)
from prelude.Crypto.OTP import mkTOTPParams  #51 (line in Coconut source)
from prelude.Crypto.OTP import resynchronize  #51 (line in Coconut source)
from prelude.Crypto.OTP import totp  #51 (line in Coconut source)
from prelude.Crypto.OTP import totpVerify  #51 (line in Coconut source)
from prelude.Crypto.Random import getRandomBytes  #63 (line in Coconut source)
from prelude.Data.Either import fromRight  #64 (line in Coconut source)
from prelude.Data.ByteArray import ScrubbedBytes  #65 (line in Coconut source)
from prelude.Data.ByteArray import constEq  #65 (line in Coconut source)
from prelude.Data.ByteArray import convert  #65 (line in Coconut source)
from prelude.Data.ByteArray.Encoding import Base16  #66 (line in Coconut source)
from prelude.Data.ByteArray.Encoding import Base32  #66 (line in Coconut source)
from prelude.Data.ByteArray.Encoding import Base64  #66 (line in Coconut source)
from prelude.Data.ByteArray.Encoding import Base64OpenBSD  #66 (line in Coconut source)
from prelude.Data.ByteArray.Encoding import Base64URLUnpadded  #66 (line in Coconut source)
from prelude.Data.ByteArray.Encoding import convertFromBase  #66 (line in Coconut source)
from prelude.Data.ByteArray.Encoding import convertToBase  #66 (line in Coconut source)
from prelude import _coconut_op_U3c_U3e  #75 (line in Coconut source)
from prelude.tests.helpers import raised  #76 (line in Coconut source)


dog = b"The quick brown fox jumps over the lazy dog"  #79 (line in Coconut source)
cog = b"The quick brown fox jumps over the lazy cog"  #80 (line in Coconut source)

# (from crypton's own tests, as are the vectors below)
hashes: T.List[T.Any] = [  #83 (line in Coconut source)
    (MD5(), "9e107d9d372bb6826bd81d3542a419d6", "1055d3e698d289f2af8663725127bd4b"), (  #84 (line in Coconut source)
        SHA1(),  #86 (line in Coconut source)
        "2fd4e1c67a2d28fced849ee1bb76e7391b93eb12",  #87 (line in Coconut source)
        "de9f2c7fd25e1b3afad3e85a0bd17d9b100db4b3"), (  #88 (line in Coconut source)
        SHA224(),  #91 (line in Coconut source)
        "730e109bd7a8a32b1cb9d9a09aa2325d2430587ddbc0c38bad911525",  #92 (line in Coconut source)
        "fee755f44a55f20fb3362cdc3c493615b3cb574ed95ce610ee5b1e9b"), (  #93 (line in Coconut source)
        SHA256(),  #96 (line in Coconut source)
        "d7a8fbb307d7809469ca9abcb0082e4f8d5651e46d3cdb762d02d0bf37c9e592",  #97 (line in Coconut source)
        "e4c4d8f3bf76b692de791a173e05321150f7a345b46484fe427f6acc7ecc81be"), (  #98 (line in Coconut source)
        SHA384(),  #101 (line in Coconut source)
        "ca737f1014a48f4c0b6dd43cb177b0afd9e5169367544c494011e3317dbf9a509cb1e5dc1e85a941bbee3d7f2afbc9b1",  #102 (line in Coconut source)
        "098cea620b0978caa5f0befba6ddcf22764bea977e1c70b3483edfdf1de25f4b40d6cea3cadf00f809d422feb1f0161b"), (  #103 (line in Coconut source)
        SHA512(),  #106 (line in Coconut source)
        "07e547d9586f6a73f73fbac0435ed76951218fb7d0c8d788a309d785436bbb642e93a252a954f23912547d1e8a3b5ed6e1bfd7097821233fa0538f3db854fee6",  #107 (line in Coconut source)
        "3eeee1d0e11733ef152a6c29503b3ae20c4f1f3cda4cb26f1bc1a41f91c7fe4ab3bd86494049e201c4bd5155f31ecb7a3c8606843c4cc8dfcab7da11c8ae5045"), (  #108 (line in Coconut source)
        SHA512t_224(),  #111 (line in Coconut source)
        "944cd2847fb54558d4775db0485a50003111c8e5daa63fe722c6aa37",  #112 (line in Coconut source)
        "2b9d6565a7e40f780ba8ab7c8dcf41e3ed3b77997f4c55aa987eede5"), (  #113 (line in Coconut source)
        SHA512t_256(),  #116 (line in Coconut source)
        "dd9d67b371519c339ed8dbd25af90e976a1eeefd4ad3d889005e532fc5bef04d",  #117 (line in Coconut source)
        "cc8d255a7f2f38fd50388fd1f65ea7910835c5c1e73da46fba01ea50d5dd76fb"), (  #118 (line in Coconut source)
        RIPEMD160(),  #121 (line in Coconut source)
        "37f332f68db77bd9d7edd4969571ad671cf9dd3b",  #122 (line in Coconut source)
        "132072df690933835eb8b6ad0b77e7b6f14acad7"), (  #123 (line in Coconut source)
        SHA3_224(),  #126 (line in Coconut source)
        "d15dadceaa4d5d7bb3b48f446421d542e08ad8887305e28d58335795",  #127 (line in Coconut source)
        "b770eb6ac3ac52bd2f9e8dc186d6b604e7c3b7ffc8bd9220b0078ced"), (  #128 (line in Coconut source)
        SHA3_256(),  #131 (line in Coconut source)
        "69070dda01975c8c120c3aada1b282394e7f032fa9cf32f4cb2259a0897dfc04",  #132 (line in Coconut source)
        "cc80b0b13ba89613d93f02ee7ccbe72ee26c6edfe577f22e63a1380221caedbc"), (  #133 (line in Coconut source)
        SHA3_384(),  #136 (line in Coconut source)
        "7063465e08a93bce31cd89d2e3ca8f602498696e253592ed26f07bf7e703cf328581e1471a7ba7ab119b1a9ebdf8be41",  #137 (line in Coconut source)
        "e414797403c7d01ab64b41e90df4165d59b7f147e4292ba2da336acba242fd651949eb1cfff7e9012e134b40981842e1"), (  #138 (line in Coconut source)
        SHA3_512(),  #141 (line in Coconut source)
        "01dedd5de4ef14642445ba5f5b97c15e47b9ad931326e4b0727cd94cefc44fff23f07bf543139939b49128caf436dc1bdee54fcb24023a08d9403f9b4bf0d450",  #142 (line in Coconut source)
        "28e361fe8c56e617caa56c28c7c36e5c13be552b77081be82b642f08bb7ef085b9a81910fe98269386b9aacfd2349076c9506126e198f6f6ad44c12017ca77b1"), (  #143 (line in Coconut source)
        Blake2b_160(),  #146 (line in Coconut source)
        "3c523ed102ab45a37d54f5610d5a983162fde84f",  #147 (line in Coconut source)
        "a3d365b5fba5d36fbb19c03b7fde496058969c5a"), (  #148 (line in Coconut source)
        Blake2b_224(),  #151 (line in Coconut source)
        "477c3985751dd4d1b8c93827ea5310b33bb02a26463a050dffd3e857",  #152 (line in Coconut source)
        "a4a1b6851be66891a3deff406c4d7556879ebf952407450755f90eb6"), (  #153 (line in Coconut source)
        Blake2b_256(),  #156 (line in Coconut source)
        "01718cec35cd3d796dd00020e0bfecb473ad23457d063b75eff29c0ffa2e58a9",  #157 (line in Coconut source)
        "036c13096926b3dfccfe3f233bd1b2f583b818b8b15c01be65af69238e900b2c"), (  #158 (line in Coconut source)
        Blake2b_384(),  #161 (line in Coconut source)
        "b7c81b228b6bd912930e8f0b5387989691c1cee1e65aade4da3b86a3c9f678fc8018f6ed9e2906720c8d2a3aeda9c03d",  #162 (line in Coconut source)
        "927a1f297873cbe887a93b2183c4e2eba53966ba92c6db8b87029a1d8c673471d09740676cced79c5016838973f630c3"), (  #163 (line in Coconut source)
        Blake2b_512(),  #166 (line in Coconut source)
        "a8add4bdddfd93e4877d2746e62817b116364a1fa7bc148d95090bc7333b3673f82401cf7aa2e4cb1ecd90296e3f14cb5413f8ed77be73045b13914cdcd6a918",  #167 (line in Coconut source)
        "af438eea5d8cdb209336a7e85bf58090dc21b49d823f89a7d064c119f127bd361af9c7d109edda0f0e91bdce078d1d86b8e6f25727c98f6d3bb6f50acb2dd376"), (  #168 (line in Coconut source)
        Blake2s_160(),  #171 (line in Coconut source)
        "5a604fec9713c369e84b0ed68daed7d7504ef240",  #172 (line in Coconut source)
        "759bef6d041bcbd861b8b51baaece6c8fffd0acf"), (  #173 (line in Coconut source)
        Blake2s_224(),  #176 (line in Coconut source)
        "e4e5cb6c7cae41982b397bf7b7d2d9d1949823ae78435326e8db4912",  #177 (line in Coconut source)
        "e220025fd46a9a635c3f7f60bb96a84c01019ac0817f5901e7eeaa2c"), (  #178 (line in Coconut source)
        Blake2s_256(),  #181 (line in Coconut source)
        "606beeec743ccbeff6cbcdf5d5302aa855c256c29b88c8ed331ea1a6bf3c8812",  #182 (line in Coconut source)
        "94662583a600a12dff357c0a6f1b514a710ef0f587a38e8d2e4d7f67e9c81667"), (  #183 (line in Coconut source)
        SHAKE128(256),  #186 (line in Coconut source)
        "f4202e3c5852f9182a0430fd8144f0a74b95e7417ecae17db0f8cfeed0e3e66e",  #187 (line in Coconut source)
        "22fd225fb8f2c8d0d2097e1f8d38b6a9e619d39664dad3795f0336fda544d305"), (  #188 (line in Coconut source)
        SHAKE256(256),  #191 (line in Coconut source)
        "2f671343d9b2e1604dc9dcf0753e5fe15c7c64a0d283cbbf722d411a0e36f6ca",  #192 (line in Coconut source)
        "fffcaac0606c0edb7bc0d15f033accb68538159016e5ae8470bf9ebea89fa6c9"), (  #193 (line in Coconut source)
        Blake2b(160),  #196 (line in Coconut source)
        "3c523ed102ab45a37d54f5610d5a983162fde84f",  #197 (line in Coconut source)
        "a3d365b5fba5d36fbb19c03b7fde496058969c5a"), (  #198 (line in Coconut source)
        Blake2b(224),  #201 (line in Coconut source)
        "477c3985751dd4d1b8c93827ea5310b33bb02a26463a050dffd3e857",  #202 (line in Coconut source)
        "a4a1b6851be66891a3deff406c4d7556879ebf952407450755f90eb6"), (  #203 (line in Coconut source)
        Blake2b(256),  #206 (line in Coconut source)
        "01718cec35cd3d796dd00020e0bfecb473ad23457d063b75eff29c0ffa2e58a9",  #207 (line in Coconut source)
        "036c13096926b3dfccfe3f233bd1b2f583b818b8b15c01be65af69238e900b2c"), (  #208 (line in Coconut source)
        Blake2b(384),  #211 (line in Coconut source)
        "b7c81b228b6bd912930e8f0b5387989691c1cee1e65aade4da3b86a3c9f678fc8018f6ed9e2906720c8d2a3aeda9c03d",  #212 (line in Coconut source)
        "927a1f297873cbe887a93b2183c4e2eba53966ba92c6db8b87029a1d8c673471d09740676cced79c5016838973f630c3"), (  #213 (line in Coconut source)
        Blake2b(512),  #216 (line in Coconut source)
        "a8add4bdddfd93e4877d2746e62817b116364a1fa7bc148d95090bc7333b3673f82401cf7aa2e4cb1ecd90296e3f14cb5413f8ed77be73045b13914cdcd6a918",  #217 (line in Coconut source)
        "af438eea5d8cdb209336a7e85bf58090dc21b49d823f89a7d064c119f127bd361af9c7d109edda0f0e91bdce078d1d86b8e6f25727c98f6d3bb6f50acb2dd376"), (  #218 (line in Coconut source)
        Blake2s(160),  #221 (line in Coconut source)
        "5a604fec9713c369e84b0ed68daed7d7504ef240",  #222 (line in Coconut source)
        "759bef6d041bcbd861b8b51baaece6c8fffd0acf"), (  #223 (line in Coconut source)
        Blake2s(224),  #226 (line in Coconut source)
        "e4e5cb6c7cae41982b397bf7b7d2d9d1949823ae78435326e8db4912",  #227 (line in Coconut source)
        "e220025fd46a9a635c3f7f60bb96a84c01019ac0817f5901e7eeaa2c"), (  #228 (line in Coconut source)
        Blake2s(256),  #231 (line in Coconut source)
        "606beeec743ccbeff6cbcdf5d5302aa855c256c29b88c8ed331ea1a6bf3c8812",  #232 (line in Coconut source)
        "94662583a600a12dff357c0a6f1b514a710ef0f587a38e8d2e4d7f67e9c81667")]  #233 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #83 (line in Coconut source)


@pytest.mark.parametrize("alg, of_dog, of_cog", hashes)  #238 (line in Coconut source)
def test_hashes(alg: T.Any, of_dog: str, of_cog: str) -> None:  #239 (line in Coconut source)
    assert show(hashWith(alg, dog)) == of_dog  #240 (line in Coconut source)
    assert str(hashlazy(alg, [cog[:7], cog[7:]])) == of_cog  #241 (line in Coconut source)
    assert hashDigestSize(alg) == len(of_dog) // 2  #242 (line in Coconut source)
    assert digestFromByteString(alg, bytes.fromhex(of_dog)) == Just(hashWith(alg, dog))  #243 (line in Coconut source)
    assert digestFromByteString(alg, b"") == nothing  #244 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_hashes)  #238 (line in Coconut source)


def test_contexts() -> None:  #247 (line in Coconut source)
    # (adding to a context leaves it as it was)
    the = hashUpdate(hashInitWith(SHA256()), b"The ")  #249 (line in Coconut source)
    one = hashFinalize(  #250 (line in Coconut source)
        hashUpdates(the, [b"quick brown fox ", b"jumps over the lazy dog"]))  #251 (line in Coconut source)
    two = hashFinalize(hashUpdate(the, cog[4:]))  #253 (line in Coconut source)
    assert (one, two) == (hashWith(SHA256(), dog), hashWith(SHA256(), cog))  #254 (line in Coconut source)
    assert hashFinalize(the) == hashWith(SHA256(), b"The ")  #255 (line in Coconut source)
    assert hashWith(SHA256(), one) == hashWith(SHA256(), convert(one))  #256 (line in Coconut source)
    assert hashWith(Blake2b(256), dog) != hashWith(Blake2s(256), dog)  #257 (line in Coconut source)
    assert (  #258 (line in Coconut source)
        (hashBlockSize(SHA256()), hashBlockSize(SHA512()), hashBlockSize(SHA3_256()))  #259 (line in Coconut source)
        == (64, 128, 136))  #260 (line in Coconut source)
    assert "multiple of 8" in str(raised(lambda: hashWith(SHAKE128(7), dog)))  #262 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_contexts)  #247 (line in Coconut source)


macs: T.List[T.Any] = [  #265 (line in Coconut source)
    (MD5(), "74e6f7298a9c2d168935f58c001bad88", "80070713463e7749b90c2dc24911e275"), (  #266 (line in Coconut source)
        SHA1(),  #268 (line in Coconut source)
        "fbdb1d1b18aa6c08324b7d64b71fb76370690e1d",  #269 (line in Coconut source)
        "de7c9b85b8b78aa6bc8a7a36f70a90701c9db4d9"), (  #270 (line in Coconut source)
        SHA256(),  #273 (line in Coconut source)
        "b613679a0814d9ec772f95d778c35fc5ff1697c493715653c6c712144292c5ad",  #274 (line in Coconut source)
        "f7bc83f430538424b13298e6aa6fb143ef4d59a14946175997479dbc2d1a3cd8")]  #275 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #265 (line in Coconut source)


@pytest.mark.parametrize("alg, of_empty, of_dog", macs)  #280 (line in Coconut source)
def test_hmac(alg: T.Any, of_empty: str, of_dog: str) -> None:  #281 (line in Coconut source)
    assert show(hmac(alg, b"", b"").hmacGetDigest) == of_empty  #282 (line in Coconut source)
    code = hmac(alg, b"key", dog)  #283 (line in Coconut source)
    assert convert(code).hex() == of_dog  #284 (line in Coconut source)
    assert (  #285 (line in Coconut source)
        code == HMAC.hmacLazy(alg, b"key", [dog[:3], dog[3:]]) != hmac(alg, b"key", cog))  #286 (line in Coconut source)
    assert hash(code) == hash(hmac(alg, b"key", dog))  #288 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_hmac)  #280 (line in Coconut source)


def test_hmac_against_python() -> None:  #291 (line in Coconut source)
    import hmac as python_hmac  #292 (line in Coconut source)

    keys = [bytes(range(n)) for n in (1, 63, 64, 65, 128, 129, 200)]  #294 (line in Coconut source)
    assert all(  #295 (line in Coconut source)
        (convert(hmac(SHA256(), k, dog)) == python_hmac.new(k, dog, "sha256").digest()  #296 (line in Coconut source)
        for k in keys))  #297 (line in Coconut source)
    assert all(  #299 (line in Coconut source)
        (convert(hmac(SHA3_512(), k, dog)) == python_hmac.new(k, dog, "sha3_512").digest()  #300 (line in Coconut source)
        for k in keys))  #301 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_hmac_against_python)  #291 (line in Coconut source)


pbkdf2: T.List[T.Any] = [  #305 (line in Coconut source)
    (SHA1(), b"password", b"salt", 2, "ea6c014dc72d6f8ccd1ed92ace1d41f0d8de8957"),  #306 (line in Coconut source)
    (SHA1(), b"password", b"salt", 4096, "4b007901b765489abead49d926f721d065a429c1"), (  #307 (line in Coconut source)
        SHA1(),  #309 (line in Coconut source)
        b"passwordPASSWORDpassword",  #310 (line in Coconut source)
        b"saltSALTsaltSALTsaltSALTsaltSALTsalt",  #311 (line in Coconut source)
        4096,  #312 (line in Coconut source)
        "3d2eec4fe41c849b80c8d83662c0e44a8b291a964cf2f07038"),  #313 (line in Coconut source)
    (SHA1(), b"pass\x00word", b"sa\x00lt", 4096, "56fa6aa75548099dcc37d7f03425e0c3"), (  #315 (line in Coconut source)
        SHA256(),  #317 (line in Coconut source)
        b"password",  #318 (line in Coconut source)
        b"salt",  #319 (line in Coconut source)
        2,  #320 (line in Coconut source)
        "ae4d0c95af6b46d32d0adff928f06dd02a303f8ef3c251dfd6e2d85a95474c43"), (  #321 (line in Coconut source)
        SHA256(),  #324 (line in Coconut source)
        b"passwordPASSWORDpassword",  #325 (line in Coconut source)
        b"saltSALTsaltSALTsaltSALTsaltSALTsalt",  #326 (line in Coconut source)
        4096,  #327 (line in Coconut source)
        "348c89dbcbd32b2f32d814b8116e84cf2b17347ebc1800181c4e2a1fb8dd53e1c635518c7dac47e9"), (  #328 (line in Coconut source)
        SHA512(),  #331 (line in Coconut source)
        b"password",  #332 (line in Coconut source)
        b"salt",  #333 (line in Coconut source)
        1,  #334 (line in Coconut source)
        "867f70cf1ade02cff3752599a3a53dc4af34c7a669815ae5d513554e1c8cf252"), (  #335 (line in Coconut source)
        SHA512(),  #338 (line in Coconut source)
        b"password",  #339 (line in Coconut source)
        b"salt",  #340 (line in Coconut source)
        2,  #341 (line in Coconut source)
        "e1d9c16aa681708a45f5c7c4e215ceb66e011a2e9f0040713f18aefdb866d53c"), (  #342 (line in Coconut source)
        SHA512(),  #345 (line in Coconut source)
        b"password",  #346 (line in Coconut source)
        b"salt",  #347 (line in Coconut source)
        4096,  #348 (line in Coconut source)
        "d197b1b33db0143e018b12f3d1d1479e6cdebdcc97c5c0f87f6902e072f457b5"), (  #349 (line in Coconut source)
        SHA512(),  #352 (line in Coconut source)
        b"passwordPASSWORDpassword",  #353 (line in Coconut source)
        b"saltSALTsaltSALTsaltSALTsaltSALTsalt",  #354 (line in Coconut source)
        1,  #355 (line in Coconut source)
        "6e23f27638084b0f7ea1734e0d9841f55dd29ea60a834466f3396bac801fac1eeb63802f03a0b4acd7603e3699c8b74437be83ff01ad7f55dac1ef60f4d56480c35ee68fd52c6936")]  #356 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #305 (line in Coconut source)


@pytest.mark.parametrize("alg, password, salt, iterations, expected", pbkdf2)  #361 (line in Coconut source)
def test_pbkdf2(  #362 (line in Coconut source)
    alg: T.Any,  #363 (line in Coconut source)
    password: bytes,  #364 (line in Coconut source)
    salt: bytes,  #365 (line in Coconut source)
    iterations: int,  #366 (line in Coconut source)
    expected: str  #367 (line in Coconut source)
    ) -> None:  #368 (line in Coconut source)
    params = PBKDF2.Parameters(iterations, len(expected) // 2)  #369 (line in Coconut source)
    assert PBKDF2.generate(PBKDF2.prfHMAC(alg), params, password, salt).hex() == expected  #370 (line in Coconut source)
    if iterations < 10:  #371 (line in Coconut source)
        # (a PRF that generate doesn't know, so that it can't use hashlib's)
        prf = lambda key: PBKDF2.prfHMAC(alg)(key)  #373 (line in Coconut source)
        assert PBKDF2.generate(prf, params, password, salt).hex() == expected  #374 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_pbkdf2)  #361 (line in Coconut source)


def test_pbkdf2_fast() -> None:  #377 (line in Coconut source)
    params = PBKDF2.Parameters(2, 5)  #378 (line in Coconut source)
    assert PBKDF2.fastPBKDF2_SHA1(params, b"password", b"salt").hex() == "ea6c014dc7"  #379 (line in Coconut source)
    assert PBKDF2.fastPBKDF2_SHA256(params, b"password", b"salt").hex() == "ae4d0c95af"  #380 (line in Coconut source)
    assert PBKDF2.fastPBKDF2_SHA512(params, b"password", b"salt").hex() == "e1d9c16aa6"  #381 (line in Coconut source)
    assert (  #382 (line in Coconut source)
        PBKDF2.generate(  #383 (line in Coconut source)
            PBKDF2.prfHMAC(Blake2b_256()), PBKDF2.Parameters(3, 0), b"p", b"s")  #384 (line in Coconut source)
        == b"")  #386 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_pbkdf2_fast)  #377 (line in Coconut source)


scrypts: T.List[T.Any] = [(  #390 (line in Coconut source)
        Scrypt.Parameters(16, 1, 1, 64),  #392 (line in Coconut source)
        b"",  #393 (line in Coconut source)
        b"",  #394 (line in Coconut source)
        "77d6576238657b203b19ca42c18a0497f16b4844e3074ae8dfdffa3fede21442fcd0069ded0948f8326a753a0fc81f17e8d3e0fb2e0d3628cf35e20c38d18906"), (  #395 (line in Coconut source)
        Scrypt.Parameters(1024, 8, 16, 64),  #398 (line in Coconut source)
        b"password",  #399 (line in Coconut source)
        b"NaCl",  #400 (line in Coconut source)
        "fdbabe1c9d3472007856e7190d01e9fe7c6ad7cbc8237830e77376634b3731622eaf30d92e22a3886ff109279d9830dac727afb94a83ee6d8360cbdfa2cc0640"), (  #401 (line in Coconut source)
        Scrypt.Parameters(16384, 8, 1, 64),  #404 (line in Coconut source)
        b"pleaseletmein",  #405 (line in Coconut source)
        b"SodiumChloride",  #406 (line in Coconut source)
        "7023bdcb3afd7348461c06cd81fd38ebfda8fbba904f8e3ea9b543f6545da1f2d5432955613f0fcf62d49705242a9af9e61e85dc0d651e40dfcf017b45575887")]  #407 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #390 (line in Coconut source)


@pytest.mark.parametrize("params, password, salt, expected", scrypts)  #412 (line in Coconut source)
def test_scrypt(  #413 (line in Coconut source)
    params: Scrypt.Parameters,  #414 (line in Coconut source)
    password: bytes,  #415 (line in Coconut source)
    salt: bytes,  #416 (line in Coconut source)
    expected: str  #417 (line in Coconut source)
    ) -> None:  #418 (line in Coconut source)
    assert Scrypt.generate(params, password, salt).hex() == expected  #419 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_scrypt)  #412 (line in Coconut source)


def test_scrypt_memory() -> None:  #422 (line in Coconut source)
    # (64 MiB, which is more than hashlib lets it have by default)
    assert (  #424 (line in Coconut source)
        len(Scrypt.generate(Scrypt.Parameters(2**16, 8, 1, 32), b"password", b"salt"))  #425 (line in Coconut source)
        == 32)  #426 (line in Coconut source)


# (from RFC 5869)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_scrypt_memory)  #422 (line in Coconut source)


def test_hkdf() -> None:  #431 (line in Coconut source)
    prk = HKDF.extract(SHA256(), bytes(range(13)), b"\x0b" * 22)  #432 (line in Coconut source)
    okm = "3cb25f25faacd57a90434f64d0362f2a2d2d0a90cf1a5a4c5db02d56ecc4c5bf34007208d5b887185865"  #433 (line in Coconut source)
    info = bytes(range(0xf0, 0xfa))  #434 (line in Coconut source)
    assert HKDF.expand(prk, info, 42).hex() == okm  #435 (line in Coconut source)
    assert HKDF.expand(prk, info, 5).hex() == okm[:10]  #436 (line in Coconut source)
    assert HKDF.expand(prk, info, 0) == b""  #437 (line in Coconut source)
    long = HKDF.extract(SHA256(), bytes(range(0x60, 0xb0)), bytes(range(80)))  #438 (line in Coconut source)
    assert (  #439 (line in Coconut source)
        HKDF.expand(long, bytes(range(0xb0, 0x100)), 82)  #440 (line in Coconut source)
        .hex()  #441 (line in Coconut source)
        .startswith("b11e398dc80327a1c8e7f78c596a4934"))  #442 (line in Coconut source)
    assert len(HKDF.expand(long, b"", 255 * 32)) == 255 * 32  #444 (line in Coconut source)
    assert "can't make" in str(raised(lambda: HKDF.expand(long, b"", 255 * 32 + 1)))  #445 (line in Coconut source)
    assert HKDF.toPRK(SHA256(), convert(prk)) == Just(prk)  #446 (line in Coconut source)
    assert HKDF.toPRK(SHA256(), b"short") == nothing  #447 (line in Coconut source)
    assert "scrubbed" in repr(prk)  #448 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_hkdf)  #431 (line in Coconut source)


def test_hotp() -> None:  #451 (line in Coconut source)
    key = b"12345678901234567890"  #452 (line in Coconut source)
    codes = [  #453 (line in Coconut source)
        755224, 287082, 359152, 969429, 338314, 254676, 287922, 162583, 399871, 520489]  #454 (line in Coconut source)
    assert [hotp(SHA1(), OTP6(), key, i) for i in range(10)] == codes  #456 (line in Coconut source)
    again = lambda window, start, passwords: resynchronize(  #457 (line in Coconut source)
        SHA1(), OTP6(), window, key, start, passwords)  #458 (line in Coconut source)
    assert again(0, 3, (codes[3], [])) == Just(4)  #460 (line in Coconut source)
    assert again(5, 0, (codes[4], codes[5:7])) == Just(7)  #461 (line in Coconut source)
    assert again(3, 0, (codes[4], [])) == nothing  #462 (line in Coconut source)
    assert again(5, 0, (codes[4], [codes[6],])) == nothing  #463 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_hotp)  #451 (line in Coconut source)


@_coconut_tco  #466 (line in Coconut source)
def eight(alg: T.Any) -> TOTPParams:  #466 (line in Coconut source)
    return _coconut_tail_call_of(fromRight)(  #466 (line in Coconut source)
        defaultTOTPParams, mkTOTPParams(alg, 0, 30, OTP8(), TwoSteps()))  #467 (line in Coconut source)


# (from RFC 6238, whose keys are the digits over and over, as long as the hash is)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(eight)  #466 (line in Coconut source)


def test_totp() -> None:  #472 (line in Coconut source)
    key = b"1234567890" * 7  #473 (line in Coconut source)
    times = [59, 1111111109, 1111111111, 1234567890, 2000000000, 20000000000]  #474 (line in Coconut source)
    assert [totp(eight(SHA1()), key[:20], t) for t in times] == [  #475 (line in Coconut source)
        94287082, 7081804, 14050471, 89005924, 69279037, 65353130]  #476 (line in Coconut source)
    assert [totp(eight(SHA256()), key[:32], t) for t in times] == [  #478 (line in Coconut source)
        46119246, 68084774, 67062674, 91819424, 90698825, 77737706]  #479 (line in Coconut source)
    assert [totp(eight(SHA512()), key[:64], t) for t in times] == [  #481 (line in Coconut source)
        90693936, 25091201, 99943326, 93441116, 38618901, 47863826]  #482 (line in Coconut source)
    code = totp(defaultTOTPParams, key, 1000)  #484 (line in Coconut source)
    # (1000 is 10 seconds into its step)
    shifts = [-71, -70, 0, 79, 80]  #486 (line in Coconut source)
    assert [totpVerify(defaultTOTPParams, key, 1000 + t, code) for t in shifts] == [  #487 (line in Coconut source)
        False, True, True, True, False]  #488 (line in Coconut source)
    steps = [mkTOTPParams(SHA1(), 0, x, OTP6(), TwoSteps()) for x in (0, 301)]  #490 (line in Coconut source)
    assert steps == [  #491 (line in Coconut source)
        Left("Time step must be greater than zero"),  #492 (line in Coconut source)
        Left("Time step cannot be greater than 300 seconds")]  #493 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_totp)  #472 (line in Coconut source)


def test_random_bytes() -> None:  #497 (line in Coconut source)
    one, two = unIO(getRandomBytes(16)), unIO(getRandomBytes(16))  #498 (line in Coconut source)
    assert len(one) == len(two) == 16 and one != two  #499 (line in Coconut source)


# Data.ByteArray:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_random_bytes)  #497 (line in Coconut source)


def test_byte_arrays() -> None:  #505 (line in Coconut source)
    assert BA.unpack(BA.pack([1, 2])) == [1, 2]  #506 (line in Coconut source)
    assert (  #507 (line in Coconut source)
        BA.cons(1, b"\2")  #508 (line in Coconut source)
        == BA.snoc(b"\1", 2)  #509 (line in Coconut source)
        == BA.concat([b"\1", bytearray(b"\2")])  #510 (line in Coconut source)
        == b"\1\2")  #511 (line in Coconut source)
    assert (BA.uncons(b"ab"), BA.uncons(b"")) == (Just((97, b"b")), nothing)  #513 (line in Coconut source)
    assert (BA.take(1, b"abc"), BA.drop(1, b"abc"), BA.splitAt(-1, b"ab")) == (  #514 (line in Coconut source)
        b"a", b"bc", (b"", b"ab"))  #515 (line in Coconut source)
    assert BA.span((_coconut_complex_partial(_coconut.operator.lt, {1: 98}, 2, ())), b"abab") == (b"a", b"bab")  #517 (line in Coconut source)
    assert BA.xor(b"\x0f\xff", b"\x01\x01\x01") == b"\x0e\xfe"  #518 (line in Coconut source)
    assert BA.reverse(b"abc") == b"cba"  #519 (line in Coconut source)
    assert (BA.replicate(2, 1), BA.zero(2), BA.null(BA.empty)) == (  #520 (line in Coconut source)
        b"\1\1", b"\0\0", True)  #521 (line in Coconut source)
    assert BA.any((_coconut_complex_partial(_coconut.operator.eq, {1: 97}, 2, ())), b"ab") and not BA.all((_coconut_complex_partial(_coconut.operator.eq, {1: 97}, 2, ())), b"ab")  #523 (line in Coconut source)
    assert constEq(hashWith(MD5(), dog), convert(hashWith(MD5(), dog))) and not constEq(  #524 (line in Coconut source)
        b"a", b"ab")  #525 (line in Coconut source)
    assert BA.eq(memoryview(b"a"), b"a") and BA.length(hashWith(MD5(), dog)) == 16  #527 (line in Coconut source)
    assert (isinstance)(raised(lambda: BA.index(b"a", -1)), IndexError)  #528 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_byte_arrays)  #505 (line in Coconut source)


def test_scrubbed_bytes() -> None:  #531 (line in Coconut source)
    secret = ScrubbedBytes(b"secret")  #532 (line in Coconut source)
    assert (show(secret), str(secret), repr(secret)) == ("<scrubbed-bytes>",) * 3  #533 (line in Coconut source)
    assert (  #534 (line in Coconut source)
        secret == ScrubbedBytes(b"secret") and secret == b"secret" and secret != b"other")  #535 (line in Coconut source)
    assert type(convert(secret)) is bytes and convert(secret) == b"secret"  #537 (line in Coconut source)
    assert hash(secret) == hash(b"secret")  #538 (line in Coconut source)
    assert (  #539 (line in Coconut source)
        convert((_coconut_op_U3c_U3e)(secret, b"!")) == b"secret!"  #540 (line in Coconut source)
        and show((_coconut_op_U3c_U3e)(secret, b"!")) == "<scrubbed-bytes>")  #541 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_scrubbed_bytes)  #531 (line in Coconut source)


def test_encoding() -> None:  #545 (line in Coconut source)
    text = b"Is 3 > 2?"  #546 (line in Coconut source)
    bases = [Base16(), Base32(), Base64(), Base64URLUnpadded(), Base64OpenBSD()]  #547 (line in Coconut source)
    assert [convertToBase(base, text) for base in bases] == [  #548 (line in Coconut source)
        b"49732033203e20323f",  #549 (line in Coconut source)
        b"JFZSAMZAHYQDEPY=",  #550 (line in Coconut source)
        b"SXMgMyA+IDI/",  #551 (line in Coconut source)
        b"SXMgMyA-IDI_",  #552 (line in Coconut source)
        b"QVKeKw.8GBG9"]  #553 (line in Coconut source)
    rand = random.Random(1)  #555 (line in Coconut source)
    inputs = [bytes((rand.randrange(256) for _ in range(n))) for n in range(20)]  #556 (line in Coconut source)
    assert all(  #557 (line in Coconut source)
        (convertFromBase(base, convertToBase(base, b)) == Right(b)  #558 (line in Coconut source)
        for base in bases  #559 (line in Coconut source)
        for b in inputs))  #560 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_encoding)  #545 (line in Coconut source)


def test_encoding_errors() -> None:  #564 (line in Coconut source)
    assert convertFromBase(Base64(), b"!!!") == Left("base64: input: invalid length")  #565 (line in Coconut source)
    assert convertFromBase(Base64(), b"ab!=") == Left(  #566 (line in Coconut source)
        "base64: input: invalid encoding at offset: 2")  #567 (line in Coconut source)
    assert convertFromBase(Base64(), b"a=bc") == Left(  #569 (line in Coconut source)
        "base64: input: invalid encoding at offset: 1")  #570 (line in Coconut source)
    assert convertFromBase(Base16(), b"abc") == Left("base16: input: invalid length")  #572 (line in Coconut source)
    assert convertFromBase(Base16(), b"0g") == Left(  #573 (line in Coconut source)
        "base16: input: invalid encoding at offset: 1")  #574 (line in Coconut source)
    assert convertFromBase(Base32(), b"mzxw6===") == Left(  #576 (line in Coconut source)
        "base32: input: invalid encoding at offset: 0")  #577 (line in Coconut source)
    assert convertFromBase(Base32(), b"MZXW6===") == Right(b"foo")  #579 (line in Coconut source)
    assert all(  #580 (line in Coconut source)
        ((isinstance)(convertFromBase(Base32(), b"A" * (8 - n) + b"=" * n), Left)  #581 (line in Coconut source)
        for n in (2, 5, 7, 8)))  #582 (line in Coconut source)
    assert convertFromBase(Base64URLUnpadded(), b"a") == Left(  #584 (line in Coconut source)
        "base64URL unpadded: input: invalid length")  #585 (line in Coconut source)
    assert convertFromBase(Base64OpenBSD(), b"a+") == Left(  #587 (line in Coconut source)
        "base64 unpadded: input: invalid encoding at offset: 1")  #588 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_encoding_errors)  #564 (line in Coconut source)
