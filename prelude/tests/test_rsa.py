#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x50afb072

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../prelude-source/tests/test_rsa.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Crypto.PubKey.RSA and Data.X509.Memory."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



import base64 as _base64  #3 (line in Coconut source)

import pytest  #5 (line in Coconut source)

from prelude.base.io import unIO  #7 (line in Coconut source)
from prelude.base.show import show  #8 (line in Coconut source)
from prelude.base.types import Either  #9 (line in Coconut source)
from prelude.base.types import Just  #9 (line in Coconut source)
from prelude.base.types import Left  #9 (line in Coconut source)
from prelude.base.types import Right  #9 (line in Coconut source)
from prelude.base.types import either  #9 (line in Coconut source)
from prelude.base.types import error  #9 (line in Coconut source)
from prelude.base.types import nothing  #9 (line in Coconut source)
from prelude.Crypto.Hash import hashWith  #10 (line in Coconut source)
from prelude.Crypto.Hash.Algorithms import MD5  #11 (line in Coconut source)
from prelude.Crypto.Hash.Algorithms import RIPEMD160  #11 (line in Coconut source)
from prelude.Crypto.Hash.Algorithms import SHA1  #11 (line in Coconut source)
from prelude.Crypto.Hash.Algorithms import SHA256  #11 (line in Coconut source)
from prelude.Crypto.Hash.Algorithms import SHA384  #11 (line in Coconut source)
from prelude.Crypto.Hash.Algorithms import SHA3_256  #11 (line in Coconut source)
from prelude.Crypto.Hash.Algorithms import SHA512  #11 (line in Coconut source)
from prelude.Crypto.Hash.Algorithms import SHAKE128  #11 (line in Coconut source)
from prelude.Crypto.PubKey.ECC.Generate import generateQ  #21 (line in Coconut source)
from prelude.Crypto.PubKey.ECC.Prim import encodePoint  #22 (line in Coconut source)
from prelude.Crypto.PubKey.ECC.Types import getCurveByName  #23 (line in Coconut source)
from prelude.Crypto.PubKey.ECC.Types import SEC_p256r1  #23 (line in Coconut source)
from prelude.Crypto.PubKey.MaskGenFunction import mgf1  #24 (line in Coconut source)
from prelude.Crypto.PubKey.RSA import Error  #25 (line in Coconut source)
from prelude.Crypto.PubKey.RSA import InvalidParameters  #25 (line in Coconut source)
from prelude.Crypto.PubKey.RSA import MessageNotRecognized  #25 (line in Coconut source)
from prelude.Crypto.PubKey.RSA import MessageSizeIncorrect  #25 (line in Coconut source)
from prelude.Crypto.PubKey.RSA import MessageTooLong  #25 (line in Coconut source)
from prelude.Crypto.PubKey.RSA import PrivateKey  #25 (line in Coconut source)
from prelude.Crypto.PubKey.RSA import PublicKey  #25 (line in Coconut source)
from prelude.Crypto.PubKey.RSA import SignatureTooLong  #25 (line in Coconut source)
from prelude.Crypto.PubKey.RSA import generate  #25 (line in Coconut source)
from prelude.Crypto.PubKey.RSA import generateBlinder  #25 (line in Coconut source)
from prelude.Crypto.PubKey.RSA import generateWith  #25 (line in Coconut source)
from prelude.Crypto.PubKey.RSA.Types import KeyPair  #38 (line in Coconut source)
from prelude.Crypto.PubKey.RSA.Types import private_n  #38 (line in Coconut source)
from prelude.Crypto.PubKey.RSA.Types import private_size  #38 (line in Coconut source)
from prelude.Crypto.PubKey.RSA.Types import toPrivateKey  #38 (line in Coconut source)
from prelude.Crypto.PubKey.RSA.Types import toPublicKey  #38 (line in Coconut source)
import prelude.Crypto.PubKey.RSA.OAEP as OAEP  #45 (line in Coconut source)
import prelude.Crypto.PubKey.RSA.PKCS15 as PKCS15  #46 (line in Coconut source)
import prelude.Crypto.PubKey.RSA.PSS as PSS  #47 (line in Coconut source)
from prelude.Data.X509 import PrivKeyEC  #48 (line in Coconut source)
from prelude.Data.X509 import PrivKeyRSA  #48 (line in Coconut source)
from prelude.Data.X509 import PubKeyEC  #48 (line in Coconut source)
from prelude.Data.X509 import PubKeyRSA  #48 (line in Coconut source)
from prelude.Data.X509.Memory import readKeyFileFromMemory  #49 (line in Coconut source)
from prelude.Data.X509.Memory import readPubKeyFileFromMemory  #49 (line in Coconut source)
from prelude.tests.helpers import raised  #50 (line in Coconut source)


# The first key and signature of RSA's own PSS test vectors, and the first key
# and message of the ones for OAEP, which crypton's tests have too:


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #57 (line in Coconut source)

@_coconut_tco  #57 (line in Coconut source)
def right(result: Either[Error, _coconut_typevar_A_0]) -> _coconut_typevar_A_0:  #57 (line in Coconut source)
    @_coconut_tco  #57 (line in Coconut source)
    def _coconut_lambda_0(err: Error):  #58 (line in Coconut source)
        return _coconut_tail_call_of(error)(str(err))  #58 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None,  #57 (line in Coconut source)
        lambda: {"Error": lambda: Error})  #58 (line in Coconut source)



    return _coconut_tail_call_of(either)((_coconut_lambda_0)  #57 (line in Coconut source)
        , ident, result)  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(right)  #57 (line in Coconut source)


@_coconut_tco  #62 (line in Coconut source)
def _hex(digits: str) -> bytes:  #62 (line in Coconut source)
    return _coconut_tail_call_of(bytes.fromhex)("".join(digits.split()))  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_hex)  #62 (line in Coconut source)


def _number(digits: str) -> int:  #65 (line in Coconut source)
    return int("".join(digits.split()), 16)  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_number)  #65 (line in Coconut source)


