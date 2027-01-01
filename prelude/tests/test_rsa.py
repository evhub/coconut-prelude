#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x807c9d82

# Compiled with Coconut version 3.4.0-post_dev133
# This file was compiled from ../../prelude-source/tests/test_rsa.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Crypto.PubKey.RSA and Data.X509.Memory."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev133', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_unionable, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_lazy_list, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_chain, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotated, _coconut_lazy_annotated_method, _coconut_lazy_annotated_in, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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
from prelude.Crypto.PubKey.MaskGenFunction import mgf1  #21 (line in Coconut source)
from prelude.Crypto.PubKey.RSA import Error  #22 (line in Coconut source)
from prelude.Crypto.PubKey.RSA import InvalidParameters  #22 (line in Coconut source)
from prelude.Crypto.PubKey.RSA import MessageNotRecognized  #22 (line in Coconut source)
from prelude.Crypto.PubKey.RSA import MessageSizeIncorrect  #22 (line in Coconut source)
from prelude.Crypto.PubKey.RSA import MessageTooLong  #22 (line in Coconut source)
from prelude.Crypto.PubKey.RSA import PrivateKey  #22 (line in Coconut source)
from prelude.Crypto.PubKey.RSA import PublicKey  #22 (line in Coconut source)
from prelude.Crypto.PubKey.RSA import SignatureTooLong  #22 (line in Coconut source)
from prelude.Crypto.PubKey.RSA import generate  #22 (line in Coconut source)
from prelude.Crypto.PubKey.RSA import generateBlinder  #22 (line in Coconut source)
from prelude.Crypto.PubKey.RSA import generateWith  #22 (line in Coconut source)
from prelude.Crypto.PubKey.RSA.Types import KeyPair  #35 (line in Coconut source)
from prelude.Crypto.PubKey.RSA.Types import private_n  #35 (line in Coconut source)
from prelude.Crypto.PubKey.RSA.Types import private_size  #35 (line in Coconut source)
from prelude.Crypto.PubKey.RSA.Types import toPrivateKey  #35 (line in Coconut source)
from prelude.Crypto.PubKey.RSA.Types import toPublicKey  #35 (line in Coconut source)
import prelude.Crypto.PubKey.RSA.OAEP as OAEP  #42 (line in Coconut source)
import prelude.Crypto.PubKey.RSA.PKCS15 as PKCS15  #43 (line in Coconut source)
import prelude.Crypto.PubKey.RSA.PSS as PSS  #44 (line in Coconut source)
from prelude.Data.X509 import PrivKeyRSA  #45 (line in Coconut source)
from prelude.Data.X509 import PubKeyRSA  #45 (line in Coconut source)
from prelude.Data.X509 import PubKeyUnknown  #45 (line in Coconut source)
from prelude.Data.X509.Memory import readKeyFileFromMemory  #46 (line in Coconut source)
from prelude.Data.X509.Memory import readPubKeyFileFromMemory  #46 (line in Coconut source)
from prelude.tests.helpers import raised  #47 (line in Coconut source)


# The first key and signature of RSA's own PSS test vectors, and the first key
# and message of the ones for OAEP, which crypton's tests have too:


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #54 (line in Coconut source)

@_coconut_tco  #54 (line in Coconut source)
def right(result: Either[Error, _coconut_typevar_A_0]) -> _coconut_typevar_A_0:  #54 (line in Coconut source)
    @_coconut_tco  #54 (line in Coconut source)
    def _coconut_lambda_0(err: Error):  #55 (line in Coconut source)
        return _coconut_tail_call_of(error)(str(err))  #55 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None,  #54 (line in Coconut source)
        lambda: {"Error": lambda: Error})  #55 (line in Coconut source)



    return _coconut_tail_call_of(either)((_coconut_lambda_0)  #54 (line in Coconut source)
        , ident, result)  #55 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(right)  #54 (line in Coconut source)


@_coconut_tco  #59 (line in Coconut source)
def _hex(digits: str) -> bytes:  #59 (line in Coconut source)
    return _coconut_tail_call_of(bytes.fromhex)("".join(digits.split()))  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_hex)  #59 (line in Coconut source)


def _number(digits: str) -> int:  #62 (line in Coconut source)
    return int("".join(digits.split()), 16)  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_number)  #62 (line in Coconut source)


pss_key = PrivateKey(  #65 (line in Coconut source)
    PublicKey(128, _number("""
        a2ba40ee07e3b2bd2f02ce227f36a195024486e49c19cb41bbbdfbba98b22b0e577c2eea
        ffa20d883a76e65e394c69d4b3c05a1e8fadda27edb2a42bc000fe888b9b32c22d15add0
        cd76b3e7936e19955b220dd17d4ea904b1ec102b2e4de7751222aa99151024c7cb41cc5e
        a21d00eeb41f7c800834d2c6e06bce3bce7ea9a5
    """), 0x10001),  #71 (line in Coconut source)
    _number("""
        50e2c3e38d886110288dfc68a9533e7e12e27d2aa56d2cdb3fb6efa990bcff29e1d2987f
        b711962860e7391b1ce01ebadb9e812d2fbdfaf25df4ae26110a6d7a26f0b810f54875e1
        7dd5c9fb6d641761245b81e79f8c88f0e55a6dcd5f133abd35f8f4ec80adf1bf86277a58
        2894cb6ebcd2162f1c7534f1f4947b129151b71
    """),  #77 (line in Coconut source)
    _number("""
        d17f655bf27c8b16d35462c905cc04a26f37e2a67fa9c0ce0dced472394a0df743fe7f92
        9e378efdb368eddff453cf007af6d948e0ade757371f8a711e278f6b
    """),  #81 (line in Coconut source)
    _number("""
        c6d92b6fee7414d1358ce1546fb62987530b90bd15e0f14963a5e2635adb69347ec0c01b
        2ab1763fd8ac1a592fb22757463a982425bb97a3a437c5bf86d03f2f
    """),  #85 (line in Coconut source)
    _number("""
        9d0dbf83e5ce9e4b1754dcd5cd05bcb7b55f1508330ea49f14d4e889550f8256cb5f806d
        ff34b17ada44208853577d08e4262890acf752461cea05547601bc4f
    """),  #89 (line in Coconut source)
    _number("""
        1291a524c6b7c059e90e46dc83b2171eb3fa98818fd179b6c8bf6cecaa476303abf283fe
        05769cfc495788fe5b1ddfde9e884a3cd5e936b7e955ebf97eb563b1
    """),  #93 (line in Coconut source)
    _number("""
        a63f1da38b950c9ad1c67ce0d677ec2914cd7d40062df42a67eb198a176f9742aac7c5fe
        a14f2297662b84812c4defc49a8025ab4382286be4c03788dd01d69f
    """))  #97 (line in Coconut source)