pss_key = PrivateKey(  #68 (line in Coconut source)
    PublicKey(128, _number("""
        a2ba40ee07e3b2bd2f02ce227f36a195024486e49c19cb41bbbdfbba98b22b0e577c2eea
        ffa20d883a76e65e394c69d4b3c05a1e8fadda27edb2a42bc000fe888b9b32c22d15add0
        cd76b3e7936e19955b220dd17d4ea904b1ec102b2e4de7751222aa99151024c7cb41cc5e
        a21d00eeb41f7c800834d2c6e06bce3bce7ea9a5
    """), 0x10001),  #74 (line in Coconut source)
    _number("""
        50e2c3e38d886110288dfc68a9533e7e12e27d2aa56d2cdb3fb6efa990bcff29e1d2987f
        b711962860e7391b1ce01ebadb9e812d2fbdfaf25df4ae26110a6d7a26f0b810f54875e1
        7dd5c9fb6d641761245b81e79f8c88f0e55a6dcd5f133abd35f8f4ec80adf1bf86277a58
        2894cb6ebcd2162f1c7534f1f4947b129151b71
    """),  #80 (line in Coconut source)
    _number("""
        d17f655bf27c8b16d35462c905cc04a26f37e2a67fa9c0ce0dced472394a0df743fe7f92
        9e378efdb368eddff453cf007af6d948e0ade757371f8a711e278f6b
    """),  #84 (line in Coconut source)
    _number("""
        c6d92b6fee7414d1358ce1546fb62987530b90bd15e0f14963a5e2635adb69347ec0c01b
        2ab1763fd8ac1a592fb22757463a982425bb97a3a437c5bf86d03f2f
    """),  #88 (line in Coconut source)
    _number("""
        9d0dbf83e5ce9e4b1754dcd5cd05bcb7b55f1508330ea49f14d4e889550f8256cb5f806d
        ff34b17ada44208853577d08e4262890acf752461cea05547601bc4f
    """),  #92 (line in Coconut source)
    _number("""
        1291a524c6b7c059e90e46dc83b2171eb3fa98818fd179b6c8bf6cecaa476303abf283fe
        05769cfc495788fe5b1ddfde9e884a3cd5e936b7e955ebf97eb563b1
    """),  #96 (line in Coconut source)
    _number("""
        a63f1da38b950c9ad1c67ce0d677ec2914cd7d40062df42a67eb198a176f9742aac7c5fe
        a14f2297662b84812c4defc49a8025ab4382286be4c03788dd01d69f
    """))  #100 (line in Coconut source)

pss_message = _hex("""
    859eef2fd78aca00308bdc471193bf55bf9d78db8f8a672b484634f3c9c26e6478ae10260fe0
    dd8c082e53a5293af2173cd50c6d5d354febf78b26021c25c02712e78cd4694c9f469777e451
    e7f8e9e04cd3739c6bbfedae487fb55644e9ca74ff77a53cb729802f6ed4a5ffa8ba159890fc
""")  #107 (line in Coconut source)

pss_salt = _hex("""
    e3b5d5d002c1bce50c2b65ef88a188d83bce7e61
""")  #111 (line in Coconut source)

pss_signature = _hex("""
    8daa627d3de7595d63056c7ec659e54406f10610128baae821c8b2a0f3936d54dc3bdce46689
    f6b7951bb18e840542769718d5715d210d85efbb596192032c42be4c29972c856275eb6d5a45
    f05f51876fc6743deddd28caec9bb30ea99e02c3488269604fe497f74ccd7c7fca1671897123
    cbd30def5d54a2b5536ad90a747e
""")  #118 (line in Coconut source)

oaep_key = PrivateKey(  #120 (line in Coconut source)
    PublicKey(128, _number("""
        bbf82f090682ce9c2338ac2b9da871f7368d07eed41043a440d6b6f07454f51fb8dfbaaf
        035c02ab61ea48ceeb6fcd4876ed520d60e1ec4619719d8a5b8b807fafb8e0a3dfc73772
        3ee6b4b7d93a2584ee6a649d060953748834b2454598394ee0aab12d7b61a51f527a9a41
        f6c1687fe2537298ca2a8f5946f8e5fd091dbdcb
    """), 0x11),  #126 (line in Coconut source)
    _number("""
        a5dafc5341faf289c4b988db30c1cdf83f31251e0668b42784813801579641b29410b3c7
        998d6bc465745e5c392669d6870da2c082a939e37fdcb82ec93edac97ff3ad5950accfbc
        111c76f1a9529444e56aaf68c56c092cd38dc3bef5d20a939926ed4f74a13eddfbe1a1ce
        cc4894af9428c2b7b8883fe4463a4bc85b1cb3c1
    """),  #132 (line in Coconut source)
    _number("""
        eecfae81b1b9b3c908810b10a1b5600199eb9f44aef4fda493b81a9e3d84f632124ef023
        6e5d1e3b7e28fae7aa040a2d5b252176459d1f397541ba2a58fb6599
    """),  #136 (line in Coconut source)
    _number("""
        c97fb1f027f453f6341233eaaad1d9353f6c42d08866b1d05a0f2035028b9d869840b416
        66b42e92ea0da3b43204b5cfce3352524d0416a5a441e700af461503
    """),  #140 (line in Coconut source)
    _number("""
        54494ca63eba0337e4e24023fcd69a5aeb07dddc0183a4d0ac9b54b051f2b13ed9490975
        eab77414ff59c1f7692e9a2e202b38fc910a474174adc93c1f67c981
    """),  #144 (line in Coconut source)
    _number("""
        471e0290ff0af0750351b7f878864ca961adbd3a8a7e991c5c0556a94c3146a7f9803f8f
        6f8ae342e931fd8ae47a220d1b99a495849807fe39f9245a9836da3d
    """),  #148 (line in Coconut source)
    _number("""
        b06c4fdabb6301198d265bdbae9423b380f271f73453885093077fcd39e2119fc9863215
        4f5883b167a967bf402b4e9e2e0f9656e698ea3666edfb25798039f7
    """))  #152 (line in Coconut source)

oaep_message = _hex("""
    d436e99569fd32a7c8a05bbc90d32c49
""")  #157 (line in Coconut source)

oaep_seed = _hex("""
    aafd12f659cae63489b479e5076ddec2f06cb58f
""")  #161 (line in Coconut source)

oaep_encrypted = _hex("""
    1253e04dc0a5397bb44a7ab87e9bf2a039a33d1e996fc82a94ccd30074c95df763722017069e
    5268da5d1c0b4f872cf653c11df82314a67968dfeae28def04bb6d84b1c31d654a1970e5783b
    d6eb96a024c2ca2f4a90fe9f2ef5c9c140e5bb48da9536ad8700c84fc9130adea74e558d51a7
    4ddf85d8b50de96838d6063e0955
""")  #168 (line in Coconut source)


# A key that's far too small to be a secret, from OpenSSL:


def _pem(name: str, body: str) -> bytes:  #174 (line in Coconut source)
    return (f"-----BEGIN {name}-----{body}-----END {name}-----\n".encode())  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pem)  #174 (line in Coconut source)


rsa_private = _pem("RSA PRIVATE KEY", """
    MIIBOgIBAAJBAOooetMxenSDLA2RrO3JyKt3CdRePwiGRu9xjrpjquLZHVXe0oCi
    UgZE3mEtwF1JKc+wc+Q9l+1La787d4hy9vsCAwEAAQJBALYO0SihYK90SW0nZYfg
    isheHmNi/6lWFZMX/LwIwBXs8nHAQ7TNj/9d4BLx3wNEZuTHxzdWuraCS6qTTHbc
    KDkCIQD4UE7q9u9A1ZTy5wNktr7VvJHW05hIHnKPCf8r1CeWfQIhAPFn/+cw3jmD
    dDEbNhwFN2Ar8ey5wqBz5E+g5fzOUiTXAiAXQKXzOMZ0wstc56cYskgyiaL6g/v5
    nOhLXrtHZmmCnQIgSlCYv8QUdSIZj9BvrNqSPIHqvNRGrPxgSX8frd6Z/QsCIFrh
    pGAzHicXQ6YhJyDKIYZt16xHWBuLLzAt9fSKsDrd
""")  #187 (line in Coconut source)

pkcs8_private = _pem("PRIVATE KEY", """
    MIIBVAIBADANBgkqhkiG9w0BAQEFAASCAT4wggE6AgEAAkEA6ih60zF6dIMsDZGs
    7cnIq3cJ1F4/CIZG73GOumOq4tkdVd7SgKJSBkTeYS3AXUkpz7Bz5D2X7Utrvzt3
    iHL2+wIDAQABAkEAtg7RKKFgr3RJbSdlh+CKyF4eY2L/qVYVkxf8vAjAFezyccBD
    tM2P/13gEvHfA0Rm5MfHN1a6toJLqpNMdtwoOQIhAPhQTur270DVlPLnA2S2vtW8
    kdbTmEgeco8J/yvUJ5Z9AiEA8Wf/5zDeOYN0MRs2HAU3YCvx7LnCoHPkT6Dl/M5S
    JNcCIBdApfM4xnTCy1znpxiySDKJovqD+/mc6Eteu0dmaYKdAiBKUJi/xBR1IhmP
    0G+s2pI8geq81Eas/GBJfx+t3pn9CwIgWuGkYDMeJxdDpiEnIMohhm3XrEdYG4sv
    MC319IqwOt0=
""")  #198 (line in Coconut source)

rsa_public = _pem("RSA PUBLIC KEY", """
    MEgCQQDqKHrTMXp0gywNkaztycirdwnUXj8IhkbvcY66Y6ri2R1V3tKAolIGRN5h
    LcBdSSnPsHPkPZftS2u/O3eIcvb7AgMBAAE=
""")  #203 (line in Coconut source)

any_public = _pem("PUBLIC KEY", """
    MFwwDQYJKoZIhvcNAQEBBQADSwAwSAJBAOooetMxenSDLA2RrO3JyKt3CdRePwiG
    Ru9xjrpjquLZHVXe0oCiUgZE3mEtwF1JKc+wc+Q9l+1La787d4hy9vsCAwEAAQ==
""")  #208 (line in Coconut source)

ec_public = _pem("PUBLIC KEY", """
    MFkwEwYHKoZIzj0CAQYIKoZIzj0DAQcDQgAExTfnl/sH1yyDimDKYNCC1hEcdoWN
    bGJ0v7vMAVGyTmMW5/PnNSCzN4C8Zao4IdV/jHzDfTma9/gjjAnZD8qokg==
""")  #213 (line in Coconut source)

ec_private = _pem("PRIVATE KEY", """
    MIGHAgEAMBMGByqGSM49AgEGCCqGSM49AwEHBG0wawIBAQQgY0M3w5xx6sGTxNIK
    ScKt53CwrKOO9JOLlFJRCLL1hxWhRANCAATFN+eX+wfXLIOKYMpg0ILWERx2hY1s
    YnS/u8wBUbJOYxbn8+c1ILM3gLxlqjgh1X+MfMN9OZr3+COMCdkPyqiS
""")  #219 (line in Coconut source)

encrypted = _pem(  #221 (line in Coconut source)
    "RSA PRIVATE KEY",  #222 (line in Coconut source)
    "\nProc-Type: 4,ENCRYPTED\nDEK-Info: AES-128-CBC,110A87BF\n\nAAAA\n")  #223 (line in Coconut source)

# (openssl dgst -sha256 -sign key.pem, of "hello")
openssl_signature = _base64.b64decode(  #227 (line in Coconut source)
    "6JawT9ulB2WB3XBuUQUBAOPtNe7zc79gERCZobHgTjsA6IXTpo0J/zJvIlto76HPL3OnPOfmbFbD72E8PHmGfA==")  #228 (line in Coconut source)