pss_message = _hex("""
    859eef2fd78aca00308bdc471193bf55bf9d78db8f8a672b484634f3c9c26e6478ae10260fe0
    dd8c082e53a5293af2173cd50c6d5d354febf78b26021c25c02712e78cd4694c9f469777e451
    e7f8e9e04cd3739c6bbfedae487fb55644e9ca74ff77a53cb729802f6ed4a5ffa8ba159890fc
""")  #104 (line in Coconut source)

pss_salt = _hex("""
    e3b5d5d002c1bce50c2b65ef88a188d83bce7e61
""")  #108 (line in Coconut source)

pss_signature = _hex("""
    8daa627d3de7595d63056c7ec659e54406f10610128baae821c8b2a0f3936d54dc3bdce46689
    f6b7951bb18e840542769718d5715d210d85efbb596192032c42be4c29972c856275eb6d5a45
    f05f51876fc6743deddd28caec9bb30ea99e02c3488269604fe497f74ccd7c7fca1671897123
    cbd30def5d54a2b5536ad90a747e
""")  #115 (line in Coconut source)

oaep_key = PrivateKey(  #117 (line in Coconut source)
    PublicKey(128, _number("""
        bbf82f090682ce9c2338ac2b9da871f7368d07eed41043a440d6b6f07454f51fb8dfbaaf
        035c02ab61ea48ceeb6fcd4876ed520d60e1ec4619719d8a5b8b807fafb8e0a3dfc73772
        3ee6b4b7d93a2584ee6a649d060953748834b2454598394ee0aab12d7b61a51f527a9a41
        f6c1687fe2537298ca2a8f5946f8e5fd091dbdcb
    """), 0x11),  #123 (line in Coconut source)
    _number("""
        a5dafc5341faf289c4b988db30c1cdf83f31251e0668b42784813801579641b29410b3c7
        998d6bc465745e5c392669d6870da2c082a939e37fdcb82ec93edac97ff3ad5950accfbc
        111c76f1a9529444e56aaf68c56c092cd38dc3bef5d20a939926ed4f74a13eddfbe1a1ce
        cc4894af9428c2b7b8883fe4463a4bc85b1cb3c1
    """),  #129 (line in Coconut source)
    _number("""
        eecfae81b1b9b3c908810b10a1b5600199eb9f44aef4fda493b81a9e3d84f632124ef023
        6e5d1e3b7e28fae7aa040a2d5b252176459d1f397541ba2a58fb6599
    """),  #133 (line in Coconut source)
    _number("""
        c97fb1f027f453f6341233eaaad1d9353f6c42d08866b1d05a0f2035028b9d869840b416
        66b42e92ea0da3b43204b5cfce3352524d0416a5a441e700af461503
    """),  #137 (line in Coconut source)
    _number("""
        54494ca63eba0337e4e24023fcd69a5aeb07dddc0183a4d0ac9b54b051f2b13ed9490975
        eab77414ff59c1f7692e9a2e202b38fc910a474174adc93c1f67c981
    """),  #141 (line in Coconut source)
    _number("""
        471e0290ff0af0750351b7f878864ca961adbd3a8a7e991c5c0556a94c3146a7f9803f8f
        6f8ae342e931fd8ae47a220d1b99a495849807fe39f9245a9836da3d
    """),  #145 (line in Coconut source)
    _number("""
        b06c4fdabb6301198d265bdbae9423b380f271f73453885093077fcd39e2119fc9863215
        4f5883b167a967bf402b4e9e2e0f9656e698ea3666edfb25798039f7
    """))  #149 (line in Coconut source)

oaep_message = _hex("""
    d436e99569fd32a7c8a05bbc90d32c49
""")  #154 (line in Coconut source)

oaep_seed = _hex("""
    aafd12f659cae63489b479e5076ddec2f06cb58f
""")  #158 (line in Coconut source)

oaep_encrypted = _hex("""
    1253e04dc0a5397bb44a7ab87e9bf2a039a33d1e996fc82a94ccd30074c95df763722017069e
    5268da5d1c0b4f872cf653c11df82314a67968dfeae28def04bb6d84b1c31d654a1970e5783b
    d6eb96a024c2ca2f4a90fe9f2ef5c9c140e5bb48da9536ad8700c84fc9130adea74e558d51a7
    4ddf85d8b50de96838d6063e0955
""")  #165 (line in Coconut source)


# A key that's far too small to be a secret, from OpenSSL:


def _pem(name: str, body: str) -> bytes:  #171 (line in Coconut source)
    return (f"-----BEGIN {name}-----{body}-----END {name}-----\n".encode())  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pem)  #171 (line in Coconut source)