def test_pem():  #232 (line in Coconut source)
    _coconut_match_to_0 = readKeyFileFromMemory(rsa_private)  #233 (line in Coconut source)
    _coconut_match_check_0 = False  #233 (line in Coconut source)
    if TYPE_CHECKING:  #233 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((_coconut_match_to_0,)))  #233 (line in Coconut source)
        _coconut_match_set_name_key = _coconut.unmatched  #233 (line in Coconut source)
        key = _coconut.unmatched  #233 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_to_0) == 1):  #233 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_to_0[0]  #233 (line in Coconut source)
        if _coconut.isinstance(_coconut_match_temp_0, PrivKeyRSA if TYPE_CHECKING or _coconut_type(PrivKeyRSA) is _coconut_type else _coconut_checkable(PrivKeyRSA)):  #233 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, PrivKeyRSA, 'PrivKeyRSA', 1)  # type: _coconut_matched_fields  #233 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #233 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_1[0]  #233 (line in Coconut source)
                _coconut_match_check_0 = True  #233 (line in Coconut source)
            elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #233 (line in Coconut source)
                _coconut_match_check_0 = None  #233 (line in Coconut source)
                _coconut_match_left_out_0 = (_coconut_match_temp_0, PrivKeyRSA, 'PrivKeyRSA', 1, ())  #233 (line in Coconut source)
    if _coconut_match_check_0:  #233 (line in Coconut source)
        key = _coconut_match_set_name_key  #233 (line in Coconut source)
    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_match_to_0, _coconut.str_like_types)):  #233 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'[PrivKeyRSA(key)] = readKeyFileFromMemory(rsa_private)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #233 (line in Coconut source)
    if not _coconut_match_check_0:  #233 (line in Coconut source)
        raise _coconut_MatchError('[PrivKeyRSA(key)] = readKeyFileFromMemory(rsa_private)', _coconut_match_to_0, (), not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #233 (line in Coconut source)

    assert readKeyFileFromMemory(pkcs8_private) == [PrivKeyRSA(key),]  #234 (line in Coconut source)
    assert readPubKeyFileFromMemory(rsa_public) == [PubKeyRSA(key.private_pub),]  #235 (line in Coconut source)
    assert readPubKeyFileFromMemory(any_public) == [PubKeyRSA(key.private_pub),]  #236 (line in Coconut source)
    assert key.private_pub.public_size == 64, TYPE_CHECKING or _coconut_assert_msg('key.private_pub.public_size == 64', 'key.private_pub.public_size', key.private_pub.public_size)  #237 (line in Coconut source)
    assert key.private_p * key.private_q == private_n(key)  #238 (line in Coconut source)
    assert generateWith((key.private_p, key.private_q), 64, 0x10001) == Just(  #239 (line in Coconut source)
        (key.private_pub, key))  #240 (line in Coconut source)



def test_other_pem():  #244 (line in Coconut source)
    _coconut_match_to_1 = readPubKeyFileFromMemory(ec_public)  #245 (line in Coconut source)
    _coconut_match_check_1 = False  #245 (line in Coconut source)
    if TYPE_CHECKING:  #245 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((_coconut_match_to_1,)))  #245 (line in Coconut source)
        _coconut_match_set_name_name = _coconut.unmatched  #245 (line in Coconut source)
        _coconut_match_set_name_point = _coconut.unmatched  #245 (line in Coconut source)
        name = _coconut.unmatched  #245 (line in Coconut source)
        point = _coconut.unmatched  #245 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_to_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_to_1) == 1):  #245 (line in Coconut source)
        _coconut_match_temp_2 = _coconut_match_to_1[0]  #245 (line in Coconut source)
        if _coconut.isinstance(_coconut_match_temp_2, PubKeyEC if TYPE_CHECKING or _coconut_type(PubKeyEC) is _coconut_type else _coconut_checkable(PubKeyEC)):  #245 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, PubKeyEC, 'PubKeyEC', 2)  # type: _coconut_matched_fields  #245 (line in Coconut source)
            if _coconut_match_temp_3 is not None:  #245 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_3[0]  #245 (line in Coconut source)
                _coconut_match_set_name_point = _coconut_match_temp_3[1]  #245 (line in Coconut source)
                _coconut_match_check_1 = True  #245 (line in Coconut source)
            elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #245 (line in Coconut source)
                _coconut_match_check_1 = None  #245 (line in Coconut source)
                _coconut_match_left_out_1 = (_coconut_match_temp_2, PubKeyEC, 'PubKeyEC', 2, ())  #245 (line in Coconut source)
    if _coconut_match_check_1:  #245 (line in Coconut source)
        name = _coconut_match_set_name_name  #245 (line in Coconut source)
        point = _coconut_match_set_name_point  #245 (line in Coconut source)
    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_match_to_1, _coconut.str_like_types)):  #245 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'[PubKeyEC(name, point)] = readPubKeyFileFromMemory(ec_public)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #245 (line in Coconut source)
    if not _coconut_match_check_1:  #245 (line in Coconut source)
        raise _coconut_MatchError('[PubKeyEC(name, point)] = readPubKeyFileFromMemory(ec_public)', _coconut_match_to_1, (), not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #245 (line in Coconut source)

    _coconut_match_to_2 = readKeyFileFromMemory(ec_private)  #246 (line in Coconut source)
    _coconut_match_check_2 = False  #246 (line in Coconut source)
    if TYPE_CHECKING:  #246 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((_coconut_match_to_2,)))  #246 (line in Coconut source)
        _coconut_match_set_name_other = _coconut.unmatched  #246 (line in Coconut source)
        _coconut_match_set_name_d = _coconut.unmatched  #246 (line in Coconut source)
        other = _coconut.unmatched  #246 (line in Coconut source)
        d = _coconut.unmatched  #246 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_to_2, _coconut.list) or _coconut.isinstance(_coconut_match_to_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_to_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_to_2) == 1):  #246 (line in Coconut source)
        _coconut_match_temp_4 = _coconut_match_to_2[0]  #246 (line in Coconut source)
        if _coconut.isinstance(_coconut_match_temp_4, PrivKeyEC if TYPE_CHECKING or _coconut_type(PrivKeyEC) is _coconut_type else _coconut_checkable(PrivKeyEC)):  #246 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, PrivKeyEC, 'PrivKeyEC', 2)  # type: _coconut_matched_fields  #246 (line in Coconut source)
            if _coconut_match_temp_5 is not None:  #246 (line in Coconut source)
                _coconut_match_set_name_other = _coconut_match_temp_5[0]  #246 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_5[1]  #246 (line in Coconut source)
                _coconut_match_check_2 = True  #246 (line in Coconut source)
            elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #246 (line in Coconut source)
                _coconut_match_check_2 = None  #246 (line in Coconut source)
                _coconut_match_left_out_2 = (_coconut_match_temp_4, PrivKeyEC, 'PrivKeyEC', 2, ())  #246 (line in Coconut source)
    if _coconut_match_check_2:  #246 (line in Coconut source)
        other = _coconut_match_set_name_other  #246 (line in Coconut source)
        d = _coconut_match_set_name_d  #246 (line in Coconut source)
    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_to_2, _coconut.list)) and _coconut.isinstance(_coconut_match_to_2, _coconut.str_like_types)):  #246 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'[PrivKeyEC(other, d)] = readKeyFileFromMemory(ec_private)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #246 (line in Coconut source)
    if not _coconut_match_check_2:  #246 (line in Coconut source)
        raise _coconut_MatchError('[PrivKeyEC(other, d)] = readKeyFileFromMemory(ec_private)', _coconut_match_to_2, (), not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_2)  #246 (line in Coconut source)

    assert name == other == SEC_p256r1()  #247 (line in Coconut source)
    curve = getCurveByName(name)  #248 (line in Coconut source)
    assert point == encodePoint(curve, generateQ(curve, d))  #249 (line in Coconut source)
    assert readKeyFileFromMemory(encrypted) == []  #250 (line in Coconut source)
    assert readKeyFileFromMemory(b"nothing") == []  #251 (line in Coconut source)
    assert (  #252 (line in Coconut source)
        readKeyFileFromMemory(rsa_public) == [] == readPubKeyFileFromMemory(rsa_private))  #253 (line in Coconut source)
    assert (  #255 (line in Coconut source)
        len(readKeyFileFromMemory(ec_private + rsa_private + encrypted + pkcs8_private))  #256 (line in Coconut source)
        == 3)  #257 (line in Coconut source)
    # one that was cut off, and one that isn't a key at all
    assert readKeyFileFromMemory(_pem("RSA PRIVATE KEY", "\nMIIBOgIBAAJBAOoo\n")) == []  #260 (line in Coconut source)
    assert readPubKeyFileFromMemory(_pem("PUBLIC KEY", "\nBQA=\n")) == []  #261 (line in Coconut source)



def test_shown():  #264 (line in Coconut source)
    assert show(pss_key).startswith(  #265 (line in Coconut source)
        "PrivateKey {private_pub = PublicKey {public_size = 128, public_n = ")  #266 (line in Coconut source)
    assert show(pss_key).endswith("private_qinv = <secret>}")  #268 (line in Coconut source)
    assert str(pss_key.private_d) not in repr(pss_key) + str(pss_key) + show(  #269 (line in Coconut source)
        KeyPair(pss_key))  #270 (line in Coconut source)
    assert show(unIO(generateBlinder(private_n(pss_key)))) == "Blinder <secret> <secret>"  #272 (line in Coconut source)
    assert toPublicKey(KeyPair(pss_key)) == pss_key.private_pub  #273 (line in Coconut source)
    assert toPrivateKey(KeyPair(pss_key)) is pss_key  #274 (line in Coconut source)



def test_generate():  #277 (line in Coconut source)
    public, private = unIO(generate(64, 0x10001))  #278 (line in Coconut source)
    assert public.public_n.bit_length() == 512  #279 (line in Coconut source)
    assert private.private_pub == public, TYPE_CHECKING or _coconut_assert_msg('private.private_pub == public', 'private.private_pub', private.private_pub, 'public', public)  #280 (line in Coconut source)
    signature = right(PKCS15.sign(nothing, Just(SHA256()), private, b"message"))  #281 (line in Coconut source)
    assert PKCS15.verify(Just(SHA256()), public, b"message", signature)  #282 (line in Coconut source)
    assert generateWith((3, 5), 1, 4) == nothing == generateWith((3, 5), 1, 1)  #283 (line in Coconut source)
    assert "e must be odd" in str(raised(lambda: generate(64, 4)))  #284 (line in Coconut source)



def test_mgf1():  #287 (line in Coconut source)
    assert mgf1(SHA1())(b"foo", 5).hex() == "1ac9075cd4"  #288 (line in Coconut source)
    assert mgf1(SHA256())(b"bar", 50).hex() == (  #289 (line in Coconut source)
        "382576a7841021cc28fc4c0948753fb8312090cea942ea4c4e735d10dc724b155f9f6069f289d61daca0cb814502ef04eae1")  #290 (line in Coconut source)


# PKCS #1 v1.5:



def test_pkcs15_openssl():  #297 (line in Coconut source)
    _coconut_match_to_3 = readKeyFileFromMemory(rsa_private)  #298 (line in Coconut source)
    _coconut_match_check_3 = False  #298 (line in Coconut source)
    if TYPE_CHECKING:  #298 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((_coconut_match_to_3,)))  #298 (line in Coconut source)
        _coconut_match_set_name_key = _coconut.unmatched  #298 (line in Coconut source)
        key = _coconut.unmatched  #298 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_match_to_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_to_3, _coconut.list) or _coconut.isinstance(_coconut_match_to_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_to_3, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_to_3) == 1):  #298 (line in Coconut source)
        _coconut_match_temp_6 = _coconut_match_to_3[0]  #298 (line in Coconut source)
        if _coconut.isinstance(_coconut_match_temp_6, PrivKeyRSA if TYPE_CHECKING or _coconut_type(PrivKeyRSA) is _coconut_type else _coconut_checkable(PrivKeyRSA)):  #298 (line in Coconut source)
            _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, PrivKeyRSA, 'PrivKeyRSA', 1)  # type: _coconut_matched_fields  #298 (line in Coconut source)
            if _coconut_match_temp_7 is not None:  #298 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_7[0]  #298 (line in Coconut source)
                _coconut_match_check_3 = True  #298 (line in Coconut source)
            elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #298 (line in Coconut source)
                _coconut_match_check_3 = None  #298 (line in Coconut source)
                _coconut_match_left_out_3 = (_coconut_match_temp_6, PrivKeyRSA, 'PrivKeyRSA', 1, ())  #298 (line in Coconut source)
    if _coconut_match_check_3:  #298 (line in Coconut source)
        key = _coconut_match_set_name_key  #298 (line in Coconut source)
    if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_to_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_to_3, _coconut.list)) and _coconut.isinstance(_coconut_match_to_3, _coconut.str_like_types)):  #298 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'[PrivKeyRSA(key)] = readKeyFileFromMemory(rsa_private)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #298 (line in Coconut source)
    if not _coconut_match_check_3:  #298 (line in Coconut source)
        raise _coconut_MatchError('[PrivKeyRSA(key)] = readKeyFileFromMemory(rsa_private)', _coconut_match_to_3, (), not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_3)  #298 (line in Coconut source)

    assert PKCS15.sign(nothing, Just(SHA256()), key, b"hello") == Right(  #299 (line in Coconut source)
        openssl_signature)  #300 (line in Coconut source)
    assert unIO(PKCS15.signSafer(Just(SHA256()), key, b"hello")) == Right(  #302 (line in Coconut source)
        openssl_signature)  #303 (line in Coconut source)
    # without the primes
    assert (  #306 (line in Coconut source)
        PKCS15.sign(  #307 (line in Coconut source)
            nothing,  #308 (line in Coconut source)
            Just(SHA256()),  #309 (line in Coconut source)
            PrivateKey(key.private_pub, key.private_d, 0, 0, 0, 0, 0),  #310 (line in Coconut source)
            b"hello")  #311 (line in Coconut source)
        == Right(openssl_signature))  #313 (line in Coconut source)
    # with a mistake in what the primes are used with
    assert (  #316 (line in Coconut source)
        PKCS15.sign(nothing, Just(SHA256()), key._replace(private_dP=5), b"hello")  #317 (line in Coconut source)
        == Right(openssl_signature))  #318 (line in Coconut source)
    assert PKCS15.verify(Just(SHA256()), key.private_pub, b"hello", openssl_signature)  #320 (line in Coconut source)
    assert not PKCS15.verify(  #321 (line in Coconut source)
        Just(SHA256()), key.private_pub, b"hell0", openssl_signature)  #322 (line in Coconut source)
    assert not PKCS15.verify(Just(SHA1()), key.private_pub, b"hello", openssl_signature)  #324 (line in Coconut source)