rsa_private = _pem("RSA PRIVATE KEY", """
    MIIBOgIBAAJBAOooetMxenSDLA2RrO3JyKt3CdRePwiGRu9xjrpjquLZHVXe0oCi
    UgZE3mEtwF1JKc+wc+Q9l+1La787d4hy9vsCAwEAAQJBALYO0SihYK90SW0nZYfg
    isheHmNi/6lWFZMX/LwIwBXs8nHAQ7TNj/9d4BLx3wNEZuTHxzdWuraCS6qTTHbc
    KDkCIQD4UE7q9u9A1ZTy5wNktr7VvJHW05hIHnKPCf8r1CeWfQIhAPFn/+cw3jmD
    dDEbNhwFN2Ar8ey5wqBz5E+g5fzOUiTXAiAXQKXzOMZ0wstc56cYskgyiaL6g/v5
    nOhLXrtHZmmCnQIgSlCYv8QUdSIZj9BvrNqSPIHqvNRGrPxgSX8frd6Z/QsCIFrh
    pGAzHicXQ6YhJyDKIYZt16xHWBuLLzAt9fSKsDrd
""")  #184 (line in Coconut source)

pkcs8_private = _pem("PRIVATE KEY", """
    MIIBVAIBADANBgkqhkiG9w0BAQEFAASCAT4wggE6AgEAAkEA6ih60zF6dIMsDZGs
    7cnIq3cJ1F4/CIZG73GOumOq4tkdVd7SgKJSBkTeYS3AXUkpz7Bz5D2X7Utrvzt3
    iHL2+wIDAQABAkEAtg7RKKFgr3RJbSdlh+CKyF4eY2L/qVYVkxf8vAjAFezyccBD
    tM2P/13gEvHfA0Rm5MfHN1a6toJLqpNMdtwoOQIhAPhQTur270DVlPLnA2S2vtW8
    kdbTmEgeco8J/yvUJ5Z9AiEA8Wf/5zDeOYN0MRs2HAU3YCvx7LnCoHPkT6Dl/M5S
    JNcCIBdApfM4xnTCy1znpxiySDKJovqD+/mc6Eteu0dmaYKdAiBKUJi/xBR1IhmP
    0G+s2pI8geq81Eas/GBJfx+t3pn9CwIgWuGkYDMeJxdDpiEnIMohhm3XrEdYG4sv
    MC319IqwOt0=
""")  #195 (line in Coconut source)

rsa_public = _pem("RSA PUBLIC KEY", """
    MEgCQQDqKHrTMXp0gywNkaztycirdwnUXj8IhkbvcY66Y6ri2R1V3tKAolIGRN5h
    LcBdSSnPsHPkPZftS2u/O3eIcvb7AgMBAAE=
""")  #200 (line in Coconut source)

any_public = _pem("PUBLIC KEY", """
    MFwwDQYJKoZIhvcNAQEBBQADSwAwSAJBAOooetMxenSDLA2RrO3JyKt3CdRePwiG
    Ru9xjrpjquLZHVXe0oCiUgZE3mEtwF1JKc+wc+Q9l+1La787d4hy9vsCAwEAAQ==
""")  #205 (line in Coconut source)

ec_public = _pem("PUBLIC KEY", """
    MFkwEwYHKoZIzj0CAQYIKoZIzj0DAQcDQgAExTfnl/sH1yyDimDKYNCC1hEcdoWN
    bGJ0v7vMAVGyTmMW5/PnNSCzN4C8Zao4IdV/jHzDfTma9/gjjAnZD8qokg==
""")  #210 (line in Coconut source)

ec_private = _pem("PRIVATE KEY", """
    MIGHAgEAMBMGByqGSM49AgEGCCqGSM49AwEHBG0wawIBAQQgY0M3w5xx6sGTxNIK
    ScKt53CwrKOO9JOLlFJRCLL1hxWhRANCAATFN+eX+wfXLIOKYMpg0ILWERx2hY1s
    YnS/u8wBUbJOYxbn8+c1ILM3gLxlqjgh1X+MfMN9OZr3+COMCdkPyqiS
""")  #216 (line in Coconut source)

encrypted = _pem(  #218 (line in Coconut source)
    "RSA PRIVATE KEY",  #219 (line in Coconut source)
    "\nProc-Type: 4,ENCRYPTED\nDEK-Info: AES-128-CBC,110A87BF\n\nAAAA\n")  #220 (line in Coconut source)

# (openssl dgst -sha256 -sign key.pem, of "hello")
openssl_signature = _base64.b64decode(  #224 (line in Coconut source)
    "6JawT9ulB2WB3XBuUQUBAOPtNe7zc79gERCZobHgTjsA6IXTpo0J/zJvIlto76HPL3OnPOfmbFbD72E8PHmGfA==")  #225 (line in Coconut source)