@pytest.mark.parametrize(  #327 (line in Coconut source)
    "alg", [MD5(), SHA1(), SHA256(), SHA384(), SHA512(), SHA3_256(), RIPEMD160()])  #328 (line in Coconut source)
def test_pkcs15_signatures(alg):  #330 (line in Coconut source)
    public, digest = pss_key.private_pub, hashWith(alg, b"message")  #331 (line in Coconut source)
    signature = right(PKCS15.sign(nothing, Just(alg), pss_key, b"message"))  #332 (line in Coconut source)
    info = PKCS15.hashDigestASN1(digest)  #333 (line in Coconut source)
    assert unIO(PKCS15.signSaferDigest(pss_key, digest)).x == signature  #334 (line in Coconut source)
    assert unIO(PKCS15.signSaferDigestInfo(pss_key, info)).x == signature  #335 (line in Coconut source)
    assert PKCS15.signDigest(nothing, pss_key, digest).x == signature  #336 (line in Coconut source)
    assert PKCS15.signDigestInfo(nothing, pss_key, info).x == signature  #337 (line in Coconut source)
    assert PKCS15.sign(nothing, nothing, pss_key, info).x == signature  #338 (line in Coconut source)
    assert PKCS15.verifyDigest(public, digest, signature)  #339 (line in Coconut source)
    assert PKCS15.verifyDigestInfo(public, info, signature)  #340 (line in Coconut source)
    assert PKCS15.verify(Just(alg), public, b"message", signature)  #341 (line in Coconut source)
    # the same number, modulo n
    more = int.from_bytes(signature, "big") + public.public_n  #343 (line in Coconut source)
    assert more >= 2**1024 or not PKCS15.verify(  #344 (line in Coconut source)
        Just(alg), public, b"message", more.to_bytes(128, "big"))  #345 (line in Coconut source)
    assert not PKCS15.verify(Just(alg), public, b"message", b"\0" + signature)  #347 (line in Coconut source)
    assert not PKCS15.verify(Just(alg), public, b"message", b"")  #348 (line in Coconut source)



def test_pkcs15_errors():  #351 (line in Coconut source)
    _coconut_match_to_4 = readKeyFileFromMemory(rsa_private)  #352 (line in Coconut source)
    _coconut_match_check_4 = False  #352 (line in Coconut source)
    if TYPE_CHECKING:  #352 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((_coconut_match_to_4,)))  #352 (line in Coconut source)
        _coconut_match_set_name_small = _coconut.unmatched  #352 (line in Coconut source)
        small = _coconut.unmatched  #352 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_match_to_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_to_4, _coconut.list) or _coconut.isinstance(_coconut_match_to_4, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_to_4, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_to_4) == 1):  #352 (line in Coconut source)
        _coconut_match_temp_8 = _coconut_match_to_4[0]  #352 (line in Coconut source)
        if _coconut.isinstance(_coconut_match_temp_8, PrivKeyRSA if TYPE_CHECKING or _coconut_type(PrivKeyRSA) is _coconut_type else _coconut_checkable(PrivKeyRSA)):  #352 (line in Coconut source)
            _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, PrivKeyRSA, 'PrivKeyRSA', 1)  # type: _coconut_matched_fields  #352 (line in Coconut source)
            if _coconut_match_temp_9 is not None:  #352 (line in Coconut source)
                _coconut_match_set_name_small = _coconut_match_temp_9[0]  #352 (line in Coconut source)
                _coconut_match_check_4 = True  #352 (line in Coconut source)
            elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #352 (line in Coconut source)
                _coconut_match_check_4 = None  #352 (line in Coconut source)
                _coconut_match_left_out_4 = (_coconut_match_temp_8, PrivKeyRSA, 'PrivKeyRSA', 1, ())  #352 (line in Coconut source)
    if _coconut_match_check_4:  #352 (line in Coconut source)
        small = _coconut_match_set_name_small  #352 (line in Coconut source)
    if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_to_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_to_4, _coconut.list)) and _coconut.isinstance(_coconut_match_to_4, _coconut.str_like_types)):  #352 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'[PrivKeyRSA(small)] = readKeyFileFromMemory(rsa_private)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #352 (line in Coconut source)
    if not _coconut_match_check_4:  #352 (line in Coconut source)
        raise _coconut_MatchError('[PrivKeyRSA(small)] = readKeyFileFromMemory(rsa_private)', _coconut_match_to_4, (), not TYPE_CHECKING and _coconut_match_check_4 is None and _coconut_match_left_out_4)  #352 (line in Coconut source)

    assert PKCS15.sign(nothing, Just(SHA512()), small, b"") == Left(SignatureTooLong())  #353 (line in Coconut source)
    assert ((_coconut.isinstance)(  #354 (line in Coconut source)
        raised(lambda: PKCS15.sign(nothing, Just(SHAKE128(128)), small, b"")),  #355 (line in Coconut source)
        TypeError))  #356 (line in Coconut source)
    assert unIO(PKCS15.encrypt(small.private_pub, bytes(54))) == Left(MessageTooLong())  #358 (line in Coconut source)
    assert unIO(PKCS15.decryptSafer(small, bytes(63))) == Left(MessageSizeIncorrect())  #359 (line in Coconut source)
    assert PKCS15.decrypt(nothing, small, b"\xff" * 64) == Left(MessageSizeIncorrect())  #360 (line in Coconut source)
    assert PKCS15.decrypt(nothing, small, bytes(63) + b"\5") == Left(  #361 (line in Coconut source)
        MessageNotRecognized())  #362 (line in Coconut source)



def test_pkcs15_encryption():  #366 (line in Coconut source)
    encrypted = right(unIO(PKCS15.encrypt(pss_key.private_pub, b"\0secret\0")))  #367 (line in Coconut source)
    assert encrypted != right(unIO(PKCS15.encrypt(pss_key.private_pub, b"\0secret\0")))  #368 (line in Coconut source)
    assert PKCS15.decrypt(nothing, pss_key, encrypted) == Right(b"\0secret\0")  #369 (line in Coconut source)
    assert unIO(PKCS15.decryptSafer(pss_key, encrypted)) == Right(b"\0secret\0")  #370 (line in Coconut source)
    assert unIO(PKCS15.decryptSafer(oaep_key, encrypted[1:] + b"\1")).__class__ is Left  #371 (line in Coconut source)



def test_unpad():  #374 (line in Coconut source)
    assert PKCS15.unpad(b"\0\2" + b"x" * 8 + b"\0" + b"m") == Right(b"m")  #375 (line in Coconut source)
    assert PKCS15.unpad(b"\0\2" + b"x" * 8 + b"\0") == Right(b"")  #376 (line in Coconut source)
    assert [PKCS15.unpad(b) for b in [b"\0\2" + b"x" * 7 + b"\0m", b"\0\1" + b"x" * 8 + b"\0m", b"\0\2" + b"x" * 9, b""]] == (  #377 (line in Coconut source)
        [Left(MessageNotRecognized()),] * 4)  #378 (line in Coconut source)


# PSS:



def test_pss_vector():  #385 (line in Coconut source)
    params = PSS.defaultPSSParamsSHA1  #386 (line in Coconut source)
    assert PSS.signWithSalt(pss_salt, nothing, params, pss_key, pss_message) == Right(  #387 (line in Coconut source)
        pss_signature)  #388 (line in Coconut source)
    assert PSS.verify(params, pss_key.private_pub, pss_message, pss_signature)  #390 (line in Coconut source)


# (a key's n of 8k + 1 bits is a special case, since what's signed then has a
# byte less)

@pytest.mark.parametrize("bits", [520, 521, 522, 527])  #395 (line in Coconut source)
def test_pss(bits):  #396 (line in Coconut source)
    params, message = PSS.defaultPSSParams(SHA1()), b"message"  #397 (line in Coconut source)
    _coconut_match_to_5 = generateWith(_primes(bits), (bits + 7) // 8, 0x10001)  #398 (line in Coconut source)
    _coconut_match_check_5 = False  #398 (line in Coconut source)
    if TYPE_CHECKING:  #398 (line in Coconut source)
        _coconut_match_set_name_public = _coconut.unmatched  #398 (line in Coconut source)
        _coconut_match_set_name_private = _coconut.unmatched  #398 (line in Coconut source)
        public = _coconut.unmatched  #398 (line in Coconut source)
        private = _coconut.unmatched  #398 (line in Coconut source)
    if _coconut.isinstance(_coconut_match_to_5, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #398 (line in Coconut source)
        _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_to_5, Just, 'Just', 1)  # type: _coconut_matched_fields  #398 (line in Coconut source)
        if _coconut_match_temp_10 is not None:  #398 (line in Coconut source)
            _coconut_match_temp_11 = _coconut_match_temp_10[0]  #398 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list) or _coconut.isinstance(_coconut_match_temp_11, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_11, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_11) == 2):  #398 (line in Coconut source)
                _coconut_match_set_name_public = _coconut_match_temp_11[0]  #398 (line in Coconut source)
                _coconut_match_set_name_private = _coconut_match_temp_11[1]  #398 (line in Coconut source)
                _coconut_match_check_5 = True  #398 (line in Coconut source)
        elif not TYPE_CHECKING and _coconut_match_temp_10 is None:  #398 (line in Coconut source)
            _coconut_match_check_5 = None  #398 (line in Coconut source)
            _coconut_match_left_out_5 = (_coconut_match_to_5, Just, 'Just', 1, ())  #398 (line in Coconut source)
    if _coconut_match_check_5:  #398 (line in Coconut source)
        public = _coconut_match_set_name_public  #398 (line in Coconut source)
        private = _coconut_match_set_name_private  #398 (line in Coconut source)
    if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_11, _coconut.str_like_types)):  #398 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'Just((public, private)) = generateWith(_primes(bits), (bits + 7) // 8, 0x10001)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #398 (line in Coconut source)
    if not _coconut_match_check_5:  #398 (line in Coconut source)
        raise _coconut_MatchError('Just((public, private)) = generateWith(_primes(bits), (bits + 7) // 8, 0x10001)', _coconut_match_to_5, (), not TYPE_CHECKING and _coconut_match_check_5 is None and _coconut_match_left_out_5)  #398 (line in Coconut source)

    signature = right(unIO(PSS.signSafer(params, private, message)))  #399 (line in Coconut source)
    assert public.public_n.bit_length() == bits  #400 (line in Coconut source)
    assert len(signature) == public.public_size  #401 (line in Coconut source)
    assert signature != right(unIO(PSS.sign(nothing, params, private, message)))  #402 (line in Coconut source)
    assert PSS.verify(params, public, message, signature)  #403 (line in Coconut source)
    assert PSS.verifyDigest(params, public, hashWith(SHA1(), message), signature)  #404 (line in Coconut source)
    assert not PSS.verify(params, public, b"massage", signature)  #405 (line in Coconut source)
    assert not PSS.verify(params._replace(pssSaltLength=19), public, message, signature)  #406 (line in Coconut source)
    assert not PSS.verify(  #407 (line in Coconut source)
        params._replace(pssTrailerField=0xcc), public, message, signature)  #408 (line in Coconut source)
    assert not PSS.verify(params, public, message, signature[:-1])  #410 (line in Coconut source)
    assert not any(  #411 (line in Coconut source)
        (PSS.verify(  #412 (line in Coconut source)
            params,  #413 (line in Coconut source)
            public,  #414 (line in Coconut source)
            message,  #415 (line in Coconut source)
            signature[:i] + bytes([signature[i] ^ 1,]) + signature[i + 1:])  #416 (line in Coconut source)
        for i in range(len(signature))))  #418 (line in Coconut source)



def _primes(bits: int) -> (_coconut.typing.Tuple[int, int]):  #422 (line in Coconut source)
    """Primes whose product has this many bits."""  #423 (line in Coconut source)
    return (  #424 (line in Coconut source)
        _next_prime(int(2**(bits - 1 - 256) * 1.2) | 1),  #425 (line in Coconut source)
        _next_prime(int(2**256 * 1.3) | 1))  #426 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_primes)  #422 (line in Coconut source)