def test_pem():  #229 (line in Coconut source)
    _coconut_match_to_0 = readKeyFileFromMemory(rsa_private)  #230 (line in Coconut source)
    _coconut_match_check_0 = False  #230 (line in Coconut source)
    if TYPE_CHECKING:  #230 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((_coconut_match_to_0,)))  #230 (line in Coconut source)
        _coconut_match_set_name_key = _coconut_sentinel  #230 (line in Coconut source)
        key = _coconut_sentinel  #230 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_to_0) == 1):  #230 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_to_0[0]  #230 (line in Coconut source)
        if _coconut.isinstance(_coconut_match_temp_0, PrivKeyRSA):  #230 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, PrivKeyRSA, 'PrivKeyRSA', 1)  # type: _coconut_matched_fields  #230 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #230 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_1[0]  #230 (line in Coconut source)
                _coconut_match_check_0 = True  #230 (line in Coconut source)
            elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #230 (line in Coconut source)
                _coconut_match_check_0 = None  #230 (line in Coconut source)
                _coconut_match_left_out_0 = (_coconut_match_temp_0, PrivKeyRSA, 'PrivKeyRSA', 1, ())  #230 (line in Coconut source)
    if _coconut_match_check_0:  #230 (line in Coconut source)
        key = _coconut_match_set_name_key  #230 (line in Coconut source)
    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_match_to_0, _coconut.str_like_types)):  #230 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'[PrivKeyRSA(key)] = readKeyFileFromMemory(rsa_private)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #230 (line in Coconut source)
    if not _coconut_match_check_0:  #230 (line in Coconut source)
        raise _coconut_MatchError('[PrivKeyRSA(key)] = readKeyFileFromMemory(rsa_private)', _coconut_match_to_0, (), not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #230 (line in Coconut source)

    assert readKeyFileFromMemory(pkcs8_private) == [PrivKeyRSA(key),]  #231 (line in Coconut source)
    assert readPubKeyFileFromMemory(rsa_public) == [PubKeyRSA(key.private_pub),]  #232 (line in Coconut source)
    assert readPubKeyFileFromMemory(any_public) == [PubKeyRSA(key.private_pub),]  #233 (line in Coconut source)
    assert key.private_pub.public_size == 64, TYPE_CHECKING or _coconut_assert_msg('key.private_pub.public_size == 64', 'key.private_pub.public_size', key.private_pub.public_size)  #234 (line in Coconut source)
    assert key.private_p * key.private_q == private_n(key)  #235 (line in Coconut source)
    assert generateWith((key.private_p, key.private_q), 64, 0x10001) == Just(  #236 (line in Coconut source)
        (key.private_pub, key))  #237 (line in Coconut source)



def test_other_pem():  #241 (line in Coconut source)
    _coconut_match_to_1 = readPubKeyFileFromMemory(ec_public)  #242 (line in Coconut source)
    _coconut_match_check_1 = False  #242 (line in Coconut source)
    if TYPE_CHECKING:  #242 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((_coconut_match_to_1,)))  #242 (line in Coconut source)
        _coconut_match_set_name_oid = _coconut_sentinel  #242 (line in Coconut source)
        _coconut_match_set_name_bits = _coconut_sentinel  #242 (line in Coconut source)
        oid = _coconut_sentinel  #242 (line in Coconut source)
        bits = _coconut_sentinel  #242 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_match_to_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_to_1) == 1):  #242 (line in Coconut source)
        _coconut_match_temp_2 = _coconut_match_to_1[0]  #242 (line in Coconut source)
        if _coconut.isinstance(_coconut_match_temp_2, PubKeyUnknown):  #242 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, PubKeyUnknown, 'PubKeyUnknown', 2)  # type: _coconut_matched_fields  #242 (line in Coconut source)
            if _coconut_match_temp_3 is not None:  #242 (line in Coconut source)
                _coconut_match_set_name_oid = _coconut_match_temp_3[0]  #242 (line in Coconut source)
                _coconut_match_set_name_bits = _coconut_match_temp_3[1]  #242 (line in Coconut source)
                _coconut_match_check_1 = True  #242 (line in Coconut source)
            elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #242 (line in Coconut source)
                _coconut_match_check_1 = None  #242 (line in Coconut source)
                _coconut_match_left_out_1 = (_coconut_match_temp_2, PubKeyUnknown, 'PubKeyUnknown', 2, ())  #242 (line in Coconut source)
    if _coconut_match_check_1:  #242 (line in Coconut source)
        oid = _coconut_match_set_name_oid  #242 (line in Coconut source)
        bits = _coconut_match_set_name_bits  #242 (line in Coconut source)
    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_match_to_1, _coconut.str_like_types)):  #242 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'[PubKeyUnknown(oid, bits)] = readPubKeyFileFromMemory(ec_public)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #242 (line in Coconut source)
    if not _coconut_match_check_1:  #242 (line in Coconut source)
        raise _coconut_MatchError('[PubKeyUnknown(oid, bits)] = readPubKeyFileFromMemory(ec_public)', _coconut_match_to_1, (), not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #242 (line in Coconut source)

    assert (oid, len(bits)) == ((1, 2, 840, 10045, 2, 1), 65)  #243 (line in Coconut source)
    assert readKeyFileFromMemory(ec_private) == []  #244 (line in Coconut source)
    assert readKeyFileFromMemory(encrypted) == []  #245 (line in Coconut source)
    assert readKeyFileFromMemory(b"nothing") == []  #246 (line in Coconut source)
    assert (  #247 (line in Coconut source)
        readKeyFileFromMemory(rsa_public) == [] == readPubKeyFileFromMemory(rsa_private))  #248 (line in Coconut source)
    assert (  #250 (line in Coconut source)
        len(readKeyFileFromMemory(ec_private + rsa_private + encrypted + pkcs8_private))  #251 (line in Coconut source)
        == 2)  #252 (line in Coconut source)
    # one that was cut off, and one that isn't a key at all
    assert readKeyFileFromMemory(_pem("RSA PRIVATE KEY", "\nMIIBOgIBAAJBAOoo\n")) == []  #255 (line in Coconut source)
    assert readPubKeyFileFromMemory(_pem("PUBLIC KEY", "\nBQA=\n")) == []  #256 (line in Coconut source)



def test_shown():  #259 (line in Coconut source)
    assert show(pss_key).startswith(  #260 (line in Coconut source)
        "PrivateKey {private_pub = PublicKey {public_size = 128, public_n = ")  #261 (line in Coconut source)
    assert show(pss_key).endswith("private_qinv = <secret>}")  #263 (line in Coconut source)
    assert str(pss_key.private_d) not in repr(pss_key) + str(pss_key) + show(  #264 (line in Coconut source)
        KeyPair(pss_key))  #265 (line in Coconut source)
    assert show(unIO(generateBlinder(private_n(pss_key)))) == "Blinder <secret> <secret>"  #267 (line in Coconut source)
    assert toPublicKey(KeyPair(pss_key)) == pss_key.private_pub  #268 (line in Coconut source)
    assert toPrivateKey(KeyPair(pss_key)) is pss_key  #269 (line in Coconut source)



def test_generate():  #272 (line in Coconut source)
    public, private = unIO(generate(64, 0x10001))  #273 (line in Coconut source)
    assert public.public_n.bit_length() == 512  #274 (line in Coconut source)
    assert private.private_pub == public, TYPE_CHECKING or _coconut_assert_msg('private.private_pub == public', 'private.private_pub', private.private_pub, 'public', public)  #275 (line in Coconut source)
    signature = right(PKCS15.sign(nothing, Just(SHA256()), private, b"message"))  #276 (line in Coconut source)
    assert PKCS15.verify(Just(SHA256()), public, b"message", signature)  #277 (line in Coconut source)
    assert generateWith((3, 5), 1, 4) == nothing == generateWith((3, 5), 1, 1)  #278 (line in Coconut source)
    assert "e must be odd" in str(raised(lambda: generate(64, 4)))  #279 (line in Coconut source)



def test_mgf1():  #282 (line in Coconut source)
    assert mgf1(SHA1())(b"foo", 5).hex() == "1ac9075cd4"  #283 (line in Coconut source)
    assert mgf1(SHA256())(b"bar", 50).hex() == (  #284 (line in Coconut source)
        "382576a7841021cc28fc4c0948753fb8312090cea942ea4c4e735d10dc724b155f9f6069f289d61daca0cb814502ef04eae1")  #285 (line in Coconut source)


# PKCS #1 v1.5:



def test_pkcs15_openssl():  #292 (line in Coconut source)
    _coconut_match_to_2 = readKeyFileFromMemory(rsa_private)  #293 (line in Coconut source)
    _coconut_match_check_2 = False  #293 (line in Coconut source)
    if TYPE_CHECKING:  #293 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((_coconut_match_to_2,)))  #293 (line in Coconut source)
        _coconut_match_set_name_key = _coconut_sentinel  #293 (line in Coconut source)
        key = _coconut_sentinel  #293 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_to_2, _coconut.list) or _coconut.isinstance(_coconut_match_to_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_to_2) == 1):  #293 (line in Coconut source)
        _coconut_match_temp_4 = _coconut_match_to_2[0]  #293 (line in Coconut source)
        if _coconut.isinstance(_coconut_match_temp_4, PrivKeyRSA):  #293 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, PrivKeyRSA, 'PrivKeyRSA', 1)  # type: _coconut_matched_fields  #293 (line in Coconut source)
            if _coconut_match_temp_5 is not None:  #293 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_5[0]  #293 (line in Coconut source)
                _coconut_match_check_2 = True  #293 (line in Coconut source)
            elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #293 (line in Coconut source)
                _coconut_match_check_2 = None  #293 (line in Coconut source)
                _coconut_match_left_out_2 = (_coconut_match_temp_4, PrivKeyRSA, 'PrivKeyRSA', 1, ())  #293 (line in Coconut source)
    if _coconut_match_check_2:  #293 (line in Coconut source)
        key = _coconut_match_set_name_key  #293 (line in Coconut source)
    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_to_2, _coconut.list)) and _coconut.isinstance(_coconut_match_to_2, _coconut.str_like_types)):  #293 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'[PrivKeyRSA(key)] = readKeyFileFromMemory(rsa_private)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #293 (line in Coconut source)
    if not _coconut_match_check_2:  #293 (line in Coconut source)
        raise _coconut_MatchError('[PrivKeyRSA(key)] = readKeyFileFromMemory(rsa_private)', _coconut_match_to_2, (), not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_2)  #293 (line in Coconut source)

    assert PKCS15.sign(nothing, Just(SHA256()), key, b"hello") == Right(  #294 (line in Coconut source)
        openssl_signature)  #295 (line in Coconut source)
    assert unIO(PKCS15.signSafer(Just(SHA256()), key, b"hello")) == Right(  #297 (line in Coconut source)
        openssl_signature)  #298 (line in Coconut source)
    # without the primes
    assert (  #301 (line in Coconut source)
        PKCS15.sign(  #302 (line in Coconut source)
            nothing,  #303 (line in Coconut source)
            Just(SHA256()),  #304 (line in Coconut source)
            PrivateKey(key.private_pub, key.private_d, 0, 0, 0, 0, 0),  #305 (line in Coconut source)
            b"hello")  #306 (line in Coconut source)
        == Right(openssl_signature))  #308 (line in Coconut source)
    # with a mistake in what the primes are used with
    assert (  #311 (line in Coconut source)
        PKCS15.sign(nothing, Just(SHA256()), key._replace(private_dP=5), b"hello")  #312 (line in Coconut source)
        == Right(openssl_signature))  #313 (line in Coconut source)
    assert PKCS15.verify(Just(SHA256()), key.private_pub, b"hello", openssl_signature)  #315 (line in Coconut source)
    assert not PKCS15.verify(  #316 (line in Coconut source)
        Just(SHA256()), key.private_pub, b"hell0", openssl_signature)  #317 (line in Coconut source)
    assert not PKCS15.verify(Just(SHA1()), key.private_pub, b"hello", openssl_signature)  #319 (line in Coconut source)