@_coconut_tco  #430 (line in Coconut source)
def _next_prime(n: int) -> int:  #430 (line in Coconut source)
    while True:  #430 (line in Coconut source)
        if pow(2, n - 1, n) == 1:  #430 (line in Coconut source)
            return n  #430 (line in Coconut source)
        try:  #430 (line in Coconut source)
            _coconut_tre_check_0 = _next_prime is _coconut_recursive_func_0  #430 (line in Coconut source)
        except _coconut.NameError:  #430 (line in Coconut source)
            _coconut_tre_check_0 = False  #430 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #430 (line in Coconut source)
            (n,) = (n + 2,)  #430 (line in Coconut source)
            continue  #430 (line in Coconut source)
        else:  #430 (line in Coconut source)
            return _coconut_tail_call_of(_next_prime)(n + 2)  #430 (line in Coconut source)
        return None  #430 (line in Coconut source)


_coconut_recursive_func_0 = _next_prime  #430 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_next_prime)  #430 (line in Coconut source)


def test_pss_too_small():  #433 (line in Coconut source)
    _coconut_match_to_6 = readKeyFileFromMemory(rsa_private)  #434 (line in Coconut source)
    _coconut_match_check_6 = False  #434 (line in Coconut source)
    if TYPE_CHECKING:  #434 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((_coconut_match_to_6,)))  #434 (line in Coconut source)
        _coconut_match_set_name_small = _coconut.unmatched  #434 (line in Coconut source)
        small = _coconut.unmatched  #434 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_match_to_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_to_6, _coconut.list) or _coconut.isinstance(_coconut_match_to_6, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_to_6, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_to_6) == 1):  #434 (line in Coconut source)
        _coconut_match_temp_12 = _coconut_match_to_6[0]  #434 (line in Coconut source)
        if _coconut.isinstance(_coconut_match_temp_12, PrivKeyRSA if TYPE_CHECKING or _coconut_type(PrivKeyRSA) is _coconut_type else _coconut_checkable(PrivKeyRSA)):  #434 (line in Coconut source)
            _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, PrivKeyRSA, 'PrivKeyRSA', 1)  # type: _coconut_matched_fields  #434 (line in Coconut source)
            if _coconut_match_temp_13 is not None:  #434 (line in Coconut source)
                _coconut_match_set_name_small = _coconut_match_temp_13[0]  #434 (line in Coconut source)
                _coconut_match_check_6 = True  #434 (line in Coconut source)
            elif not TYPE_CHECKING and _coconut_match_temp_13 is None:  #434 (line in Coconut source)
                _coconut_match_check_6 = None  #434 (line in Coconut source)
                _coconut_match_left_out_6 = (_coconut_match_temp_12, PrivKeyRSA, 'PrivKeyRSA', 1, ())  #434 (line in Coconut source)
    if _coconut_match_check_6:  #434 (line in Coconut source)
        small = _coconut_match_set_name_small  #434 (line in Coconut source)
    if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_to_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_to_6, _coconut.list)) and _coconut.isinstance(_coconut_match_to_6, _coconut.str_like_types)):  #434 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'[PrivKeyRSA(small)] = readKeyFileFromMemory(rsa_private)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #434 (line in Coconut source)
    if not _coconut_match_check_6:  #434 (line in Coconut source)
        raise _coconut_MatchError('[PrivKeyRSA(small)] = readKeyFileFromMemory(rsa_private)', _coconut_match_to_6, (), not TYPE_CHECKING and _coconut_match_check_6 is None and _coconut_match_left_out_6)  #434 (line in Coconut source)

    assert unIO(PSS.signSafer(PSS.defaultPSSParams(SHA256()), small, b"")) == Left(  #435 (line in Coconut source)
        InvalidParameters())  #436 (line in Coconut source)
    assert not PSS.verify(  #438 (line in Coconut source)
        PSS.defaultPSSParams(SHA256()), small.private_pub, b"", bytes(64))  #439 (line in Coconut source)
    assert not PSS.verify(  #441 (line in Coconut source)
        PSS.defaultPSSParamsSHA1, PublicKey(1, 1, 65537), b"message", b"\0")  #442 (line in Coconut source)


# OAEP:



def test_oaep_vector():  #449 (line in Coconut source)
    params = OAEP.defaultOAEPParams(SHA1())  #450 (line in Coconut source)
    assert (  #451 (line in Coconut source)
        OAEP.encryptWithSeed(oaep_seed, params, oaep_key.private_pub, oaep_message)  #452 (line in Coconut source)
        == Right(oaep_encrypted))  #453 (line in Coconut source)
    assert OAEP.decrypt(nothing, params, oaep_key, oaep_encrypted) == Right(oaep_message)  #455 (line in Coconut source)



def test_oaep():  #458 (line in Coconut source)
    params, public = OAEP.defaultOAEPParams(SHA256()), pss_key.private_pub  #459 (line in Coconut source)
    labelled = params._replace(oaepLabel=Just(b"label"))  #460 (line in Coconut source)
    for_all = [b"", b"\0", b"\1\0\1", b"x" * (128 - 66)]  #461 (line in Coconut source)
    assert ([  #462 (line in Coconut source)
            unIO(  #464 (line in Coconut source)
                OAEP.encrypt(params, public, m).__bind__(  #465 (line in Coconut source)
                    lambda e: OAEP.decryptSafer(params, pss_key, right(e))))  #466 (line in Coconut source)
            for m in for_all]  #469 (line in Coconut source)
        == [Right(m) for m in for_all])  #471 (line in Coconut source)
    encrypted = right(unIO(OAEP.encrypt(labelled, public, b"m")))  #473 (line in Coconut source)
    assert unIO(OAEP.decryptSafer(labelled, pss_key, encrypted)) == Right(b"m")  #474 (line in Coconut source)
    assert unIO(OAEP.decryptSafer(params, pss_key, encrypted)) == Left(  #475 (line in Coconut source)
        MessageNotRecognized())  #476 (line in Coconut source)
    assert unIO(OAEP.decryptSafer(labelled, pss_key, encrypted[1:])) == Left(  #478 (line in Coconut source)
        MessageSizeIncorrect())  #479 (line in Coconut source)
    assert unIO(OAEP.encrypt(params, public, bytes(63))) == Left(MessageTooLong())  #481 (line in Coconut source)
    assert OAEP.encryptWithSeed(b"short", params, public, b"") == Left(  #482 (line in Coconut source)
        InvalidParameters())  #483 (line in Coconut source)
    assert private_size(pss_key) == 128  #485 (line in Coconut source)