@pytest.mark.parametrize(  #322 (line in Coconut source)
    "alg", [MD5(), SHA1(), SHA256(), SHA384(), SHA512(), SHA3_256(), RIPEMD160()])  #323 (line in Coconut source)
def test_pkcs15_signatures(alg):  #325 (line in Coconut source)
    public, digest = pss_key.private_pub, hashWith(alg, b"message")  #326 (line in Coconut source)
    signature = right(PKCS15.sign(nothing, Just(alg), pss_key, b"message"))  #327 (line in Coconut source)
    info = PKCS15.hashDigestASN1(digest)  #328 (line in Coconut source)
    assert unIO(PKCS15.signSaferDigest(pss_key, digest)).x == signature  #329 (line in Coconut source)
    assert unIO(PKCS15.signSaferDigestInfo(pss_key, info)).x == signature  #330 (line in Coconut source)
    assert PKCS15.signDigest(nothing, pss_key, digest).x == signature  #331 (line in Coconut source)
    assert PKCS15.signDigestInfo(nothing, pss_key, info).x == signature  #332 (line in Coconut source)
    assert PKCS15.sign(nothing, nothing, pss_key, info).x == signature  #333 (line in Coconut source)
    assert PKCS15.verifyDigest(public, digest, signature)  #334 (line in Coconut source)
    assert PKCS15.verifyDigestInfo(public, info, signature)  #335 (line in Coconut source)
    assert PKCS15.verify(Just(alg), public, b"message", signature)  #336 (line in Coconut source)
    # the same number, modulo n
    more = int.from_bytes(signature, "big") + public.public_n  #338 (line in Coconut source)
    assert more >= 2**1024 or not PKCS15.verify(  #339 (line in Coconut source)
        Just(alg), public, b"message", more.to_bytes(128, "big"))  #340 (line in Coconut source)
    assert not PKCS15.verify(Just(alg), public, b"message", b"\0" + signature)  #342 (line in Coconut source)
    assert not PKCS15.verify(Just(alg), public, b"message", b"")  #343 (line in Coconut source)



def test_pkcs15_errors():  #346 (line in Coconut source)
    _coconut_match_to_3 = readKeyFileFromMemory(rsa_private)  #347 (line in Coconut source)
    _coconut_match_check_3 = False  #347 (line in Coconut source)
    if TYPE_CHECKING:  #347 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((_coconut_match_to_3,)))  #347 (line in Coconut source)
        _coconut_match_set_name_small = _coconut_sentinel  #347 (line in Coconut source)
        small = _coconut_sentinel  #347 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_match_to_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_to_3, _coconut.list) or _coconut.isinstance(_coconut_match_to_3, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_to_3) == 1):  #347 (line in Coconut source)
        _coconut_match_temp_6 = _coconut_match_to_3[0]  #347 (line in Coconut source)
        if _coconut.isinstance(_coconut_match_temp_6, PrivKeyRSA):  #347 (line in Coconut source)
            _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, PrivKeyRSA, 'PrivKeyRSA', 1)  # type: _coconut_matched_fields  #347 (line in Coconut source)
            if _coconut_match_temp_7 is not None:  #347 (line in Coconut source)
                _coconut_match_set_name_small = _coconut_match_temp_7[0]  #347 (line in Coconut source)
                _coconut_match_check_3 = True  #347 (line in Coconut source)
            elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #347 (line in Coconut source)
                _coconut_match_check_3 = None  #347 (line in Coconut source)
                _coconut_match_left_out_3 = (_coconut_match_temp_6, PrivKeyRSA, 'PrivKeyRSA', 1, ())  #347 (line in Coconut source)
    if _coconut_match_check_3:  #347 (line in Coconut source)
        small = _coconut_match_set_name_small  #347 (line in Coconut source)
    if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_to_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_to_3, _coconut.list)) and _coconut.isinstance(_coconut_match_to_3, _coconut.str_like_types)):  #347 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'[PrivKeyRSA(small)] = readKeyFileFromMemory(rsa_private)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #347 (line in Coconut source)
    if not _coconut_match_check_3:  #347 (line in Coconut source)
        raise _coconut_MatchError('[PrivKeyRSA(small)] = readKeyFileFromMemory(rsa_private)', _coconut_match_to_3, (), not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_3)  #347 (line in Coconut source)

    assert PKCS15.sign(nothing, Just(SHA512()), small, b"") == Left(SignatureTooLong())  #348 (line in Coconut source)
    assert (  #349 (line in Coconut source)
        (isinstance)(  #351 (line in Coconut source)
        raised(lambda: PKCS15.sign(nothing, Just(SHAKE128(128)), small, b"")),  #350 (line in Coconut source)
        TypeError))  #351 (line in Coconut source)
    assert unIO(PKCS15.encrypt(small.private_pub, bytes(54))) == Left(MessageTooLong())  #353 (line in Coconut source)
    assert unIO(PKCS15.decryptSafer(small, bytes(63))) == Left(MessageSizeIncorrect())  #354 (line in Coconut source)
    assert PKCS15.decrypt(nothing, small, b"\xff" * 64) == Left(MessageSizeIncorrect())  #355 (line in Coconut source)
    assert PKCS15.decrypt(nothing, small, bytes(63) + b"\5") == Left(  #356 (line in Coconut source)
        MessageNotRecognized())  #357 (line in Coconut source)



def test_pkcs15_encryption():  #361 (line in Coconut source)
    encrypted = right(unIO(PKCS15.encrypt(pss_key.private_pub, b"\0secret\0")))  #362 (line in Coconut source)
    assert encrypted != right(unIO(PKCS15.encrypt(pss_key.private_pub, b"\0secret\0")))  #363 (line in Coconut source)
    assert PKCS15.decrypt(nothing, pss_key, encrypted) == Right(b"\0secret\0")  #364 (line in Coconut source)
    assert unIO(PKCS15.decryptSafer(pss_key, encrypted)) == Right(b"\0secret\0")  #365 (line in Coconut source)
    assert unIO(PKCS15.decryptSafer(oaep_key, encrypted[1:] + b"\1")).__class__ is Left  #366 (line in Coconut source)



def test_unpad():  #369 (line in Coconut source)
    assert PKCS15.unpad(b"\0\2" + b"x" * 8 + b"\0" + b"m") == Right(b"m")  #370 (line in Coconut source)
    assert PKCS15.unpad(b"\0\2" + b"x" * 8 + b"\0") == Right(b"")  #371 (line in Coconut source)
    assert [PKCS15.unpad(b) for b in [b"\0\2" + b"x" * 7 + b"\0m", b"\0\1" + b"x" * 8 + b"\0m", b"\0\2" + b"x" * 9, b""]] == (  #372 (line in Coconut source)
        [Left(MessageNotRecognized()),] * 4)  #373 (line in Coconut source)


# PSS:



def test_pss_vector():  #380 (line in Coconut source)
    params = PSS.defaultPSSParamsSHA1  #381 (line in Coconut source)
    assert PSS.signWithSalt(pss_salt, nothing, params, pss_key, pss_message) == Right(  #382 (line in Coconut source)
        pss_signature)  #383 (line in Coconut source)
    assert PSS.verify(params, pss_key.private_pub, pss_message, pss_signature)  #385 (line in Coconut source)


# (a key's n of 8k + 1 bits is a special case, since what's signed then has a
# byte less)

@pytest.mark.parametrize("bits", [520, 521, 522, 527])  #390 (line in Coconut source)
def test_pss(bits):  #391 (line in Coconut source)
    params, message = PSS.defaultPSSParams(SHA1()), b"message"  #392 (line in Coconut source)
    _coconut_match_to_4 = generateWith(_primes(bits), (bits + 7) // 8, 0x10001)  #393 (line in Coconut source)
    _coconut_match_check_4 = False  #393 (line in Coconut source)
    if TYPE_CHECKING:  #393 (line in Coconut source)
        _coconut_match_set_name_public = _coconut_sentinel  #393 (line in Coconut source)
        _coconut_match_set_name_private = _coconut_sentinel  #393 (line in Coconut source)
        public = _coconut_sentinel  #393 (line in Coconut source)
        private = _coconut_sentinel  #393 (line in Coconut source)
    if _coconut.isinstance(_coconut_match_to_4, Just):  #393 (line in Coconut source)
        _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_to_4, Just, 'Just', 1)  # type: _coconut_matched_fields  #393 (line in Coconut source)
        if _coconut_match_temp_8 is not None:  #393 (line in Coconut source)
            _coconut_match_temp_9 = _coconut_match_temp_8[0]  #393 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list) or _coconut.isinstance(_coconut_match_temp_9, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_9) == 2):  #393 (line in Coconut source)
                _coconut_match_set_name_public = _coconut_match_temp_9[0]  #393 (line in Coconut source)
                _coconut_match_set_name_private = _coconut_match_temp_9[1]  #393 (line in Coconut source)
                _coconut_match_check_4 = True  #393 (line in Coconut source)
        elif not TYPE_CHECKING and _coconut_match_temp_8 is None:  #393 (line in Coconut source)
            _coconut_match_check_4 = None  #393 (line in Coconut source)
            _coconut_match_left_out_4 = (_coconut_match_to_4, Just, 'Just', 1, ())  #393 (line in Coconut source)
    if _coconut_match_check_4:  #393 (line in Coconut source)
        public = _coconut_match_set_name_public  #393 (line in Coconut source)
        private = _coconut_match_set_name_private  #393 (line in Coconut source)
    if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_9, _coconut.str_like_types)):  #393 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'Just((public, private)) = generateWith(_primes(bits), (bits + 7) // 8, 0x10001)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #393 (line in Coconut source)
    if not _coconut_match_check_4:  #393 (line in Coconut source)
        raise _coconut_MatchError('Just((public, private)) = generateWith(_primes(bits), (bits + 7) // 8, 0x10001)', _coconut_match_to_4, (), not TYPE_CHECKING and _coconut_match_check_4 is None and _coconut_match_left_out_4)  #393 (line in Coconut source)

    signature = right(unIO(PSS.signSafer(params, private, message)))  #394 (line in Coconut source)
    assert public.public_n.bit_length() == bits  #395 (line in Coconut source)
    assert len(signature) == public.public_size  #396 (line in Coconut source)
    assert signature != right(unIO(PSS.sign(nothing, params, private, message)))  #397 (line in Coconut source)
    assert PSS.verify(params, public, message, signature)  #398 (line in Coconut source)
    assert PSS.verifyDigest(params, public, hashWith(SHA1(), message), signature)  #399 (line in Coconut source)
    assert not PSS.verify(params, public, b"massage", signature)  #400 (line in Coconut source)
    assert not PSS.verify(params._replace(pssSaltLength=19), public, message, signature)  #401 (line in Coconut source)
    assert not PSS.verify(  #402 (line in Coconut source)
        params._replace(pssTrailerField=0xcc), public, message, signature)  #403 (line in Coconut source)
    assert not PSS.verify(params, public, message, signature[:-1])  #405 (line in Coconut source)
    assert not any(  #406 (line in Coconut source)
        (PSS.verify(  #407 (line in Coconut source)
            params,  #408 (line in Coconut source)
            public,  #409 (line in Coconut source)
            message,  #410 (line in Coconut source)
            signature[:i] + bytes([signature[i] ^ 1,]) + signature[i + 1:])  #411 (line in Coconut source)
        for i in range(len(signature))))  #413 (line in Coconut source)



def _primes(bits: int) -> (_coconut.typing.Tuple[int, int]):  #417 (line in Coconut source)
    """Primes whose product has this many bits."""  #418 (line in Coconut source)
    return (  #419 (line in Coconut source)
        _next_prime(int(2**(bits - 1 - 256) * 1.2) | 1),  #420 (line in Coconut source)
        _next_prime(int(2**256 * 1.3) | 1))  #421 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_primes)  #417 (line in Coconut source)


@_coconut_tco  #425 (line in Coconut source)
def _next_prime(n: int) -> int:  #425 (line in Coconut source)
    while True:  #425 (line in Coconut source)
        if pow(2, n - 1, n) == 1:  #425 (line in Coconut source)
            return n  #425 (line in Coconut source)
        try:  #425 (line in Coconut source)
            _coconut_tre_check_0 = _next_prime is _coconut_recursive_func_0  #425 (line in Coconut source)
        except _coconut.NameError:  #425 (line in Coconut source)
            _coconut_tre_check_0 = False  #425 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #425 (line in Coconut source)
            (n,) = (n + 2,)  #425 (line in Coconut source)
            continue  #425 (line in Coconut source)
        else:  #425 (line in Coconut source)
            return _coconut_tail_call_of(_next_prime)(n + 2)  #425 (line in Coconut source)
        return None  #425 (line in Coconut source)


_coconut_recursive_func_0 = _next_prime  #425 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_next_prime)  #425 (line in Coconut source)


def test_pss_too_small():  #428 (line in Coconut source)
    _coconut_match_to_5 = readKeyFileFromMemory(rsa_private)  #429 (line in Coconut source)
    _coconut_match_check_5 = False  #429 (line in Coconut source)
    if TYPE_CHECKING:  #429 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((_coconut_match_to_5,)))  #429 (line in Coconut source)
        _coconut_match_set_name_small = _coconut_sentinel  #429 (line in Coconut source)
        small = _coconut_sentinel  #429 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_match_to_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_to_5, _coconut.list) or _coconut.isinstance(_coconut_match_to_5, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_to_5) == 1):  #429 (line in Coconut source)
        _coconut_match_temp_10 = _coconut_match_to_5[0]  #429 (line in Coconut source)
        if _coconut.isinstance(_coconut_match_temp_10, PrivKeyRSA):  #429 (line in Coconut source)
            _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, PrivKeyRSA, 'PrivKeyRSA', 1)  # type: _coconut_matched_fields  #429 (line in Coconut source)
            if _coconut_match_temp_11 is not None:  #429 (line in Coconut source)
                _coconut_match_set_name_small = _coconut_match_temp_11[0]  #429 (line in Coconut source)
                _coconut_match_check_5 = True  #429 (line in Coconut source)
            elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #429 (line in Coconut source)
                _coconut_match_check_5 = None  #429 (line in Coconut source)
                _coconut_match_left_out_5 = (_coconut_match_temp_10, PrivKeyRSA, 'PrivKeyRSA', 1, ())  #429 (line in Coconut source)
    if _coconut_match_check_5:  #429 (line in Coconut source)
        small = _coconut_match_set_name_small  #429 (line in Coconut source)
    if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_to_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_to_5, _coconut.list)) and _coconut.isinstance(_coconut_match_to_5, _coconut.str_like_types)):  #429 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'[PrivKeyRSA(small)] = readKeyFileFromMemory(rsa_private)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #429 (line in Coconut source)
    if not _coconut_match_check_5:  #429 (line in Coconut source)
        raise _coconut_MatchError('[PrivKeyRSA(small)] = readKeyFileFromMemory(rsa_private)', _coconut_match_to_5, (), not TYPE_CHECKING and _coconut_match_check_5 is None and _coconut_match_left_out_5)  #429 (line in Coconut source)

    assert unIO(PSS.signSafer(PSS.defaultPSSParams(SHA256()), small, b"")) == Left(  #430 (line in Coconut source)
        InvalidParameters())  #431 (line in Coconut source)
    assert not PSS.verify(  #433 (line in Coconut source)
        PSS.defaultPSSParams(SHA256()), small.private_pub, b"", bytes(64))  #434 (line in Coconut source)
    assert not PSS.verify(  #436 (line in Coconut source)
        PSS.defaultPSSParamsSHA1, PublicKey(1, 1, 65537), b"message", b"\0")  #437 (line in Coconut source)


# OAEP:



def test_oaep_vector():  #444 (line in Coconut source)
    params = OAEP.defaultOAEPParams(SHA1())  #445 (line in Coconut source)
    assert (  #446 (line in Coconut source)
        OAEP.encryptWithSeed(oaep_seed, params, oaep_key.private_pub, oaep_message)  #447 (line in Coconut source)
        == Right(oaep_encrypted))  #448 (line in Coconut source)
    assert OAEP.decrypt(nothing, params, oaep_key, oaep_encrypted) == Right(oaep_message)  #450 (line in Coconut source)



def test_oaep():  #453 (line in Coconut source)
    params, public = OAEP.defaultOAEPParams(SHA256()), pss_key.private_pub  #454 (line in Coconut source)
    labelled = params._replace(oaepLabel=Just(b"label"))  #455 (line in Coconut source)
    for_all = [b"", b"\0", b"\1\0\1", b"x" * (128 - 66)]  #456 (line in Coconut source)
    assert ([  #457 (line in Coconut source)
            unIO(  #459 (line in Coconut source)
                OAEP.encrypt(params, public, m).__bind__(  #460 (line in Coconut source)
                    lambda e: OAEP.decryptSafer(params, pss_key, right(e))))  #461 (line in Coconut source)
            for m in for_all]  #464 (line in Coconut source)
        == [Right(m) for m in for_all])  #466 (line in Coconut source)
    encrypted = right(unIO(OAEP.encrypt(labelled, public, b"m")))  #468 (line in Coconut source)
    assert unIO(OAEP.decryptSafer(labelled, pss_key, encrypted)) == Right(b"m")  #469 (line in Coconut source)
    assert unIO(OAEP.decryptSafer(params, pss_key, encrypted)) == Left(  #470 (line in Coconut source)
        MessageNotRecognized())  #471 (line in Coconut source)
    assert unIO(OAEP.decryptSafer(labelled, pss_key, encrypted[1:])) == Left(  #473 (line in Coconut source)
        MessageSizeIncorrect())  #474 (line in Coconut source)
    assert unIO(OAEP.encrypt(params, public, bytes(63))) == Left(MessageTooLong())  #476 (line in Coconut source)
    assert OAEP.encryptWithSeed(b"short", params, public, b"") == Left(  #477 (line in Coconut source)
        InvalidParameters())  #478 (line in Coconut source)
    assert private_size(pss_key) == 128  #480 (line in Coconut source)
