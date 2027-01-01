#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x328837e2

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../../prelude-source/Crypto/JOSE/JWA/JWK.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Crypto.JOSE.JWA.JWK (the jose package): the numbers that each kind of key is
made from, which sign and verify use.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.classes import bind  #8 (line in Coconut source)
from prelude.base.classes import liftIO  #8 (line in Coconut source)
from prelude.base.classes import pure  #8 (line in Coconut source)
from prelude.base.deriving import Bounded  #9 (line in Coconut source)
from prelude.base.deriving import deriving  #9 (line in Coconut source)
from prelude.base.deriving import Enum  #9 (line in Coconut source)
from prelude.base.deriving import Ord  #9 (line in Coconut source)
from prelude.base.deriving import Read  #9 (line in Coconut source)
from prelude.base.do_notation import do  #10 (line in Coconut source)
from prelude.base.io import IO  #11 (line in Coconut source)
from prelude.base.show import show  #12 (line in Coconut source)
from prelude.base.types import Either  #13 (line in Coconut source)
from prelude.base.types import Just  #13 (line in Coconut source)
from prelude.base.types import Left  #13 (line in Coconut source)
from prelude.base.types import Maybe  #13 (line in Coconut source)
from prelude.base.types import maybe  #13 (line in Coconut source)
from prelude.base.types import Nothing  #13 (line in Coconut source)
from prelude.base.types import nothing  #13 (line in Coconut source)
from prelude.base.types import Right  #13 (line in Coconut source)
from prelude.Crypto.Error import CryptoFailable  #14 (line in Coconut source)
from prelude.Crypto.Error import CryptoFailed  #14 (line in Coconut source)
from prelude.Crypto.Error import CryptoPassed  #14 (line in Coconut source)
from prelude.Crypto.Error import onCryptoFailure  #14 (line in Coconut source)
from prelude.Crypto.Hash.Algorithms import HashAlgorithm  #20 (line in Coconut source)
from prelude.Crypto.Hash.Algorithms import hashDigestSize  #20 (line in Coconut source)
from prelude.Crypto.Hash.Algorithms import SHA256  #20 (line in Coconut source)
from prelude.Crypto.Hash.Algorithms import SHA384  #20 (line in Coconut source)
from prelude.Crypto.Hash.Algorithms import SHA512  #20 (line in Coconut source)
from prelude.Crypto.JOSE.Error import AlgorithmMismatch  #27 (line in Coconut source)
from prelude.Crypto.JOSE.Error import Error  #27 (line in Coconut source)
from prelude.Crypto.JOSE.Error import failing  #27 (line in Coconut source)
from prelude.Crypto.JOSE.Error import fromCryptoFailable  #27 (line in Coconut source)
from prelude.Crypto.JOSE.Error import hoistEither  #27 (line in Coconut source)
from prelude.Crypto.JOSE.Error import JOSE  #27 (line in Coconut source)
from prelude.Crypto.JOSE.Error import KeyMismatch  #27 (line in Coconut source)
from prelude.Crypto.JOSE.Error import KeySizeTooSmall  #27 (line in Coconut source)
from prelude.Crypto.JOSE.Error import OtherPrimesNotSupported  #27 (line in Coconut source)
from prelude.Crypto.JOSE.Error import RSAError  #27 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Crypto.JOSE.JWA.JWS")  # NOQA (every algorithm is signed with)  #39 (line in Coconut source)
from prelude.Crypto.JOSE.JWA.JWS import *  # NOQA (every algorithm is signed with)  #39 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (every algorithm is signed with)  #39 (line in Coconut source)
from prelude.Crypto.JOSE.Types import base64url  #40 (line in Coconut source)
from prelude.Crypto.JOSE.Types import integer  #40 (line in Coconut source)
from prelude.Crypto.JOSE.Types import integerText  #40 (line in Coconut source)
from prelude.Crypto.JOSE.Types import octets  #40 (line in Coconut source)
from prelude.Crypto.JOSE.Types import sizedInteger  #40 (line in Coconut source)
from prelude.Crypto.JOSE.Types import sizedIntegerText  #40 (line in Coconut source)
from prelude.Crypto.MAC.HMAC import hmac  #48 (line in Coconut source)
import prelude.Crypto.PubKey.Curve448 as _Curve448  #49 (line in Coconut source)
import prelude.Crypto.PubKey.Curve25519 as _Curve25519  #50 (line in Coconut source)
import prelude.Crypto.PubKey.ECC.ECDSA as _ECDSA  #51 (line in Coconut source)
from prelude.Crypto.PubKey.ECC.Prim import decodePoint  #52 (line in Coconut source)
from prelude.Crypto.PubKey.ECC.Prim import isPointValid  #52 (line in Coconut source)
from prelude.Crypto.PubKey.ECC.Prim import pointBaseMul  #52 (line in Coconut source)
import prelude.Crypto.PubKey.ECC.Generate as _Generate  #53 (line in Coconut source)
import prelude.Crypto.PubKey.ECC.Types as _ECC  #54 (line in Coconut source)
import prelude.Crypto.PubKey.Ed448 as _Ed448  #55 (line in Coconut source)
import prelude.Crypto.PubKey.Ed25519 as _Ed25519  #56 (line in Coconut source)
import prelude.Crypto.PubKey.RSA as _RSA  #57 (line in Coconut source)
import prelude.Crypto.PubKey.RSA.PKCS15 as _PKCS15  #58 (line in Coconut source)
import prelude.Crypto.PubKey.RSA.PSS as _PSS  #59 (line in Coconut source)
import prelude.Crypto.PubKey.RSA.Types as _RSATypes  #60 (line in Coconut source)
from prelude.Crypto.Random import getRandomBytes  #61 (line in Coconut source)
import prelude.Data.Aeson as _A  #62 (line in Coconut source)
from prelude.Data.ByteArray import constEq  #63 (line in Coconut source)
from prelude.Data.ByteArray import ScrubbedBytes  #63 (line in Coconut source)


# Elliptic curves:


@deriving(Ord, Read, Enum, Bounded)  #69 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('Crv'))  #70 (line in Coconut source)
class _coconut_union_Crv(_coconut.union_base):  #70 (line in Coconut source)
    """
    data Crv = P_256 | P_384 | P_521 | Secp256k1
    """  #73 (line in Coconut source)
    __slots__ = ()  #70 (line in Coconut source)
    if TYPE_CHECKING:  #70 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[P_256], _coconut.typing.Type[P_384], _coconut.typing.Type[P_521], _coconut.typing.Type[Secp256k1]], ...]]'  #70 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Crv]]'  #70 (line in Coconut source)
    else:  #70 (line in Coconut source)
        _coconut_union_variants = ('P_256', 'P_384', 'P_521', 'Secp256k1')  #70 (line in Coconut source)

    @_coconut_tco  #80 (line in Coconut source)
    def __toJSON__(self: Crv) -> _A.Value:  # pyright: ignore[reportGeneralTypeIssues]  #80 (line in Coconut source)
        return _coconut_tail_call_of(_A.String)(_CRV_NAMES[type(self)])  #80 (line in Coconut source)


    @staticmethod  #82 (line in Coconut source)
    @_coconut_tco  #83 (line in Coconut source)
    def __parseJSON__(v: _A.Value) -> Either[str, Crv]:  #83 (line in Coconut source)
        return _coconut_tail_call_of(_A.withText)("Crv", _crv, v)  #84 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #70 (line in Coconut source)
class P_256(_coconut_union_Crv, _coconut.collections.namedtuple("P_256", ()), _coconut.union_variant):  #74 (line in Coconut source)
    __slots__ = ()  #74 (line in Coconut source)
    _coconut_is_data = True  #74 (line in Coconut source)
    __match_args__ = ()  #74 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #74 (line in Coconut source)
    def __eq__(self, other):  #74 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #74 (line in Coconut source)
    def __hash__(self):  #74 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #74 (line in Coconut source)
    if not TYPE_CHECKING:  #74 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #74 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #74 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #74 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #74 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #74 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #74 (line in Coconut source)

class P_384(_coconut_union_Crv, _coconut.collections.namedtuple("P_384", ()), _coconut.union_variant):  #75 (line in Coconut source)
    __slots__ = ()  #75 (line in Coconut source)
    _coconut_is_data = True  #75 (line in Coconut source)
    __match_args__ = ()  #75 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #75 (line in Coconut source)
    def __eq__(self, other):  #75 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #75 (line in Coconut source)
    def __hash__(self):  #75 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #75 (line in Coconut source)
    if not TYPE_CHECKING:  #75 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #75 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #75 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #75 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #75 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #75 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #75 (line in Coconut source)

class P_521(_coconut_union_Crv, _coconut.collections.namedtuple("P_521", ()), _coconut.union_variant):  #76 (line in Coconut source)
    __slots__ = ()  #76 (line in Coconut source)
    _coconut_is_data = True  #76 (line in Coconut source)
    __match_args__ = ()  #76 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #76 (line in Coconut source)
    def __eq__(self, other):  #76 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #76 (line in Coconut source)
    def __hash__(self):  #76 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #76 (line in Coconut source)
    if not TYPE_CHECKING:  #76 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #76 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #76 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #76 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #76 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #76 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #76 (line in Coconut source)

class Secp256k1(_coconut_union_Crv, _coconut.collections.namedtuple("Secp256k1", ()), _coconut.union_variant):  #77 (line in Coconut source)
    __slots__ = ()  #77 (line in Coconut source)
    _coconut_is_data = True  #77 (line in Coconut source)
    __match_args__ = ()  #77 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #77 (line in Coconut source)
    def __eq__(self, other):  #77 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #77 (line in Coconut source)
    def __hash__(self):  #77 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #77 (line in Coconut source)
    if not TYPE_CHECKING:  #77 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #77 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #77 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #77 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #77 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #77 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #77 (line in Coconut source)


if TYPE_CHECKING:  #70 (line in Coconut source)
    Crv: _coconut.typing.TypeAlias = P_256 | P_384 | P_521 | Secp256k1  #70 (line in Coconut source)
else:  #70 (line in Coconut source)
    _coconut_union_Crv.__union_variants__ = (P_256, P_384, P_521, Secp256k1)  #70 (line in Coconut source)
    _coconut_union_Crv.__union__ = _coconut_union_Crv  #70 (line in Coconut source)
    Crv = _coconut_union_Crv  #70 (line in Coconut source)

_CRV_NAMES = {  #87 (line in Coconut source)
    P_256: "P-256", P_384: "P-384", P_521: "P-521", Secp256k1: "secp256k1"}  #88 (line in Coconut source)


@_coconut_tco  #92 (line in Coconut source)
def _crv(name: str) -> Either[str, Crv]:  #92 (line in Coconut source)
    found = [crv() for crv, other in _CRV_NAMES.items() if name == other]  #93 (line in Coconut source)
    if found:  #94 (line in Coconut source)
        return _coconut_tail_call_of(Right)(found[0])  #94 (line in Coconut source)
    return _coconut_tail_call_of(Left)(f"unrecognised value: {name}")  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_crv)  #92 (line in Coconut source)


if TYPE_CHECKING:  #97 (line in Coconut source)
    @_coconut_tco  #97 (line in Coconut source)
    def _curve_name(crv: Crv) -> _ECC.CurveName:  #97 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #97 (line in Coconut source)
            if _coconut.isinstance(crv, P_256) or _coconut.isinstance(crv, P_384) or _coconut.isinstance(crv, P_521) or _coconut.isinstance(crv, Secp256k1):  #97 (line in Coconut source)
                pass  #97 (line in Coconut source)
            else:  #97 (line in Coconut source)
                _coconut.match_must_be_total(crv)  #97 (line in Coconut source)
        if _coconut.isinstance(crv, P_256):  #99 (line in Coconut source)
            return _ECC.SEC_p256r1()  #99 (line in Coconut source)
        if _coconut.isinstance(crv, P_384):  #100 (line in Coconut source)
            return _ECC.SEC_p384r1()  #100 (line in Coconut source)
        if _coconut.isinstance(crv, P_521):  #101 (line in Coconut source)
            return _ECC.SEC_p521r1()  #101 (line in Coconut source)
        if _coconut.isinstance(crv, Secp256k1):  #102 (line in Coconut source)
            return _ECC.SEC_p256k1()  #102 (line in Coconut source)


        raise _coconut.NotImplementedError  #97 (line in Coconut source)
else:  #97 (line in Coconut source)
    @_coconut_tco  #97 (line in Coconut source)
    @_coconut_match_params('1 crv', {"crv": 'Crv', "return": '_ECC.CurveName'})  #97 (line in Coconut source)
    def _curve_name(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #97 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #97 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #97 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #97 (line in Coconut source)
        if not _coconut_match_check_0:  #99 (line in Coconut source)
            if _coconut_match_args_len == 1:  #99 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #99 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, P_256 if TYPE_CHECKING or _coconut_type(P_256) is _coconut_type else _coconut_checkable(P_256)):  #99 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_match_temp_0, P_256, 'P_256', 0)  #99 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #99 (line in Coconut source)
                        if not _coconut_match_kwargs:  #99 (line in Coconut source)
                            _coconut_match_check_0 = True  #99 (line in Coconut source)
            if _coconut_match_check_0:  #99 (line in Coconut source)

                return _coconut_tail_call_of(_ECC.SEC_p256r1)()  #99 (line in Coconut source)

        if not _coconut_match_check_0:  #100 (line in Coconut source)
            if _coconut_match_args_len == 1:  #100 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #100 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, P_384 if TYPE_CHECKING or _coconut_type(P_384) is _coconut_type else _coconut_checkable(P_384)):  #100 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_match_temp_2, P_384, 'P_384', 0)  #100 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #100 (line in Coconut source)
                        if not _coconut_match_kwargs:  #100 (line in Coconut source)
                            _coconut_match_check_0 = True  #100 (line in Coconut source)
            if _coconut_match_check_0:  #100 (line in Coconut source)

                return _coconut_tail_call_of(_ECC.SEC_p384r1)()  #100 (line in Coconut source)

        if not _coconut_match_check_0:  #101 (line in Coconut source)
            if _coconut_match_args_len == 1:  #101 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #101 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, P_521 if TYPE_CHECKING or _coconut_type(P_521) is _coconut_type else _coconut_checkable(P_521)):  #101 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_data_fields(_coconut_match_temp_4, P_521, 'P_521', 0)  #101 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #101 (line in Coconut source)
                        if not _coconut_match_kwargs:  #101 (line in Coconut source)
                            _coconut_match_check_0 = True  #101 (line in Coconut source)
            if _coconut_match_check_0:  #101 (line in Coconut source)

                return _coconut_tail_call_of(_ECC.SEC_p521r1)()  #101 (line in Coconut source)

        if not _coconut_match_check_0:  #102 (line in Coconut source)
            if _coconut_match_args_len == 1:  #102 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #102 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Secp256k1 if TYPE_CHECKING or _coconut_type(Secp256k1) is _coconut_type else _coconut_checkable(Secp256k1)):  #102 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_data_fields(_coconut_match_temp_6, Secp256k1, 'Secp256k1', 0)  #102 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #102 (line in Coconut source)
                        if not _coconut_match_kwargs:  #102 (line in Coconut source)
                            _coconut_match_check_0 = True  #102 (line in Coconut source)
            if _coconut_match_check_0:  #102 (line in Coconut source)

                return _coconut_tail_call_of(_ECC.SEC_p256k1)()  #102 (line in Coconut source)



        if _coconut_match_check_0 is False:  #97 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _curve_name', _coconut_match_args, _coconut_match_kwargs)  #97 (line in Coconut source)




@_coconut_tco  #105 (line in Coconut source)
def curve(crv: Crv) -> _ECC.Curve:  #105 (line in Coconut source)
    """curve :: Crv -> Curve"""  #106 (line in Coconut source)
    return _coconut_tail_call_of(_ECC.getCurveByName)(_curve_name(crv))  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(curve)  #105 (line in Coconut source)


def _coordinate_bytes(crv: Crv) -> int:  #110 (line in Coconut source)
    return (_ECC.curveSizeBits(curve(crv)) + 7) // 8  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coordinate_bytes)  #110 (line in Coconut source)


class ECKeyParameters(_coconut.NamedTuple("ECKeyParameters", [("ecCrv", 'Crv'), ("ecX", 'int'), ("ecY", 'int'), ("ecD", 'Maybe[int]')])):  #113 (line in Coconut source)
    """
    data ECKeyParameters
    -- a point, and the secret number that it was made from, if that's known
    """  #117 (line in Coconut source)

    __slots__ = ()  #113 (line in Coconut source)
    _coconut_is_data = True  #113 (line in Coconut source)
    __match_args__ = ('ecCrv', 'ecX', 'ecY', 'ecD')  #113 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #113 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #113 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #113 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #113 (line in Coconut source)
    def __eq__(self, other):  #113 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #113 (line in Coconut source)
    def __hash__(self):  #113 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #113 (line in Coconut source)
    if not TYPE_CHECKING:  #113 (line in Coconut source)
        ecCrv: Crv  #113 (line in Coconut source)
        ecX: int  #113 (line in Coconut source)
        ecY: int  #113 (line in Coconut source)
        ecD: Maybe[int]  #113 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #113 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #113 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #113 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #113 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ecCrv, ecX, ecY, ecD,) = _coconut.data_field_getters(4)  #113 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #113 (line in Coconut source)
    def __new__(cls, ecCrv: Crv, ecX: int, ecY: int, ecD: Maybe[int]=nothing):  #113 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (ecCrv, ecX, ecY, ecD))  #113 (line in Coconut source)
    if not TYPE_CHECKING:  #113 (line in Coconut source)
        _coconut_data_defaults = {3: __new__.__defaults__[0]}  #113 (line in Coconut source)
        _field_defaults = {"ecD": __new__.__defaults__[0]}  #113 (line in Coconut source)

    def __show__(self) -> str:  #119 (line in Coconut source)
        return (f"ECKeyParameters {show(self.ecCrv)} {self.ecX} {self.ecY} {_hidden(self.ecD)}")  #120 (line in Coconut source)


    @_coconut_tco  #123 (line in Coconut source)
    def __repr__(self) -> str:  #123 (line in Coconut source)
        return _coconut_tail_call_of(self.__show__)()  #123 (line in Coconut source)


    @_coconut_tco  #125 (line in Coconut source)
    def __asPublicKey__(self) -> Maybe[ECKeyParameters]:  #125 (line in Coconut source)
        return _coconut_tail_call_of(Just)(self._replace(ecD=nothing))  #126 (line in Coconut source)


    @_coconut_tco  #128 (line in Coconut source)
    def __toJSON__(self) -> _A.Value:  #128 (line in Coconut source)
        _coconut_where_size_0 = _coordinate_bytes(self.ecCrv)  #135 (line in Coconut source)

        return _coconut_tail_call_of(_A.object)([  #128 (line in Coconut source)
            ("kty", "EC"),  #129 (line in Coconut source)
            ("crv", self.ecCrv),  #130 (line in Coconut source)
            ("x", sizedIntegerText(_coconut_where_size_0, self.ecX)),  #131 (line in Coconut source)
            ("y", sizedIntegerText(_coconut_where_size_0, self.ecY)),  #132 (line in Coconut source)
            *_optional("d", self.ecD.__fmap__(_coconut_partial(sizedIntegerText, _coconut_where_size_0)))])  #133 (line in Coconut source)


    @staticmethod  #137 (line in Coconut source)
    @_coconut_tco  #138 (line in Coconut source)
    def __parseJSON__(v: _A.Value) -> Either[str, ECKeyParameters]:  #138 (line in Coconut source)
        return _coconut_tail_call_of(_A.withObject)("EC", _ec, v)  #139 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ecCrv', 'ecX', 'ecY', 'ecD'))  #139 (line in Coconut source)

def _hidden(secret: Maybe) -> str:  #142 (line in Coconut source)
    return "Nothing" if secret == nothing else "(Just <secret>)"  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_hidden)  #142 (line in Coconut source)


@_coconut_tco  #145 (line in Coconut source)
def _optional(name: str, x: Maybe[str]) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]:  #145 (line in Coconut source)
    return _coconut_tail_call_of(maybe)([], lambda s: [(name, s),], x)  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_optional)  #145 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #149 (line in Coconut source)

@_coconut_tco  #154 (line in Coconut source)
def _required(  #149 (line in Coconut source)
    o: T.Mapping[str, _A.Value],  #150 (line in Coconut source)
    name: str,  #151 (line in Coconut source)
    parser: _coconut.typing.Callable[[_A.Value], Either[str, _coconut_typevar_A_0]]  #152 (line in Coconut source)
    ) -> Either[str, _coconut_typevar_A_0]:  #153 (line in Coconut source)
    if name in o:  #154 (line in Coconut source)
        return _coconut_tail_call_of(parser)(o[name])  #154 (line in Coconut source)
    return _coconut_tail_call_of(Left)(f'key "{name}" not found')  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_required)  #149 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #157 (line in Coconut source)

@_coconut_tco  #162 (line in Coconut source)
def _maybe(  #157 (line in Coconut source)
    o: T.Mapping[str, _A.Value],  #158 (line in Coconut source)
    name: str,  #159 (line in Coconut source)
    parser: _coconut.typing.Callable[[_A.Value], Either[str, _coconut_typevar_A_1]]  #160 (line in Coconut source)
    ) -> Either[str, Maybe[_coconut_typevar_A_1]]:  #161 (line in Coconut source)
    if name not in o or o[name] == _A.Null():  #164 (line in Coconut source)
        return _coconut_tail_call_of(Right)(nothing)  #163 (line in Coconut source)
    return _coconut_tail_call_of(parser(o[name]).__fmap__)(Just)  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_maybe)  #157 (line in Coconut source)


@_coconut_tco  #169 (line in Coconut source)
def _of_type(o: T.Mapping[str, _A.Value], kty: str) -> Either[str, str]:  #169 (line in Coconut source)
    if o.get("kty") == _A.String(kty):  #170 (line in Coconut source)
        return _coconut_tail_call_of(Right)(kty)  #170 (line in Coconut source)
    return _coconut_tail_call_of(Left)(f"not a key of type {kty}")  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_of_type)  #169 (line in Coconut source)


@do  #173 (line in Coconut source)
@_coconut_lazy_annotated  #174 (line in Coconut source)
async def _ec(o: T.Mapping[str, _A.Value]) -> Either[str, ECKeyParameters]:  #174 (line in Coconut source)
    await _of_type(o, "EC")  #175 (line in Coconut source)
    crv = await _required(o, "crv", _coconut_partial(_A.parseJSON, Crv))  #176 (line in Coconut source)
    size = _coordinate_bytes(crv)  #177 (line in Coconut source)
    x = await _required(o, "x", _coconut_partial(sizedInteger, size))  #178 (line in Coconut source)
    y = await _required(o, "y", _coconut_partial(sizedInteger, size))  #179 (line in Coconut source)
    d = await _maybe(o, "d", _coconut_partial(sizedInteger, size))  #180 (line in Coconut source)
    return (  #181 (line in Coconut source)
        Right(ECKeyParameters(crv, x, y, d))  #182 (line in Coconut source)
        if isPointValid(curve(crv), _ECC.Point(x, y))  #183 (line in Coconut source)
        else Left("point is not on specified curve"))  #184 (line in Coconut source)



@_coconut_tco  #188 (line in Coconut source)
def point(key: ECKeyParameters) -> _ECC.AnyPoint:  #188 (line in Coconut source)
    """point :: ECKeyParameters -> Point"""  #189 (line in Coconut source)
    return _coconut_tail_call_of(_ECC.Point)(key.ecX, key.ecY)  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(point)  #188 (line in Coconut source)


@_coconut_tco  #193 (line in Coconut source)
def ecPrivateKey(key: ECKeyParameters) -> Either[Error, int]:  #193 (line in Coconut source)
    """ecPrivateKey :: (MonadError e m, AsError e) => ECKeyParameters -> m Integer"""  #194 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(Left(KeyMismatch("Not an EC private key")), Right, key.ecD)  #195 (line in Coconut source)


# RSA:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ecPrivateKey)  #193 (line in Coconut source)


class RSAPrivateKeyOthElem(_coconut.NamedTuple("RSAPrivateKeyOthElem", [("rOth", 'int'), ("dOth", 'int'), ("tOth", 'int')])):  #201 (line in Coconut source)
    """
    data RSAPrivateKeyOthElem = RSAPrivateKeyOthElem {rOth, dOth, tOth :: Base64Integer}
    """  #204 (line in Coconut source)

    __slots__ = ()  #201 (line in Coconut source)
    _coconut_is_data = True  #201 (line in Coconut source)
    __match_args__ = ('rOth', 'dOth', 'tOth')  #201 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #201 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #201 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #201 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #201 (line in Coconut source)
    def __eq__(self, other):  #201 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #201 (line in Coconut source)
    def __hash__(self):  #201 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #201 (line in Coconut source)
    if not TYPE_CHECKING:  #201 (line in Coconut source)
        rOth: int  #201 (line in Coconut source)
        dOth: int  #201 (line in Coconut source)
        tOth: int  #201 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #201 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #201 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #201 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #201 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rOth, dOth, tOth,) = _coconut.data_field_getters(3)  #201 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #201 (line in Coconut source)

    def __show__(self) -> str:  #206 (line in Coconut source)
        return "RSAPrivateKeyOthElem <secret>"  #206 (line in Coconut source)


    @_coconut_tco  #208 (line in Coconut source)
    def __repr__(self) -> str:  #208 (line in Coconut source)
        return _coconut_tail_call_of(self.__show__)()  #208 (line in Coconut source)


    @_coconut_tco  #210 (line in Coconut source)
    def __toJSON__(self) -> _A.Value:  #210 (line in Coconut source)
        return _coconut_tail_call_of(_A.object)([  #210 (line in Coconut source)
            ("r", integerText(self.rOth)),  #211 (line in Coconut source)
            ("d", integerText(self.dOth)),  #212 (line in Coconut source)
            ("t", integerText(self.tOth))])  #213 (line in Coconut source)


    @staticmethod  #216 (line in Coconut source)
    @_coconut_tco  #217 (line in Coconut source)
    def __parseJSON__(v: _A.Value) -> Either[str, RSAPrivateKeyOthElem]:  #217 (line in Coconut source)
        return _coconut_tail_call_of(_A.withObject)("oth", _other_prime, v)  #218 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('rOth', 'dOth', 'tOth'))  #218 (line in Coconut source)

@do  #221 (line in Coconut source)
@_coconut_lazy_annotated  #222 (line in Coconut source)
async def _other_prime(o: T.Mapping[str, _A.Value]) -> Either[str, RSAPrivateKeyOthElem]:  #222 (line in Coconut source)
    r = await _required(o, "r", integer)  #223 (line in Coconut source)
    d = await _required(o, "d", integer)  #224 (line in Coconut source)
    t = await _required(o, "t", integer)  #225 (line in Coconut source)
    return Right(RSAPrivateKeyOthElem(r, d, t))  #226 (line in Coconut source)



class RSAPrivateKeyOptionalParameters(_coconut.NamedTuple("RSAPrivateKeyOptionalParameters", [("rsaP", 'int'), ("rsaQ", 'int'), ("rsaDp", 'int'), ("rsaDq", 'int'), ("rsaQi", 'int'), ("rsaOth", 'Maybe[_coconut.typing.Sequence[RSAPrivateKeyOthElem]]')])):  #229 (line in Coconut source)
    """
    data RSAPrivateKeyOptionalParameters = RSAPrivateKeyOptionalParameters {rsaP, rsaQ, rsaDp, rsaDq, rsaQi :: Base64Integer, rsaOth :: Maybe (NonEmpty RSAPrivateKeyOthElem)}
    -- the primes, and what's made from them, which make using the key quicker
    """  #240 (line in Coconut source)

    __slots__ = ()  #229 (line in Coconut source)
    _coconut_is_data = True  #229 (line in Coconut source)
    __match_args__ = ('rsaP', 'rsaQ', 'rsaDp', 'rsaDq', 'rsaQi', 'rsaOth')  #229 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #229 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #229 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #229 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #229 (line in Coconut source)
    def __eq__(self, other):  #229 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #229 (line in Coconut source)
    def __hash__(self):  #229 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #229 (line in Coconut source)
    if not TYPE_CHECKING:  #229 (line in Coconut source)
        rsaP: int  #229 (line in Coconut source)
        rsaQ: int  #229 (line in Coconut source)
        rsaDp: int  #229 (line in Coconut source)
        rsaDq: int  #229 (line in Coconut source)
        rsaQi: int  #229 (line in Coconut source)
        rsaOth: Maybe[_coconut.typing.Sequence[RSAPrivateKeyOthElem]]  #229 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #229 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #229 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #229 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #229 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rsaP, rsaQ, rsaDp, rsaDq, rsaQi, rsaOth,) = _coconut.data_field_getters(6)  #229 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #229 (line in Coconut source)
    def __new__(cls,  #229 (line in Coconut source)
        rsaP: int,  #230 (line in Coconut source)
        rsaQ: int,  #231 (line in Coconut source)
        rsaDp: int,  #232 (line in Coconut source)
        rsaDq: int,  #233 (line in Coconut source)
        rsaQi: int,  #234 (line in Coconut source)
        rsaOth: Maybe[_coconut.typing.Sequence[RSAPrivateKeyOthElem]]=nothing):  #235 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (rsaP, rsaQ, rsaDp, rsaDq, rsaQi, rsaOth))  #229 (line in Coconut source)
    if not TYPE_CHECKING:  #229 (line in Coconut source)
        _coconut_data_defaults = {5: __new__.__defaults__[0]}  #229 (line in Coconut source)
        _field_defaults = {"rsaOth": __new__.__defaults__[0]}  #229 (line in Coconut source)

    def __show__(self) -> str:  #242 (line in Coconut source)
        return "RSAPrivateKeyOptionalParameters <secret>"  #242 (line in Coconut source)


    @_coconut_tco  #244 (line in Coconut source)
    def __repr__(self) -> str:  #244 (line in Coconut source)
        return _coconut_tail_call_of(self.__show__)()  #244 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('rsaP', 'rsaQ', 'rsaDp', 'rsaDq', 'rsaQi', 'rsaOth'))  #244 (line in Coconut source)

class RSAPrivateKeyParameters(_coconut.NamedTuple("RSAPrivateKeyParameters", [("rsaD", 'int'), ("rsaOptionalParameters", 'Maybe[RSAPrivateKeyOptionalParameters]')])):  #247 (line in Coconut source)
    """
    data RSAPrivateKeyParameters = RSAPrivateKeyParameters {rsaD :: Base64Integer, rsaOptionalParameters :: Maybe RSAPrivateKeyOptionalParameters}
    """  #253 (line in Coconut source)

    __slots__ = ()  #247 (line in Coconut source)
    _coconut_is_data = True  #247 (line in Coconut source)
    __match_args__ = ('rsaD', 'rsaOptionalParameters')  #247 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #247 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #247 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #247 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #247 (line in Coconut source)
    def __eq__(self, other):  #247 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #247 (line in Coconut source)
    def __hash__(self):  #247 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #247 (line in Coconut source)
    if not TYPE_CHECKING:  #247 (line in Coconut source)
        rsaD: int  #247 (line in Coconut source)
        rsaOptionalParameters: Maybe[RSAPrivateKeyOptionalParameters]  #247 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #247 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #247 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #247 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #247 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rsaD, rsaOptionalParameters,) = _coconut.data_field_getters(2)  #247 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #247 (line in Coconut source)
    def __new__(cls,  #247 (line in Coconut source)
        rsaD: int,  #248 (line in Coconut source)
        rsaOptionalParameters: Maybe[RSAPrivateKeyOptionalParameters]=nothing):  #249 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (rsaD, rsaOptionalParameters))  #247 (line in Coconut source)
    if not TYPE_CHECKING:  #247 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #247 (line in Coconut source)
        _field_defaults = {"rsaOptionalParameters": __new__.__defaults__[0]}  #247 (line in Coconut source)

    def __show__(self) -> str:  #255 (line in Coconut source)
        return "RSAPrivateKeyParameters <secret>"  #255 (line in Coconut source)


    @_coconut_tco  #257 (line in Coconut source)
    def __repr__(self) -> str:  #257 (line in Coconut source)
        return _coconut_tail_call_of(self.__show__)()  #257 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('rsaD', 'rsaOptionalParameters'))  #257 (line in Coconut source)

_PRIMES = ("p", "q", "dp", "dq", "qi")  #260 (line in Coconut source)


def _primes(optional: RSAPrivateKeyOptionalParameters) -> _coconut.typing.Sequence[int]:  #263 (line in Coconut source)
    """p, q, dP, dQ, and qInv"""  #264 (line in Coconut source)
    _coconut_type_expr_0 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[int]  #265 (line in Coconut source)
    return T.cast(_coconut.Annotated['_coconut.typing.Sequence[int]', _coconut_type_expr_0], tuple(optional)[:5])  #265 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_primes)  #263 (line in Coconut source)


if TYPE_CHECKING:  #268 (line in Coconut source)
    def _private_pairs(private: RSAPrivateKeyParameters) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[str, T.Any])]:  #268 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #268 (line in Coconut source)
            if _coconut.isinstance(private, RSAPrivateKeyParameters):  #268 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = private[1]  #268 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #268 (line in Coconut source)
                    pass  #268 (line in Coconut source)
                else:  #268 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #268 (line in Coconut source)
            else:  #268 (line in Coconut source)
                _coconut.match_must_be_total(private)  #268 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #270 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #271 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #270 (line in Coconut source)
        if _coconut.isinstance(private, RSAPrivateKeyParameters) and _coconut.is_instance(private.rsaOptionalParameters, _coconut_case_instance_0) and _coconut.bool():  #270 (line in Coconut source)
            _coconut_case_d_0 = private.rsaD  #270 (line in Coconut source)
            return [("d", integerText(_coconut_case_d_0)),]  #270 (line in Coconut source)
        if _coconut.isinstance(private, RSAPrivateKeyParameters) and _coconut.isinstance(private.rsaOptionalParameters, Just) and _coconut.bool():  #271 (line in Coconut source)
            _coconut_case_d_1 = private.rsaD  #271 (line in Coconut source)
            optional = _coconut.data_fields_tuple(_coconut.fields_of(Just)(private.rsaOptionalParameters))[0]  #271 (line in Coconut source)
            return [("d", integerText(_coconut_case_d_1)),  #272 (line in Coconut source)
                *zip(_PRIMES, map(integerText, _primes(optional))),  #273 (line in Coconut source)
                *maybe([], lambda oth: [("oth", oth),], optional.rsaOth)]  #274 (line in Coconut source)


        raise _coconut.NotImplementedError  #268 (line in Coconut source)
else:  #268 (line in Coconut source)
    @_coconut_match_params('1 private', {"private": 'RSAPrivateKeyParameters', "return": '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, T.Any])]'})  #268 (line in Coconut source)
    def _private_pairs(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #268 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #268 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #268 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #268 (line in Coconut source)
        if not _coconut_match_check_1:  #270 (line in Coconut source)
            if not TYPE_CHECKING:  #270 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], RSAPrivateKeyParameters if TYPE_CHECKING or _coconut_type(RSAPrivateKeyParameters) is _coconut_type else _coconut_checkable(RSAPrivateKeyParameters))) if _coconut_match_args_len == 1 else False  #270 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #270 (line in Coconut source)
                if _coconut_match_args_len == 1:  #270 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0]  #270 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_8, RSAPrivateKeyParameters if TYPE_CHECKING or _coconut_type(RSAPrivateKeyParameters) is _coconut_type else _coconut_checkable(RSAPrivateKeyParameters))):  #270 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is RSAPrivateKeyParameters and _coconut.len(_coconut_match_temp_8) == 2 else _coconut_match_data_fields(_coconut_match_temp_8, RSAPrivateKeyParameters, 'RSAPrivateKeyParameters', 2)  #270 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #270 (line in Coconut source)
                            _coconut_match_set_name_d = _coconut_match_temp_9[0]  #270 (line in Coconut source)
                            _coconut_match_temp_10 = _coconut_match_temp_9[1]  #270 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_10, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #270 (line in Coconut source)
                                _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #270 (line in Coconut source)
                                if _coconut_match_temp_11 is not None:  #270 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #270 (line in Coconut source)
                                        _coconut_match_check_1 = True  #270 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #270 (line in Coconut source)
                                    _coconut_match_check_1 = None  #270 (line in Coconut source)
                                    _coconut_match_left_out_0 = (_coconut_match_temp_10, Nothing, 'Nothing', 0, ())  #270 (line in Coconut source)
                if _coconut_match_check_1:  #270 (line in Coconut source)
                    d = _coconut_match_set_name_d  #270 (line in Coconut source)

                    return [("d", integerText(d)),]  #270 (line in Coconut source)

        if not _coconut_match_check_1:  #271 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #271 (line in Coconut source)
                if _coconut_match_args_len == 1:  #271 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0]  #271 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_12, RSAPrivateKeyParameters if TYPE_CHECKING or _coconut_type(RSAPrivateKeyParameters) is _coconut_type else _coconut_checkable(RSAPrivateKeyParameters))):  #271 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is RSAPrivateKeyParameters and _coconut.len(_coconut_match_temp_12) == 2 else _coconut_match_data_fields(_coconut_match_temp_12, RSAPrivateKeyParameters, 'RSAPrivateKeyParameters', 2)  #271 (line in Coconut source)
                        if _coconut_match_temp_13 is not None:  #271 (line in Coconut source)
                            _coconut_match_set_name_d = _coconut_match_temp_13[0]  #271 (line in Coconut source)
                            _coconut_match_temp_14 = _coconut_match_temp_13[1]  #271 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_14, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #271 (line in Coconut source)
                                _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, Just, 'Just', 1)  # type: _coconut_matched_fields  #271 (line in Coconut source)
                                if _coconut_match_temp_15 is not None:  #271 (line in Coconut source)
                                    _coconut_match_set_name_optional = _coconut_match_temp_15[0]  #271 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #271 (line in Coconut source)
                                        _coconut_match_check_1 = True  #271 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_15 is None:  #271 (line in Coconut source)
                                    _coconut_match_check_1 = None  #271 (line in Coconut source)
                                    _coconut_match_left_out_0 = (_coconut_match_temp_14, Just, 'Just', 1, ())  #271 (line in Coconut source)
                if _coconut_match_check_1:  #271 (line in Coconut source)
                    d = _coconut_match_set_name_d  #271 (line in Coconut source)
                    optional = _coconut_match_set_name_optional  #271 (line in Coconut source)

                    return [("d", integerText(d)),  #272 (line in Coconut source)
                        *zip(_PRIMES, map(integerText, _primes(optional))),  #273 (line in Coconut source)
                        *maybe([], lambda oth: [("oth", oth),], optional.rsaOth)]  #274 (line in Coconut source)



        if not _coconut_match_check_1:  #268 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _private_pairs', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_0)  #268 (line in Coconut source)




class RSAKeyParameters(_coconut.NamedTuple("RSAKeyParameters", [("rsaN", 'int'), ("rsaE", 'int'), ("rsaPrivateKeyParameters", 'Maybe[RSAPrivateKeyParameters]')])):  #278 (line in Coconut source)
    """
    data RSAKeyParameters
    """  #285 (line in Coconut source)

    __slots__ = ()  #278 (line in Coconut source)
    _coconut_is_data = True  #278 (line in Coconut source)
    __match_args__ = ('rsaN', 'rsaE', 'rsaPrivateKeyParameters')  #278 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #278 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #278 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #278 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #278 (line in Coconut source)
    def __eq__(self, other):  #278 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #278 (line in Coconut source)
    def __hash__(self):  #278 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #278 (line in Coconut source)
    if not TYPE_CHECKING:  #278 (line in Coconut source)
        rsaN: int  #278 (line in Coconut source)
        rsaE: int  #278 (line in Coconut source)
        rsaPrivateKeyParameters: Maybe[RSAPrivateKeyParameters]  #278 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #278 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #278 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #278 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #278 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #278 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rsaN, rsaE, rsaPrivateKeyParameters,) = _coconut.data_field_getters(3)  #278 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #278 (line in Coconut source)
    def __new__(cls,  #278 (line in Coconut source)
        rsaN: int,  #279 (line in Coconut source)
        rsaE: int,  #280 (line in Coconut source)
        rsaPrivateKeyParameters: Maybe[RSAPrivateKeyParameters]=nothing):  #281 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (rsaN, rsaE, rsaPrivateKeyParameters))  #278 (line in Coconut source)
    if not TYPE_CHECKING:  #278 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0]}  #278 (line in Coconut source)
        _field_defaults = {"rsaPrivateKeyParameters": __new__.__defaults__[0]}  #278 (line in Coconut source)

    @_coconut_tco  #287 (line in Coconut source)
    def __asPublicKey__(self) -> Maybe[RSAKeyParameters]:  #287 (line in Coconut source)
        return _coconut_tail_call_of(Just)(self._replace(rsaPrivateKeyParameters=nothing))  #288 (line in Coconut source)


    @_coconut_tco  #290 (line in Coconut source)
    def __toJSON__(self) -> _A.Value:  #290 (line in Coconut source)
        return _coconut_tail_call_of(_A.object)([  #290 (line in Coconut source)
            ("kty", "RSA"),  #291 (line in Coconut source)
            ("n", integerText(self.rsaN)),  #292 (line in Coconut source)
            ("e", integerText(self.rsaE)),  #293 (line in Coconut source)
            *maybe([], _private_pairs, self.rsaPrivateKeyParameters)])  #294 (line in Coconut source)


    @staticmethod  #297 (line in Coconut source)
    @_coconut_tco  #298 (line in Coconut source)
    def __parseJSON__(v: _A.Value) -> Either[str, RSAKeyParameters]:  #298 (line in Coconut source)
        return _coconut_tail_call_of(_A.withObject)("RSA", _rsa, v)  #299 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('rsaN', 'rsaE', 'rsaPrivateKeyParameters'))  #299 (line in Coconut source)

@do  #302 (line in Coconut source)
@_coconut_lazy_annotated  #303 (line in Coconut source)
async def _rsa(o: T.Mapping[str, _A.Value]) -> Either[str, RSAKeyParameters]:  #303 (line in Coconut source)
    await _of_type(o, "RSA")  #304 (line in Coconut source)
    n = await _required(o, "n", integer)  #305 (line in Coconut source)
    e = await _required(o, "e", integer)  #306 (line in Coconut source)
    private = await _maybe(o, "d", const(_rsa_private(o)))  #307 (line in Coconut source)
    return Right(RSAKeyParameters(n, e, private))  #308 (line in Coconut source)



@do  #311 (line in Coconut source)
@_coconut_lazy_annotated  #312 (line in Coconut source)
async def _rsa_private(  #312 (line in Coconut source)
    o: T.Mapping[str, _A.Value]  #313 (line in Coconut source)
    ) -> Either[str, RSAPrivateKeyParameters]:  #314 (line in Coconut source)
    d = await _required(o, "d", integer)  #315 (line in Coconut source)
    if not any((name in o for name in (*_PRIMES, "oth"))):  #316 (line in Coconut source)
        return Right(RSAPrivateKeyParameters(d))  #317 (line in Coconut source)
    p = await _required(o, "p", integer)  #318 (line in Coconut source)
    q = await _required(o, "q", integer)  #319 (line in Coconut source)
    dp = await _required(o, "dp", integer)  #320 (line in Coconut source)
    dq = await _required(o, "dq", integer)  #321 (line in Coconut source)
    qi = await _required(o, "qi", integer)  #322 (line in Coconut source)
    _coconut_type_expr_1 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[RSAPrivateKeyOthElem]  #323 (line in Coconut source)
    oth = await _A.fieldMaybe(o, "oth", _coconut.Annotated['_coconut.typing.Sequence[RSAPrivateKeyOthElem]', _coconut_type_expr_1])  #323 (line in Coconut source)
    return Right(RSAPrivateKeyParameters(  #324 (line in Coconut source)
        d, Just(RSAPrivateKeyOptionalParameters(p, q, dp, dq, qi, oth))))  #325 (line in Coconut source)



def toRSAPublicKeyParameters(key: _RSATypes.PublicKey) -> RSAKeyParameters:  #329 (line in Coconut source)
    """toRSAPublicKeyParameters :: PublicKey -> RSAKeyParameters"""  #330 (line in Coconut source)
    return RSAKeyParameters(key.public_n, key.public_e)  #331 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toRSAPublicKeyParameters)  #329 (line in Coconut source)


def toRSAKeyParameters(key: _RSATypes.PrivateKey) -> RSAKeyParameters:  #334 (line in Coconut source)
    """toRSAKeyParameters :: PrivateKey -> RSAKeyParameters"""  #335 (line in Coconut source)
    return RSAKeyParameters(  #336 (line in Coconut source)
        key.private_pub.public_n,  #337 (line in Coconut source)
        key.private_pub.public_e,  #338 (line in Coconut source)
        Just(RSAPrivateKeyParameters(key.private_d, Just(  #339 (line in Coconut source)
            RSAPrivateKeyOptionalParameters(  #340 (line in Coconut source)
                key.private_p, key.private_q, key.private_dP, key.private_dQ,  #341 (line in Coconut source)
                key.private_qinv)))))  #342 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toRSAKeyParameters)  #334 (line in Coconut source)


@_coconut_tco  #348 (line in Coconut source)
def rsaPublicKey(key: RSAKeyParameters) -> _RSATypes.PublicKey:  #348 (line in Coconut source)
    """rsaPublicKey :: RSAKeyParameters -> PublicKey"""  #349 (line in Coconut source)
    return _coconut_tail_call_of(_RSATypes.PublicKey)((key.rsaN.bit_length() + 7) // 8, key.rsaN, key.rsaE)  #350 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rsaPublicKey)  #348 (line in Coconut source)


if TYPE_CHECKING:  #353 (line in Coconut source)
    @_coconut_tco  #353 (line in Coconut source)
    def rsaPrivateKey(key: RSAKeyParameters) -> Either[Error, _RSATypes.PrivateKey]:  #353 (line in Coconut source)
        """rsaPrivateKey :: (MonadError e m, AsError e) => RSAKeyParameters -> m PrivateKey"""  #353 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #353 (line in Coconut source)
            if _coconut.isinstance(key, RSAKeyParameters):  #353 (line in Coconut source)
                _coconut_exhaustiveness_field_1 = key[2]  #353 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #353 (line in Coconut source)
                    pass  #353 (line in Coconut source)
                elif _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #353 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_1)  #353 (line in Coconut source)
                    _coconut_exhaustiveness_field_2 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(_coconut_exhaustiveness_field_1))[0]  #353 (line in Coconut source)
                    if _coconut.isinstance(_coconut_exhaustiveness_field_2, RSAPrivateKeyParameters):  #353 (line in Coconut source)
                        _coconut_exhaustiveness_field_3 = _coconut_exhaustiveness_field_2[1]  #353 (line in Coconut source)
                        if _coconut.isinstance(_coconut_exhaustiveness_field_3, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(_coconut_exhaustiveness_field_3, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #353 (line in Coconut source)
                            pass  #353 (line in Coconut source)
                        else:  #353 (line in Coconut source)
                            _coconut.match_must_be_total(_coconut_exhaustiveness_field_3)  #353 (line in Coconut source)
                    else:  #353 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_exhaustiveness_field_2)  #353 (line in Coconut source)
                else:  #353 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_1)  #353 (line in Coconut source)
            else:  #353 (line in Coconut source)
                _coconut.match_must_be_total(key)  #353 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #356 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #358 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #358 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #360 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #356 (line in Coconut source)
        if _coconut.isinstance(key, RSAKeyParameters) and _coconut.is_instance(key.rsaPrivateKeyParameters, _coconut_case_instance_1) and _coconut.bool():  #356 (line in Coconut source)
            return Left(KeyMismatch("not an RSA private key"))  #356 (line in Coconut source)
        if _coconut.isinstance(key, RSAKeyParameters):  #357 (line in Coconut source)
            n = key.rsaN  #357 (line in Coconut source)
            if n < 2**2040:  #357 (line in Coconut source)
                return Left(KeySizeTooSmall())  #357 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #358 (line in Coconut source)
        if _coconut.isinstance(key, RSAKeyParameters) and _coconut.isinstance(key.rsaPrivateKeyParameters, Just) and _coconut.bool():  #358 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(key.rsaPrivateKeyParameters))[0]  #358 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, RSAPrivateKeyParameters)  #358 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_0.rsaOptionalParameters, _coconut_case_instance_2)  #358 (line in Coconut source)
            _coconut_case_d_2 = _coconut_case_item_0.rsaD  #358 (line in Coconut source)
            _coconut_case_key_0 = key  #358 (line in Coconut source)
            return Right(_RSATypes.PrivateKey(rsaPublicKey(_coconut_case_key_0), _coconut_case_d_2, 0, 0, 0, 0, 0))  #359 (line in Coconut source)
        if _coconut.isinstance(key, RSAKeyParameters) and _coconut.isinstance(key.rsaPrivateKeyParameters, Just) and _coconut.bool():  #361 (line in Coconut source)
            _coconut_case_item_1 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(key.rsaPrivateKeyParameters))[0]  #361 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, RSAPrivateKeyParameters)  #361 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1.rsaOptionalParameters, Just)  #361 (line in Coconut source)
            _coconut_case_d_3 = _coconut_case_item_1.rsaD  #361 (line in Coconut source)
            optional = _coconut.data_fields_tuple(_coconut.fields_of(Just)(_coconut_case_item_1.rsaOptionalParameters))[0]  #361 (line in Coconut source)
            _coconut_case_key_1 = key  #361 (line in Coconut source)
            return (  #363 (line in Coconut source)
                Right(_RSATypes.PrivateKey(rsaPublicKey(_coconut_case_key_1), _coconut_case_d_3, *_primes(optional)))  #364 (line in Coconut source)
                if optional.rsaOth == nothing  #365 (line in Coconut source)
                else Left(OtherPrimesNotSupported()))  #366 (line in Coconut source)


        # Secrets that both sides know:


        raise _coconut.NotImplementedError  #353 (line in Coconut source)
else:  #353 (line in Coconut source)
    @_coconut_tco  #353 (line in Coconut source)
    @_coconut_match_params('0 key', {"key": 'RSAKeyParameters', "return": 'Either[Error, _RSATypes.PrivateKey]'})  #353 (line in Coconut source)
    def rsaPrivateKey(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #353 (line in Coconut source)
        """rsaPrivateKey :: (MonadError e m, AsError e) => RSAKeyParameters -> m PrivateKey"""  #353 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #353 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #353 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #353 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #353 (line in Coconut source)
        if not _coconut_match_check_2:  #356 (line in Coconut source)
            if not TYPE_CHECKING:  #356 (line in Coconut source)
                _coconut_case_fact_1 = (_coconut.isinstance(_coconut_match_args[0], RSAKeyParameters if TYPE_CHECKING or _coconut_type(RSAKeyParameters) is _coconut_type else _coconut_checkable(RSAKeyParameters))) if _coconut_match_args_len == 1 else False  #356 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #356 (line in Coconut source)
                if _coconut_match_args_len == 1:  #356 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[0]  #356 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_16, RSAKeyParameters if TYPE_CHECKING or _coconut_type(RSAKeyParameters) is _coconut_type else _coconut_checkable(RSAKeyParameters))):  #356 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_temp_16 if _coconut_type(_coconut_match_temp_16) is RSAKeyParameters and _coconut.len(_coconut_match_temp_16) == 3 else _coconut_match_data_fields(_coconut_match_temp_16, RSAKeyParameters, 'RSAKeyParameters', 3)  #356 (line in Coconut source)
                        if _coconut_match_temp_17 is not None:  #356 (line in Coconut source)
                            _coconut_match_temp_18 = _coconut_match_temp_17[2]  #356 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_18, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #356 (line in Coconut source)
                                _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_18, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #356 (line in Coconut source)
                                if _coconut_match_temp_19 is not None:  #356 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #356 (line in Coconut source)
                                        _coconut_match_check_2 = True  #356 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_19 is None:  #356 (line in Coconut source)
                                    _coconut_match_check_2 = None  #356 (line in Coconut source)
                                    _coconut_match_left_out_1 = (_coconut_match_temp_18, Nothing, 'Nothing', 0, ())  #356 (line in Coconut source)
                if _coconut_match_check_2:  #356 (line in Coconut source)

                    return _coconut_tail_call_of(Left)(KeyMismatch("not an RSA private key"))  #356 (line in Coconut source)

        if not _coconut_match_check_2:  #357 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #357 (line in Coconut source)
                if _coconut_match_args_len == 1:  #357 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[0]  #357 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_20, RSAKeyParameters if TYPE_CHECKING or _coconut_type(RSAKeyParameters) is _coconut_type else _coconut_checkable(RSAKeyParameters))):  #357 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut_match_temp_20 if _coconut_type(_coconut_match_temp_20) is RSAKeyParameters and _coconut.len(_coconut_match_temp_20) == 3 else _coconut_match_data_fields(_coconut_match_temp_20, RSAKeyParameters, 'RSAKeyParameters', 3)  #357 (line in Coconut source)
                        if _coconut_match_temp_21 is not None:  #357 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_match_temp_21[0]  #357 (line in Coconut source)
                            if not _coconut_match_kwargs:  #357 (line in Coconut source)
                                _coconut_match_check_2 = True  #357 (line in Coconut source)
                if _coconut_match_check_2:  #357 (line in Coconut source)
                    n = _coconut_match_set_name_n  #357 (line in Coconut source)
                    if n < 2**2040:  #357 (line in Coconut source)

                        return _coconut_tail_call_of(Left)(KeySizeTooSmall())  #357 (line in Coconut source)
                    else:  #357 (line in Coconut source)
                        _coconut_match_check_2 = False  #357 (line in Coconut source)

        if not _coconut_match_check_2:  #358 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #358 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("key" in _coconut_match_kwargs)):  #358 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("key")  #358 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, RSAKeyParameters if TYPE_CHECKING or _coconut_type(RSAKeyParameters) is _coconut_type else _coconut_checkable(RSAKeyParameters)):  #358 (line in Coconut source)
                    _coconut_match_set_name_key = _coconut_match_temp_22  #358 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_temp_22 if _coconut_type(_coconut_match_temp_22) is RSAKeyParameters and _coconut.len(_coconut_match_temp_22) == 3 else _coconut_match_data_fields(_coconut_match_temp_22, RSAKeyParameters, 'RSAKeyParameters', 3)  #358 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #358 (line in Coconut source)
                        _coconut_match_temp_24 = _coconut_match_temp_23[2]  #358 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_24, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #358 (line in Coconut source)
                            _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_24, Just, 'Just', 1)  # type: _coconut_matched_fields  #358 (line in Coconut source)
                            if _coconut_match_temp_25 is not None:  #358 (line in Coconut source)
                                _coconut_match_temp_26 = _coconut_match_temp_25[0]  #358 (line in Coconut source)
                                if _coconut.isinstance(_coconut_match_temp_26, RSAPrivateKeyParameters if TYPE_CHECKING or _coconut_type(RSAPrivateKeyParameters) is _coconut_type else _coconut_checkable(RSAPrivateKeyParameters)):  #358 (line in Coconut source)
                                    _coconut_match_temp_27 = _coconut_match_temp_26 if _coconut_type(_coconut_match_temp_26) is RSAPrivateKeyParameters and _coconut.len(_coconut_match_temp_26) == 2 else _coconut_match_data_fields(_coconut_match_temp_26, RSAPrivateKeyParameters, 'RSAPrivateKeyParameters', 2)  #358 (line in Coconut source)
                                    if _coconut_match_temp_27 is not None:  #358 (line in Coconut source)
                                        _coconut_match_set_name_d = _coconut_match_temp_27[0]  #358 (line in Coconut source)
                                        _coconut_match_temp_28 = _coconut_match_temp_27[1]  #358 (line in Coconut source)
                                        if _coconut.isinstance(_coconut_match_temp_28, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #358 (line in Coconut source)
                                            _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_28, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #358 (line in Coconut source)
                                            if _coconut_match_temp_29 is not None:  #358 (line in Coconut source)
                                                if not _coconut_match_kwargs:  #358 (line in Coconut source)
                                                    _coconut_match_check_2 = True  #358 (line in Coconut source)
                                            elif not TYPE_CHECKING and _coconut_match_temp_29 is None:  #358 (line in Coconut source)
                                                _coconut_match_check_2 = None  #358 (line in Coconut source)
                                                _coconut_match_left_out_1 = (_coconut_match_temp_28, Nothing, 'Nothing', 0, ())  #358 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_25 is None:  #358 (line in Coconut source)
                                _coconut_match_check_2 = None  #358 (line in Coconut source)
                                _coconut_match_left_out_1 = (_coconut_match_temp_24, Just, 'Just', 1, ())  #358 (line in Coconut source)
            if _coconut_match_check_2:  #358 (line in Coconut source)
                key = _coconut_match_set_name_key  #358 (line in Coconut source)
                d = _coconut_match_set_name_d  #358 (line in Coconut source)

                return _coconut_tail_call_of(Right)(_RSATypes.PrivateKey(rsaPublicKey(key), d, 0, 0, 0, 0, 0))  #359 (line in Coconut source)

        if not _coconut_match_check_2:  #360 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #360 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("key" in _coconut_match_kwargs)):  #360 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("key")  #360 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_30, RSAKeyParameters if TYPE_CHECKING or _coconut_type(  #360 (line in Coconut source)
                    RSAKeyParameters) is _coconut_type else _coconut_checkable(RSAKeyParameters)):  #361 (line in Coconut source)
                    _coconut_match_set_name_key = _coconut_match_temp_30  #360 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_temp_30 if _coconut_type(_coconut_match_temp_30) is RSAKeyParameters and _coconut.len(_coconut_match_temp_30) == 3 else _coconut_match_data_fields(_coconut_match_temp_30, RSAKeyParameters, 'RSAKeyParameters', 3)  #360 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #360 (line in Coconut source)
                        _coconut_match_temp_32 = _coconut_match_temp_31[2]  #360 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_32, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #360 (line in Coconut source)
                            _coconut_match_temp_33 = _coconut_match_fields(_coconut_match_temp_32, Just, 'Just', 1)  # type: _coconut_matched_fields  #360 (line in Coconut source)
                            if _coconut_match_temp_33 is not None:  #360 (line in Coconut source)
                                _coconut_match_temp_34 = _coconut_match_temp_33[0]  #360 (line in Coconut source)
                                if _coconut.isinstance(_coconut_match_temp_34, RSAPrivateKeyParameters if TYPE_CHECKING or _coconut_type(RSAPrivateKeyParameters) is _coconut_type else _coconut_checkable(RSAPrivateKeyParameters)):  #360 (line in Coconut source)
                                    _coconut_match_temp_35 = _coconut_match_temp_34 if _coconut_type(_coconut_match_temp_34) is RSAPrivateKeyParameters and _coconut.len(_coconut_match_temp_34) == 2 else _coconut_match_data_fields(_coconut_match_temp_34, RSAPrivateKeyParameters, 'RSAPrivateKeyParameters', 2)  #360 (line in Coconut source)
                                    if _coconut_match_temp_35 is not None:  #360 (line in Coconut source)
                                        _coconut_match_set_name_d = _coconut_match_temp_35[0]  #360 (line in Coconut source)
                                        _coconut_match_temp_36 = _coconut_match_temp_35[1]  #360 (line in Coconut source)
                                        if _coconut.isinstance(_coconut_match_temp_36, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #360 (line in Coconut source)
                                            _coconut_match_temp_37 = _coconut_match_fields(_coconut_match_temp_36, Just, 'Just', 1)  # type: _coconut_matched_fields  #360 (line in Coconut source)
                                            if _coconut_match_temp_37 is not None:  #360 (line in Coconut source)
                                                _coconut_match_set_name_optional = _coconut_match_temp_37[0]  #360 (line in Coconut source)
                                                if not _coconut_match_kwargs:  #360 (line in Coconut source)
                                                    _coconut_match_check_2 = True  #360 (line in Coconut source)
                                            elif not TYPE_CHECKING and _coconut_match_temp_37 is None:  #360 (line in Coconut source)
                                                _coconut_match_check_2 = None  #360 (line in Coconut source)
                                                _coconut_match_left_out_1 = (_coconut_match_temp_36, Just, 'Just', 1, ())  #360 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_33 is None:  #360 (line in Coconut source)
                                _coconut_match_check_2 = None  #360 (line in Coconut source)
                                _coconut_match_left_out_1 = (_coconut_match_temp_32, Just, 'Just', 1, ())  #360 (line in Coconut source)
            if _coconut_match_check_2:  #360 (line in Coconut source)
                key = _coconut_match_set_name_key  #360 (line in Coconut source)
                d = _coconut_match_set_name_d  #360 (line in Coconut source)
                optional = _coconut_match_set_name_optional  #360 (line in Coconut source)

                if optional.rsaOth == nothing:  #365 (line in Coconut source)
                    return _coconut_tail_call_of(Right)(_RSATypes.PrivateKey(rsaPublicKey(key), d, *_primes(optional)))  #364 (line in Coconut source)
                return _coconut_tail_call_of(Left)(OtherPrimesNotSupported())  #366 (line in Coconut source)






        if not _coconut_match_check_2:  #353 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def rsaPrivateKey', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_1)  #353 (line in Coconut source)




class OctKeyParameters(_coconut.NamedTuple("OctKeyParameters", [("octK", 'ScrubbedBytes')])):  #373 (line in Coconut source)
    """
    newtype OctKeyParameters = OctKeyParameters Base64Octets
    """  #376 (line in Coconut source)

    __slots__ = ()  #373 (line in Coconut source)
    _coconut_is_data = True  #373 (line in Coconut source)
    __match_args__ = ('octK',)  #373 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #373 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #373 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #373 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #373 (line in Coconut source)
    def __eq__(self, other):  #373 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #373 (line in Coconut source)
    def __hash__(self):  #373 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #373 (line in Coconut source)
    if not TYPE_CHECKING:  #373 (line in Coconut source)
        octK: ScrubbedBytes  #373 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #373 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #373 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #373 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #373 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #373 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (octK,) = _coconut.data_field_getters(1)  #373 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #373 (line in Coconut source)

    def __asPublicKey__(self) -> Maybe[OctKeyParameters]:  #378 (line in Coconut source)
        return nothing  #378 (line in Coconut source)


    @_coconut_tco  #380 (line in Coconut source)
    def __toJSON__(self) -> _A.Value:  #380 (line in Coconut source)
        return _coconut_tail_call_of(_A.object)([("kty", "oct"), ("k", base64url(self.octK))])  #381 (line in Coconut source)


    @staticmethod  #383 (line in Coconut source)
    @_coconut_tco  #384 (line in Coconut source)
    def __parseJSON__(v: _A.Value) -> Either[str, OctKeyParameters]:  #384 (line in Coconut source)
        return _coconut_tail_call_of(_A.withObject)("symmetric key", _oct, v)  #385 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('octK',))  #385 (line in Coconut source)

@do  #388 (line in Coconut source)
@_coconut_lazy_annotated  #389 (line in Coconut source)
async def _oct(o: T.Mapping[str, _A.Value]) -> Either[str, OctKeyParameters]:  #389 (line in Coconut source)
    await _of_type(o, "oct")  #390 (line in Coconut source)
    k = await _required(o, "k", octets)  #391 (line in Coconut source)
    return Right(OctKeyParameters(ScrubbedBytes(k)))  #392 (line in Coconut source)


# RFC 8037's curves:



@deriving(Ord, Read, Enum, Bounded)  #398 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('OKPCrv'))  #399 (line in Coconut source)
class _coconut_union_OKPCrv(_coconut.union_base):  #399 (line in Coconut source)
    """
    data OKPCrv = Ed25519 | Ed448 | X25519 | X448
    """  #402 (line in Coconut source)
    __slots__ = ()  #399 (line in Coconut source)
    if TYPE_CHECKING:  #399 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Ed25519], _coconut.typing.Type[Ed448], _coconut.typing.Type[X25519], _coconut.typing.Type[X448]], ...]]'  #399 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_OKPCrv]]'  #399 (line in Coconut source)
    else:  #399 (line in Coconut source)
        _coconut_union_variants = ('Ed25519', 'Ed448', 'X25519', 'X448')  #399 (line in Coconut source)
class Ed25519(_coconut_union_OKPCrv, _coconut.collections.namedtuple("Ed25519", ()), _coconut.union_variant):  #403 (line in Coconut source)
    __slots__ = ()  #403 (line in Coconut source)
    _coconut_is_data = True  #403 (line in Coconut source)
    __match_args__ = ()  #403 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #403 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #403 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #403 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #403 (line in Coconut source)
    def __eq__(self, other):  #403 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #403 (line in Coconut source)
    def __hash__(self):  #403 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #403 (line in Coconut source)
    if not TYPE_CHECKING:  #403 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #403 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #403 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #403 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #403 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #403 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #403 (line in Coconut source)

class Ed448(_coconut_union_OKPCrv, _coconut.collections.namedtuple("Ed448", ()), _coconut.union_variant):  #404 (line in Coconut source)
    __slots__ = ()  #404 (line in Coconut source)
    _coconut_is_data = True  #404 (line in Coconut source)
    __match_args__ = ()  #404 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #404 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #404 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #404 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #404 (line in Coconut source)
    def __eq__(self, other):  #404 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #404 (line in Coconut source)
    def __hash__(self):  #404 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #404 (line in Coconut source)
    if not TYPE_CHECKING:  #404 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #404 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #404 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #404 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #404 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #404 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #404 (line in Coconut source)

class X25519(_coconut_union_OKPCrv, _coconut.collections.namedtuple("X25519", ()), _coconut.union_variant):  #405 (line in Coconut source)
    __slots__ = ()  #405 (line in Coconut source)
    _coconut_is_data = True  #405 (line in Coconut source)
    __match_args__ = ()  #405 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #405 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #405 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #405 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #405 (line in Coconut source)
    def __eq__(self, other):  #405 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #405 (line in Coconut source)
    def __hash__(self):  #405 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #405 (line in Coconut source)
    if not TYPE_CHECKING:  #405 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #405 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #405 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #405 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #405 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #405 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #405 (line in Coconut source)

class X448(_coconut_union_OKPCrv, _coconut.collections.namedtuple("X448", ()), _coconut.union_variant):  #406 (line in Coconut source)
    __slots__ = ()  #406 (line in Coconut source)
    _coconut_is_data = True  #406 (line in Coconut source)
    __match_args__ = ()  #406 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #406 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #406 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #406 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #406 (line in Coconut source)
    def __eq__(self, other):  #406 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #406 (line in Coconut source)
    def __hash__(self):  #406 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #406 (line in Coconut source)
    if not TYPE_CHECKING:  #406 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #406 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #406 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #406 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #406 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #406 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #406 (line in Coconut source)



if TYPE_CHECKING:  #399 (line in Coconut source)
    OKPCrv: _coconut.typing.TypeAlias = Ed25519 | Ed448 | X25519 | X448  #399 (line in Coconut source)
else:  #399 (line in Coconut source)
    _coconut_union_OKPCrv.__union_variants__ = (Ed25519, Ed448, X25519, X448)  #399 (line in Coconut source)
    _coconut_union_OKPCrv.__union__ = _coconut_union_OKPCrv  #399 (line in Coconut source)
    OKPCrv = _coconut_union_OKPCrv  #399 (line in Coconut source)

class _coconut_union_OKPKeyParameters(_coconut.union_base):  #409 (line in Coconut source)
    """
    data OKPKeyParameters
        = Ed25519Key PublicKey (Maybe SecretKey) | Ed448Key … | X25519Key … | X448Key …
    -- the Ed ones are for signing, and the X ones for agreeing on a secret
    """  #414 (line in Coconut source)

    __slots__ = ()  #409 (line in Coconut source)
    if TYPE_CHECKING:  #409 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Ed25519Key], _coconut.typing.Type[Ed448Key], _coconut.typing.Type[X25519Key], _coconut.typing.Type[X448Key]], ...]]'  #409 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_OKPKeyParameters]]'  #409 (line in Coconut source)
    else:  #409 (line in Coconut source)
        _coconut_union_variants = ('Ed25519Key', 'Ed448Key', 'X25519Key', 'X448Key')  #409 (line in Coconut source)

    def __show__(self: OKPKeyParameters) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #437 (line in Coconut source)
        return (f"{type(self).__name__[:-3]} {show(self[0])} {_hidden(self[1])}")  #438 (line in Coconut source)


    @_coconut_tco  #441 (line in Coconut source)
    def __repr__(self: OKPKeyParameters) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #441 (line in Coconut source)
        return _coconut_tail_call_of(self.__show__)()  #441 (line in Coconut source)


    @_coconut_tco  #443 (line in Coconut source)
    def __asPublicKey__(self: OKPKeyParameters) -> Maybe[OKPKeyParameters]:  # pyright: ignore[reportGeneralTypeIssues]  #443 (line in Coconut source)
        return _coconut_tail_call_of(Just)(T.cast(T.Any, type(self))(self[0]))  #444 (line in Coconut source)


    @_coconut_tco  #446 (line in Coconut source)
    def __toJSON__(self: OKPKeyParameters) -> _A.Value:  # pyright: ignore[reportGeneralTypeIssues]  #446 (line in Coconut source)
        return _coconut_tail_call_of(_A.object)([  #446 (line in Coconut source)
            ("kty", "OKP"),  #447 (line in Coconut source)
            ("crv", type(self).__name__[:-3]),  #448 (line in Coconut source)
            ("x", base64url(self[0])),  #449 (line in Coconut source)
            *_optional("d", T.cast(Maybe[bytes], self[1]).__fmap__(base64url))])  #450 (line in Coconut source)


    @staticmethod  #453 (line in Coconut source)
    @_coconut_tco  #454 (line in Coconut source)
    def __parseJSON__(v: _A.Value) -> Either[str, OKPKeyParameters]:  #454 (line in Coconut source)
        return _coconut_tail_call_of(_A.withObject)("OKP", _okp, v)  #455 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #409 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_OKPKeyParameters = _coconut.class_named(_coconut_py_str('OKPKeyParameters'))(_coconut_union_OKPKeyParameters)  #409 (line in Coconut source)
class Ed25519Key(_coconut_union_OKPKeyParameters, _coconut.NamedTuple("Ed25519Key", [("ed25519_public", '_Ed25519.PublicKey'), ("ed25519_secret", 'Maybe[_Ed25519.SecretKey]')]), _coconut.union_variant):  #416 (line in Coconut source)
    __slots__ = ()  #416 (line in Coconut source)
    _coconut_is_data = True  #416 (line in Coconut source)
    __match_args__ = ('ed25519_public', 'ed25519_secret')  #416 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #416 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #416 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #416 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #416 (line in Coconut source)
    def __eq__(self, other):  #416 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #416 (line in Coconut source)
    def __hash__(self):  #416 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #416 (line in Coconut source)
    if not TYPE_CHECKING:  #416 (line in Coconut source)
        ed25519_public: _Ed25519.PublicKey  #416 (line in Coconut source)
        ed25519_secret: Maybe[_Ed25519.SecretKey]  #416 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #416 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #416 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #416 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #416 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ed25519_public, ed25519_secret,) = _coconut.data_field_getters(2)  #416 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #416 (line in Coconut source)
    def __new__(cls,  #416 (line in Coconut source)
        ed25519_public: _Ed25519.PublicKey,  #417 (line in Coconut source)
        ed25519_secret: Maybe[_Ed25519.SecretKey]=nothing):  #418 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (ed25519_public, ed25519_secret))  #416 (line in Coconut source)
    if not TYPE_CHECKING:  #416 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #416 (line in Coconut source)
        _field_defaults = {"ed25519_secret": __new__.__defaults__[0]}  #416 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ed25519_public', 'ed25519_secret'))  #416 (line in Coconut source)

class Ed448Key(_coconut_union_OKPKeyParameters, _coconut.NamedTuple("Ed448Key", [("ed448_public", '_Ed448.PublicKey'), ("ed448_secret", 'Maybe[_Ed448.SecretKey]')]), _coconut.union_variant):  #421 (line in Coconut source)
    __slots__ = ()  #421 (line in Coconut source)
    _coconut_is_data = True  #421 (line in Coconut source)
    __match_args__ = ('ed448_public', 'ed448_secret')  #421 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #421 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #421 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #421 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #421 (line in Coconut source)
    def __eq__(self, other):  #421 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #421 (line in Coconut source)
    def __hash__(self):  #421 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #421 (line in Coconut source)
    if not TYPE_CHECKING:  #421 (line in Coconut source)
        ed448_public: _Ed448.PublicKey  #421 (line in Coconut source)
        ed448_secret: Maybe[_Ed448.SecretKey]  #421 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #421 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #421 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #421 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #421 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ed448_public, ed448_secret,) = _coconut.data_field_getters(2)  #421 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #421 (line in Coconut source)
    def __new__(cls,  #421 (line in Coconut source)
        ed448_public: _Ed448.PublicKey,  #422 (line in Coconut source)
        ed448_secret: Maybe[_Ed448.SecretKey]=nothing):  #423 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (ed448_public, ed448_secret))  #421 (line in Coconut source)
    if not TYPE_CHECKING:  #421 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #421 (line in Coconut source)
        _field_defaults = {"ed448_secret": __new__.__defaults__[0]}  #421 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ed448_public', 'ed448_secret'))  #421 (line in Coconut source)

class X25519Key(_coconut_union_OKPKeyParameters, _coconut.NamedTuple("X25519Key", [("x25519_public", '_Curve25519.PublicKey'), ("x25519_secret", 'Maybe[_Curve25519.SecretKey]')]), _coconut.union_variant):  #426 (line in Coconut source)
    __slots__ = ()  #426 (line in Coconut source)
    _coconut_is_data = True  #426 (line in Coconut source)
    __match_args__ = ('x25519_public', 'x25519_secret')  #426 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #426 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #426 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #426 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #426 (line in Coconut source)
    def __eq__(self, other):  #426 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #426 (line in Coconut source)
    def __hash__(self):  #426 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #426 (line in Coconut source)
    if not TYPE_CHECKING:  #426 (line in Coconut source)
        x25519_public: _Curve25519.PublicKey  #426 (line in Coconut source)
        x25519_secret: Maybe[_Curve25519.SecretKey]  #426 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #426 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #426 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #426 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #426 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x25519_public, x25519_secret,) = _coconut.data_field_getters(2)  #426 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #426 (line in Coconut source)
    def __new__(cls,  #426 (line in Coconut source)
        x25519_public: _Curve25519.PublicKey,  #427 (line in Coconut source)
        x25519_secret: Maybe[_Curve25519.SecretKey]=nothing):  #428 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (x25519_public, x25519_secret))  #426 (line in Coconut source)
    if not TYPE_CHECKING:  #426 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #426 (line in Coconut source)
        _field_defaults = {"x25519_secret": __new__.__defaults__[0]}  #426 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x25519_public', 'x25519_secret'))  #426 (line in Coconut source)

class X448Key(_coconut_union_OKPKeyParameters, _coconut.NamedTuple("X448Key", [("x448_public", '_Curve448.PublicKey'), ("x448_secret", 'Maybe[_Curve448.SecretKey]')]), _coconut.union_variant):  #431 (line in Coconut source)
    __slots__ = ()  #431 (line in Coconut source)
    _coconut_is_data = True  #431 (line in Coconut source)
    __match_args__ = ('x448_public', 'x448_secret')  #431 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #431 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #431 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #431 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #431 (line in Coconut source)
    def __eq__(self, other):  #431 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #431 (line in Coconut source)
    def __hash__(self):  #431 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #431 (line in Coconut source)
    if not TYPE_CHECKING:  #431 (line in Coconut source)
        x448_public: _Curve448.PublicKey  #431 (line in Coconut source)
        x448_secret: Maybe[_Curve448.SecretKey]  #431 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #431 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #431 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #431 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #431 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x448_public, x448_secret,) = _coconut.data_field_getters(2)  #431 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #431 (line in Coconut source)
    def __new__(cls,  #431 (line in Coconut source)
        x448_public: _Curve448.PublicKey,  #432 (line in Coconut source)
        x448_secret: Maybe[_Curve448.SecretKey]=nothing):  #433 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (x448_public, x448_secret))  #431 (line in Coconut source)
    if not TYPE_CHECKING:  #431 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #431 (line in Coconut source)
        _field_defaults = {"x448_secret": __new__.__defaults__[0]}  #431 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x448_public', 'x448_secret'))  #431 (line in Coconut source)

if TYPE_CHECKING:  #409 (line in Coconut source)
    OKPKeyParameters: _coconut.typing.TypeAlias = Ed25519Key | Ed448Key | X25519Key | X448Key  #409 (line in Coconut source)
else:  #409 (line in Coconut source)
    _coconut_union_OKPKeyParameters.__union_variants__ = (Ed25519Key, Ed448Key, X25519Key, X448Key)  #409 (line in Coconut source)
    _coconut_union_OKPKeyParameters.__union__ = _coconut_union_OKPKeyParameters  #409 (line in Coconut source)
    OKPKeyParameters = _coconut_union_OKPKeyParameters  #409 (line in Coconut source)

_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #458 (line in Coconut source)

@_coconut_tco  #462 (line in Coconut source)
def _checked(  #458 (line in Coconut source)
    read: _coconut.typing.Callable[[bytes], CryptoFailable[_coconut_typevar_A_2]],  #459 (line in Coconut source)
    v: _A.Value  #460 (line in Coconut source)
    ) -> Either[str, _coconut_typevar_A_2]:  #461 (line in Coconut source)
    return _coconut_tail_call_of(octets(v).__bind__)(lambda b: onCryptoFailure(  #462 (line in Coconut source)
        lambda err: Left(type(err).__name__), Right, read(b)))  #463 (line in Coconut source)


#: each kind of key, and what reads its public and secret parts
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_checked)  #458 (line in Coconut source)


_OKP: T.Mapping[str, (_coconut.typing.Tuple[T.Any, T.Any, T.Any])] = frozendict({  #468 (line in Coconut source)
    "Ed25519": (Ed25519Key, _Ed25519.publicKey, _Ed25519.secretKey),  #469 (line in Coconut source)
    "Ed448": (Ed448Key, _Ed448.publicKey, _Ed448.secretKey),  #470 (line in Coconut source)
    "X25519": (X25519Key, _Curve25519.publicKey, _Curve25519.secretKey),  #471 (line in Coconut source)
    "X448": (X448Key, _Curve448.publicKey, _Curve448.secretKey)})  #472 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #468 (line in Coconut source)


@do  #476 (line in Coconut source)
@_coconut_lazy_annotated  #477 (line in Coconut source)
async def _okp(o: T.Mapping[str, _A.Value]) -> Either[str, OKPKeyParameters]:  #477 (line in Coconut source)
    await _of_type(o, "OKP")  #478 (line in Coconut source)
    crv = await _A.field(o, "crv", str)  #479 (line in Coconut source)
    if crv not in _OKP:  #480 (line in Coconut source)
        return Left("unrecognised OKP key subtype")  #481 (line in Coconut source)
    key, public, secret = _OKP[crv]  #482 (line in Coconut source)
    x = await _required(o, "x", _coconut_partial(_checked, public))  #483 (line in Coconut source)
    d = await _maybe(o, "d", _coconut_partial(_checked, secret))  #484 (line in Coconut source)
    return Right(key(x, d))  #485 (line in Coconut source)


# Any of these:



class _coconut_union_KeyMaterial(_coconut.union_base):  #491 (line in Coconut source)
    """
    data KeyMaterial
        = ECKeyMaterial ECKeyParameters
        | RSAKeyMaterial RSAKeyParameters
        | OctKeyMaterial OctKeyParameters
        | OKPKeyMaterial OKPKeyParameters
    """  #498 (line in Coconut source)
    __slots__ = ()  #491 (line in Coconut source)
    if TYPE_CHECKING:  #491 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ECKeyMaterial], _coconut.typing.Type[RSAKeyMaterial], _coconut.typing.Type[OctKeyMaterial], _coconut.typing.Type[OKPKeyMaterial]], ...]]'  #491 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_KeyMaterial]]'  #491 (line in Coconut source)
    else:  #491 (line in Coconut source)
        _coconut_union_variants = ('ECKeyMaterial', 'RSAKeyMaterial', 'OctKeyMaterial', 'OKPKeyMaterial')  #491 (line in Coconut source)

    def __asPublicKey__(self: KeyMaterial) -> Maybe[KeyMaterial]:  # pyright: ignore[reportGeneralTypeIssues]  #505 (line in Coconut source)
        return T.cast(  #505 (line in Coconut source)
            T.Any, self[0]  #506 (line in Coconut source)
            ).__asPublicKey__().__fmap__(type(self))  #507 (line in Coconut source)


    def __toJSON__(self: KeyMaterial) -> _A.Value:  # pyright: ignore[reportGeneralTypeIssues]  #509 (line in Coconut source)
        return T.cast(T.Any, self[0]).__toJSON__()  #509 (line in Coconut source)


    @staticmethod  #511 (line in Coconut source)
    @_coconut_tco  #512 (line in Coconut source)
    def __parseJSON__(v: _A.Value) -> Either[str, KeyMaterial]:  #512 (line in Coconut source)
        return _coconut_tail_call_of(_A.withObject)("KeyMaterial", _material, v)  #513 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #491 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_KeyMaterial = _coconut.class_named(_coconut_py_str('KeyMaterial'))(_coconut_union_KeyMaterial)  #491 (line in Coconut source)
class ECKeyMaterial(_coconut_union_KeyMaterial, _coconut.NamedTuple("ECKeyMaterial", [("ec", 'ECKeyParameters')]), _coconut.union_variant):  #499 (line in Coconut source)
    __slots__ = ()  #499 (line in Coconut source)
    _coconut_is_data = True  #499 (line in Coconut source)
    __match_args__ = ('ec',)  #499 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #499 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #499 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #499 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #499 (line in Coconut source)
    def __eq__(self, other):  #499 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #499 (line in Coconut source)
    def __hash__(self):  #499 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #499 (line in Coconut source)
    if not TYPE_CHECKING:  #499 (line in Coconut source)
        ec: ECKeyParameters  #499 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #499 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #499 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #499 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #499 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #499 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ec,) = _coconut.data_field_getters(1)  #499 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #499 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ec',))  #499 (line in Coconut source)
class RSAKeyMaterial(_coconut_union_KeyMaterial, _coconut.NamedTuple("RSAKeyMaterial", [("rsa", 'RSAKeyParameters')]), _coconut.union_variant):  #500 (line in Coconut source)
    __slots__ = ()  #500 (line in Coconut source)
    _coconut_is_data = True  #500 (line in Coconut source)
    __match_args__ = ('rsa',)  #500 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #500 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #500 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #500 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #500 (line in Coconut source)
    def __eq__(self, other):  #500 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #500 (line in Coconut source)
    def __hash__(self):  #500 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #500 (line in Coconut source)
    if not TYPE_CHECKING:  #500 (line in Coconut source)
        rsa: RSAKeyParameters  #500 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #500 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #500 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #500 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #500 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #500 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rsa,) = _coconut.data_field_getters(1)  #500 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #500 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('rsa',))  #500 (line in Coconut source)
class OctKeyMaterial(_coconut_union_KeyMaterial, _coconut.NamedTuple("OctKeyMaterial", [("oct", 'OctKeyParameters')]), _coconut.union_variant):  #501 (line in Coconut source)
    __slots__ = ()  #501 (line in Coconut source)
    _coconut_is_data = True  #501 (line in Coconut source)
    __match_args__ = ('oct',)  #501 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #501 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #501 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #501 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #501 (line in Coconut source)
    def __eq__(self, other):  #501 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #501 (line in Coconut source)
    def __hash__(self):  #501 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #501 (line in Coconut source)
    if not TYPE_CHECKING:  #501 (line in Coconut source)
        oct: OctKeyParameters  #501 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #501 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #501 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #501 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #501 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #501 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (oct,) = _coconut.data_field_getters(1)  #501 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #501 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('oct',))  #501 (line in Coconut source)
class OKPKeyMaterial(_coconut_union_KeyMaterial, _coconut.NamedTuple("OKPKeyMaterial", [("okp", 'OKPKeyParameters')]), _coconut.union_variant):  #502 (line in Coconut source)
    __slots__ = ()  #502 (line in Coconut source)
    _coconut_is_data = True  #502 (line in Coconut source)
    __match_args__ = ('okp',)  #502 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #502 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #502 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #502 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #502 (line in Coconut source)
    def __eq__(self, other):  #502 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #502 (line in Coconut source)
    def __hash__(self):  #502 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #502 (line in Coconut source)
    if not TYPE_CHECKING:  #502 (line in Coconut source)
        okp: OKPKeyParameters  #502 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #502 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #502 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #502 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #502 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #502 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (okp,) = _coconut.data_field_getters(1)  #502 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #502 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('okp',))  #502 (line in Coconut source)

if TYPE_CHECKING:  #491 (line in Coconut source)
    KeyMaterial: _coconut.typing.TypeAlias = ECKeyMaterial | RSAKeyMaterial | OctKeyMaterial | OKPKeyMaterial  #491 (line in Coconut source)
else:  #491 (line in Coconut source)
    _coconut_union_KeyMaterial.__union_variants__ = (ECKeyMaterial, RSAKeyMaterial, OctKeyMaterial, OKPKeyMaterial)  #491 (line in Coconut source)
    _coconut_union_KeyMaterial.__union__ = _coconut_union_KeyMaterial  #491 (line in Coconut source)
    KeyMaterial = _coconut_union_KeyMaterial  #491 (line in Coconut source)

if TYPE_CHECKING:  #516 (line in Coconut source)
    @_coconut_tco  #516 (line in Coconut source)
    def _material_of(kty: _A.Value, v: _A.Value) -> Either[str, KeyMaterial]:  #516 (line in Coconut source)

        _coconut_case_fields_6 = _coconut_match_fields(None, _A.String, '_A.String', 1)  # type: _coconut_matched_fields  #518 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, _A.String, '_A.String', 1)  # type: _coconut_matched_fields  #519 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, _A.String, '_A.String', 1)  # type: _coconut_matched_fields  #521 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, _A.String, '_A.String', 1)  # type: _coconut_matched_fields  #523 (line in Coconut source)
        if _coconut.isinstance(kty, _A.String) and _coconut.bool():  #518 (line in Coconut source)
            _coconut_case_item_2 = _coconut.data_fields_tuple(_coconut.fields_of(_A.String)(kty))[0]  #518 (line in Coconut source)
            assert _coconut_case_item_2 == "EC"  #518 (line in Coconut source)
            return ECKeyParameters.__parseJSON__(v).__fmap__(ECKeyMaterial)  #518 (line in Coconut source)
        if _coconut.isinstance(kty, _A.String) and _coconut.bool():  #519 (line in Coconut source)
            _coconut_case_item_3 = _coconut.data_fields_tuple(_coconut.fields_of(_A.String)(kty))[0]  #519 (line in Coconut source)
            assert _coconut_case_item_3 == "RSA"  #519 (line in Coconut source)
            return RSAKeyParameters.__parseJSON__(v).__fmap__(RSAKeyMaterial)  #520 (line in Coconut source)
        if _coconut.isinstance(kty, _A.String) and _coconut.bool():  #521 (line in Coconut source)
            _coconut_case_item_4 = _coconut.data_fields_tuple(_coconut.fields_of(_A.String)(kty))[0]  #521 (line in Coconut source)
            assert _coconut_case_item_4 == "oct"  #521 (line in Coconut source)
            return OctKeyParameters.__parseJSON__(v).__fmap__(OctKeyMaterial)  #522 (line in Coconut source)
        if _coconut.isinstance(kty, _A.String) and _coconut.bool():  #523 (line in Coconut source)
            _coconut_case_item_5 = _coconut.data_fields_tuple(_coconut.fields_of(_A.String)(kty))[0]  #523 (line in Coconut source)
            assert _coconut_case_item_5 == "OKP"  #523 (line in Coconut source)
            return _A.withObject("OKP", _okp, v).__fmap__(OKPKeyMaterial)  #524 (line in Coconut source)
        other = kty  #525 (line in Coconut source)
        return Left(f'unsupported "kty": {show(other)}')  #525 (line in Coconut source)


else:  #516 (line in Coconut source)
    @_coconut_tco  #516 (line in Coconut source)
    @_coconut_match_params('1 kty, v', {"kty": '_A.Value', "v": '_A.Value', "return": 'Either[str, KeyMaterial]'})  #516 (line in Coconut source)
    def _material_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #516 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #516 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #516 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #516 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #516 (line in Coconut source)
        if not TYPE_CHECKING:  #516 (line in Coconut source)
            _coconut_match_temp_38 = _coconut_sentinel  #516 (line in Coconut source)
        if not _coconut_match_check_3:  #518 (line in Coconut source)
            if not TYPE_CHECKING:  #518 (line in Coconut source)
                _coconut_case_fact_2 = (_coconut_isinstance(_coconut_match_args[0], _A.String)) if 1 <= _coconut_match_args_len <= 2 else False  #518 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_2:  #518 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #518 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("v" in _coconut_match_kwargs)):  #518 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_args[0]  #518 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("v")  #518 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut_isinstance(_coconut_match_temp_39, _A.String)):  #518 (line in Coconut source)
                        _coconut_match_temp_38 = _coconut_match_fields(_coconut_match_temp_39, _A.String, '_A.String', 1)  # type: _coconut_matched_fields  #518 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_40  #518 (line in Coconut source)
                        if (_coconut_match_temp_38 is not None) and (_coconut_match_temp_38[0] == "EC"):  #518 (line in Coconut source)
                            if not _coconut_match_kwargs:  #518 (line in Coconut source)
                                _coconut_match_check_3 = True  #518 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_38 is None:  #518 (line in Coconut source)
                            _coconut_match_check_3 = None  #518 (line in Coconut source)
                            _coconut_match_left_out_2 = (_coconut_match_temp_39, _A.String, '_A.String', 1, ())  #518 (line in Coconut source)
                if _coconut_match_check_3:  #518 (line in Coconut source)
                    v = _coconut_match_set_name_v  #518 (line in Coconut source)

                    return _coconut_tail_call_of(ECKeyParameters.__parseJSON__(v).__fmap__)(ECKeyMaterial)  #518 (line in Coconut source)

        if not _coconut_match_check_3:  #519 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_2:  #519 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #519 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("v" in _coconut_match_kwargs)):  #519 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_args[0]  #519 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("v")  #519 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut_isinstance(_coconut_match_temp_41, _A.String)):  #519 (line in Coconut source)
                        _coconut_match_temp_43 = _coconut_match_fields(_coconut_match_temp_41, _A.String, '_A.String', 1) if TYPE_CHECKING or _coconut_match_temp_38 is not _coconut_match_temp_41 else _coconut_match_temp_41  # type: _coconut_matched_fields  #519 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_42  #519 (line in Coconut source)
                        if (_coconut_match_temp_43 is not None) and (_coconut_match_temp_43[0] == "RSA"):  #519 (line in Coconut source)
                            if not _coconut_match_kwargs:  #519 (line in Coconut source)
                                _coconut_match_check_3 = True  #519 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_43 is None:  #519 (line in Coconut source)
                            _coconut_match_check_3 = None  #519 (line in Coconut source)
                            _coconut_match_left_out_2 = (_coconut_match_temp_41, _A.String, '_A.String', 1, ())  #519 (line in Coconut source)
                if _coconut_match_check_3:  #519 (line in Coconut source)
                    v = _coconut_match_set_name_v  #519 (line in Coconut source)

                    return _coconut_tail_call_of(RSAKeyParameters.__parseJSON__(v).__fmap__)(RSAKeyMaterial)  #520 (line in Coconut source)

        if not _coconut_match_check_3:  #521 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_2:  #521 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #521 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("v" in _coconut_match_kwargs)):  #521 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_args[0]  #521 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("v")  #521 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut_isinstance(_coconut_match_temp_44, _A.String)):  #521 (line in Coconut source)
                        _coconut_match_temp_46 = _coconut_match_fields(_coconut_match_temp_44, _A.String, '_A.String', 1) if TYPE_CHECKING or _coconut_match_temp_38 is not _coconut_match_temp_44 else _coconut_match_temp_44  # type: _coconut_matched_fields  #521 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_45  #521 (line in Coconut source)
                        if (_coconut_match_temp_46 is not None) and (_coconut_match_temp_46[0] == "oct"):  #521 (line in Coconut source)
                            if not _coconut_match_kwargs:  #521 (line in Coconut source)
                                _coconut_match_check_3 = True  #521 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_46 is None:  #521 (line in Coconut source)
                            _coconut_match_check_3 = None  #521 (line in Coconut source)
                            _coconut_match_left_out_2 = (_coconut_match_temp_44, _A.String, '_A.String', 1, ())  #521 (line in Coconut source)
                if _coconut_match_check_3:  #521 (line in Coconut source)
                    v = _coconut_match_set_name_v  #521 (line in Coconut source)

                    return _coconut_tail_call_of(OctKeyParameters.__parseJSON__(v).__fmap__)(OctKeyMaterial)  #522 (line in Coconut source)

        if not _coconut_match_check_3:  #523 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_2:  #523 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #523 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("v" in _coconut_match_kwargs)):  #523 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_args[0]  #523 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("v")  #523 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut_isinstance(_coconut_match_temp_47, _A.String)):  #523 (line in Coconut source)
                        _coconut_match_temp_49 = _coconut_match_fields(_coconut_match_temp_47, _A.String, '_A.String', 1) if TYPE_CHECKING or _coconut_match_temp_38 is not _coconut_match_temp_47 else _coconut_match_temp_47  # type: _coconut_matched_fields  #523 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_48  #523 (line in Coconut source)
                        if (_coconut_match_temp_49 is not None) and (_coconut_match_temp_49[0] == "OKP"):  #523 (line in Coconut source)
                            if not _coconut_match_kwargs:  #523 (line in Coconut source)
                                _coconut_match_check_3 = True  #523 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_49 is None:  #523 (line in Coconut source)
                            _coconut_match_check_3 = None  #523 (line in Coconut source)
                            _coconut_match_left_out_2 = (_coconut_match_temp_47, _A.String, '_A.String', 1, ())  #523 (line in Coconut source)
                if _coconut_match_check_3:  #523 (line in Coconut source)
                    v = _coconut_match_set_name_v  #523 (line in Coconut source)

                    return _coconut_tail_call_of(_A.withObject("OKP", _okp, v).__fmap__)(OKPKeyMaterial)  #524 (line in Coconut source)

        if not _coconut_match_check_3:  #525 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #525 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("other" not in _coconut_match_kwargs):  #525 (line in Coconut source)
                _coconut_match_set_name_other = _coconut_match_args[0]  #525 (line in Coconut source)
                if not _coconut_match_kwargs:  #525 (line in Coconut source)
                    _coconut_match_check_3 = True  #525 (line in Coconut source)
            if _coconut_match_check_3:  #525 (line in Coconut source)
                other = _coconut_match_set_name_other  #525 (line in Coconut source)

                return _coconut_tail_call_of(Left)(f'unsupported "kty": {show(other)}')  #525 (line in Coconut source)



        if not _coconut_match_check_3:  #516 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _material_of', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_2)  #516 (line in Coconut source)




@_coconut_tco  #528 (line in Coconut source)
def _material(o: T.Mapping[str, _A.Value]) -> Either[str, KeyMaterial]:  #528 (line in Coconut source)
    if "kty" in o:  #530 (line in Coconut source)
        return _coconut_tail_call_of(_material_of)(o["kty"], _A.Object(o))  #529 (line in Coconut source)
    return _coconut_tail_call_of(Left)('missing "kty" parameter')  #531 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_material)  #528 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #535 (line in Coconut source)

def asPublicKey(key: _coconut_typevar_A_3) -> Maybe[_coconut_typevar_A_3]:  #535 (line in Coconut source)
    """
    asPublicKey :: AsPublicKey k => Getter k (Maybe k)
    -- without what has to be kept secret, which for a secret is nothing at
    --  all. It's the key's method __asPublicKey__
    """  #540 (line in Coconut source)
    return T.cast(T.Any, key).__asPublicKey__()  #541 (line in Coconut source)


# New keys:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asPublicKey)  #535 (line in Coconut source)


class _coconut_union_KeyMaterialGenParam(_coconut.union_base):  #547 (line in Coconut source)
    """
    data KeyMaterialGenParam
        = ECGenParam Crv
        | RSAGenParam Int     -- how many bytes, at least 256
        | OctGenParam Int     -- how many bytes
        | OKPGenParam OKPCrv
    """  #554 (line in Coconut source)
    __slots__ = ()  #547 (line in Coconut source)
    if TYPE_CHECKING:  #547 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ECGenParam], _coconut.typing.Type[RSAGenParam], _coconut.typing.Type[OctGenParam], _coconut.typing.Type[OKPGenParam]], ...]]'  #547 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_KeyMaterialGenParam]]'  #547 (line in Coconut source)
    else:  #547 (line in Coconut source)
        _coconut_union_variants = ('ECGenParam', 'RSAGenParam', 'OctGenParam', 'OKPGenParam')  #547 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_KeyMaterialGenParam = _coconut.class_named(_coconut_py_str('KeyMaterialGenParam'))(_coconut_union_KeyMaterialGenParam)  #547 (line in Coconut source)
class ECGenParam(_coconut_union_KeyMaterialGenParam, _coconut.NamedTuple("ECGenParam", [("crv", 'Crv')]), _coconut.union_variant):  #555 (line in Coconut source)
    __slots__ = ()  #555 (line in Coconut source)
    _coconut_is_data = True  #555 (line in Coconut source)
    __match_args__ = ('crv',)  #555 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #555 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #555 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #555 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #555 (line in Coconut source)
    def __eq__(self, other):  #555 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #555 (line in Coconut source)
    def __hash__(self):  #555 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #555 (line in Coconut source)
    if not TYPE_CHECKING:  #555 (line in Coconut source)
        crv: Crv  #555 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #555 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #555 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #555 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #555 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #555 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (crv,) = _coconut.data_field_getters(1)  #555 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #555 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('crv',))  #555 (line in Coconut source)
class RSAGenParam(_coconut_union_KeyMaterialGenParam, _coconut.NamedTuple("RSAGenParam", [("rsa_size", 'int')]), _coconut.union_variant):  #556 (line in Coconut source)
    __slots__ = ()  #556 (line in Coconut source)
    _coconut_is_data = True  #556 (line in Coconut source)
    __match_args__ = ('rsa_size',)  #556 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #556 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #556 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #556 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #556 (line in Coconut source)
    def __eq__(self, other):  #556 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #556 (line in Coconut source)
    def __hash__(self):  #556 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #556 (line in Coconut source)
    if not TYPE_CHECKING:  #556 (line in Coconut source)
        rsa_size: int  #556 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #556 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #556 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #556 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #556 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #556 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rsa_size,) = _coconut.data_field_getters(1)  #556 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #556 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('rsa_size',))  #556 (line in Coconut source)
class OctGenParam(_coconut_union_KeyMaterialGenParam, _coconut.NamedTuple("OctGenParam", [("oct_size", 'int')]), _coconut.union_variant):  #557 (line in Coconut source)
    __slots__ = ()  #557 (line in Coconut source)
    _coconut_is_data = True  #557 (line in Coconut source)
    __match_args__ = ('oct_size',)  #557 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #557 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #557 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #557 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #557 (line in Coconut source)
    def __eq__(self, other):  #557 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #557 (line in Coconut source)
    def __hash__(self):  #557 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #557 (line in Coconut source)
    if not TYPE_CHECKING:  #557 (line in Coconut source)
        oct_size: int  #557 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #557 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #557 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #557 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #557 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #557 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (oct_size,) = _coconut.data_field_getters(1)  #557 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #557 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('oct_size',))  #557 (line in Coconut source)
class OKPGenParam(_coconut_union_KeyMaterialGenParam, _coconut.NamedTuple("OKPGenParam", [("okp", 'OKPCrv')]), _coconut.union_variant):  #558 (line in Coconut source)
    __slots__ = ()  #558 (line in Coconut source)
    _coconut_is_data = True  #558 (line in Coconut source)
    __match_args__ = ('okp',)  #558 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #558 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #558 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #558 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #558 (line in Coconut source)
    def __eq__(self, other):  #558 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #558 (line in Coconut source)
    def __hash__(self):  #558 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #558 (line in Coconut source)
    if not TYPE_CHECKING:  #558 (line in Coconut source)
        okp: OKPCrv  #558 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #558 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #558 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #558 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #558 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #558 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (okp,) = _coconut.data_field_getters(1)  #558 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #558 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('okp',))  #558 (line in Coconut source)


if TYPE_CHECKING:  #547 (line in Coconut source)
    KeyMaterialGenParam: _coconut.typing.TypeAlias = ECGenParam | RSAGenParam | OctGenParam | OKPGenParam  #547 (line in Coconut source)
else:  #547 (line in Coconut source)
    _coconut_union_KeyMaterialGenParam.__union_variants__ = (ECGenParam, RSAGenParam, OctGenParam, OKPGenParam)  #547 (line in Coconut source)
    _coconut_union_KeyMaterialGenParam.__union__ = _coconut_union_KeyMaterialGenParam  #547 (line in Coconut source)
    KeyMaterialGenParam = _coconut_union_KeyMaterialGenParam  #547 (line in Coconut source)

@do  #561 (line in Coconut source)
@_coconut_lazy_annotated  #562 (line in Coconut source)
async def genEC(crv: Crv) -> IO[ECKeyParameters]:  #562 (line in Coconut source)
    """genEC :: MonadRandom m => Crv -> m ECKeyParameters"""  #563 (line in Coconut source)
    public, private = await _Generate.generate(curve(crv))  #564 (line in Coconut source)
    return pure(_ec_parameters(crv, public.public_q, Just(private.private_d)))  #565 (line in Coconut source)



if TYPE_CHECKING:  #568 (line in Coconut source)
    def _ec_parameters(crv: Crv, q: _ECC.AnyPoint, d: Maybe[int]) -> ECKeyParameters:  #568 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #568 (line in Coconut source)
            if _coconut.isinstance(q, _coconut.unhandled_data_type(_ECC.Point, 2)[0] or _ECC.Point) or _coconut.isinstance(q, _coconut.unhandled_data_type(_ECC.PointO, 0)[0] or _ECC.PointO):  #568 (line in Coconut source)
                pass  #568 (line in Coconut source)
            else:  #568 (line in Coconut source)
                _coconut.match_must_be_total(q)  #568 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, _ECC.Point, '_ECC.Point', 2)  # type: _coconut_matched_fields  #570 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, _ECC.PointO, '_ECC.PointO', 0)  # type: _coconut_matched_fields  #571 (line in Coconut source)
        if _coconut.isinstance(q, _ECC.Point):  #570 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(_ECC.Point)(q))[0]  #570 (line in Coconut source)
            y = _coconut.data_fields_tuple(_coconut.fields_of(_ECC.Point)(q))[1]  #570 (line in Coconut source)
            return ECKeyParameters(crv, x, y, d)  #570 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(_ECC.PointO, _coconut.typing.cast(_ECC.PointO, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #571 (line in Coconut source)
        if _coconut.is_instance(q, _coconut_case_instance_3):  #571 (line in Coconut source)
            raise ValueError("a key can't be the point at infinity")  #572 (line in Coconut source)


        raise _coconut.NotImplementedError  #568 (line in Coconut source)
else:  #568 (line in Coconut source)
    @_coconut_match_params('2 crv, q, d', {"crv": 'Crv', "q": '_ECC.AnyPoint', "d": 'Maybe[int]', "return": 'ECKeyParameters'})  #568 (line in Coconut source)
    def _ec_parameters(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #568 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #568 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #568 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #568 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #568 (line in Coconut source)
        if not _coconut_match_check_4:  #570 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #570 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("crv" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("d" in _coconut_match_kwargs)):  #570 (line in Coconut source)
                _coconut_match_set_name_crv = _coconut_match_args[0]  #570 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[1]  #570 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("d")  #570 (line in Coconut source)
                if _coconut_isinstance(_coconut_match_temp_50, _ECC.Point):  #570 (line in Coconut source)
                    _coconut_match_temp_52 = _coconut_match_fields(_coconut_match_temp_50, _ECC.Point, '_ECC.Point', 2)  # type: _coconut_matched_fields  #570 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_temp_51  #570 (line in Coconut source)
                    if _coconut_match_temp_52 is not None:  #570 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_52[0]  #570 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_52[1]  #570 (line in Coconut source)
                        if not _coconut_match_kwargs:  #570 (line in Coconut source)
                            _coconut_match_check_4 = True  #570 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_52 is None:  #570 (line in Coconut source)
                        _coconut_match_check_4 = None  #570 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_50, _ECC.Point, '_ECC.Point', 2, ())  #570 (line in Coconut source)
            if _coconut_match_check_4:  #570 (line in Coconut source)
                crv = _coconut_match_set_name_crv  #570 (line in Coconut source)
                x = _coconut_match_set_name_x  #570 (line in Coconut source)
                y = _coconut_match_set_name_y  #570 (line in Coconut source)
                d = _coconut_match_set_name_d  #570 (line in Coconut source)

                return ECKeyParameters(crv, x, y, d)  #570 (line in Coconut source)

        if not _coconut_match_check_4:  #571 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #571 (line in Coconut source)
            if _coconut_match_args_len == 3:  #571 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[1]  #571 (line in Coconut source)
                if _coconut_isinstance(_coconut_match_temp_53, _ECC.PointO):  #571 (line in Coconut source)
                    _coconut_match_temp_54 = _coconut_match_fields(_coconut_match_temp_53, _ECC.PointO, '_ECC.PointO', 0)  # type: _coconut_matched_fields  #571 (line in Coconut source)
                    if _coconut_match_temp_54 is not None:  #571 (line in Coconut source)
                        if not _coconut_match_kwargs:  #571 (line in Coconut source)
                            _coconut_match_check_4 = True  #571 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_54 is None:  #571 (line in Coconut source)
                        _coconut_match_check_4 = None  #571 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_53, _ECC.PointO, '_ECC.PointO', 0, ())  #571 (line in Coconut source)
            if _coconut_match_check_4:  #571 (line in Coconut source)

                raise ValueError("a key can't be the point at infinity")  #572 (line in Coconut source)



        if not _coconut_match_check_4:  #568 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _ec_parameters', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_4 is None and _coconut_match_left_out_3)  #568 (line in Coconut source)




@_coconut_tco  #575 (line in Coconut source)
def genRSA(size: int) -> IO[RSAKeyParameters]:  #575 (line in Coconut source)
    """genRSA :: MonadRandom m => Int -> m RSAKeyParameters"""  #576 (line in Coconut source)
    return _coconut_tail_call_of(_RSA.generate(size, 65537).__fmap__)(_coconut_base_compose(_coconut.operator.itemgetter((1)), (toRSAKeyParameters, 0, False)))  #577 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(genRSA)  #575 (line in Coconut source)


if TYPE_CHECKING:  #580 (line in Coconut source)
    @_coconut_tco  #580 (line in Coconut source)
    def genOKP(crv: OKPCrv) -> IO[OKPKeyParameters]:  #580 (line in Coconut source)
        """genOKP :: MonadRandom m => OKPCrv -> m OKPKeyParameters"""  #580 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_4() -> None:  #580 (line in Coconut source)
            if _coconut.isinstance(crv, Ed25519) or _coconut.isinstance(crv, Ed448) or _coconut.isinstance(crv, X25519) or _coconut.isinstance(crv, X448):  #580 (line in Coconut source)
                pass  #580 (line in Coconut source)
            else:  #580 (line in Coconut source)
                _coconut.match_must_be_total(crv)  #580 (line in Coconut source)
        if _coconut.isinstance(crv, Ed25519):  #583 (line in Coconut source)
            return _Ed25519.generateSecretKey().__fmap__(_coconut_partial(_okp_pair, Ed25519()))  #583 (line in Coconut source)
        if _coconut.isinstance(crv, Ed448):  #584 (line in Coconut source)
            return _Ed448.generateSecretKey().__fmap__(_coconut_partial(_okp_pair, Ed448()))  #584 (line in Coconut source)
        if _coconut.isinstance(crv, X25519):  #585 (line in Coconut source)
            return _Curve25519.generateSecretKey().__fmap__(_coconut_partial(_okp_pair, X25519()))  #585 (line in Coconut source)
        if _coconut.isinstance(crv, X448):  #586 (line in Coconut source)
            return _Curve448.generateSecretKey().__fmap__(_coconut_partial(_okp_pair, X448()))  #586 (line in Coconut source)


        raise _coconut.NotImplementedError  #580 (line in Coconut source)
else:  #580 (line in Coconut source)
    @_coconut_tco  #580 (line in Coconut source)
    @_coconut_match_params('1 crv', {"crv": 'OKPCrv', "return": 'IO[OKPKeyParameters]'})  #580 (line in Coconut source)
    def genOKP(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #580 (line in Coconut source)
        """genOKP :: MonadRandom m => OKPCrv -> m OKPKeyParameters"""  #580 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #580 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #580 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #580 (line in Coconut source)
        if not _coconut_match_check_5:  #583 (line in Coconut source)
            if _coconut_match_args_len == 1:  #583 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[0]  #583 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_55, Ed25519 if TYPE_CHECKING or _coconut_type(Ed25519) is _coconut_type else _coconut_checkable(Ed25519)):  #583 (line in Coconut source)
                    _coconut_match_temp_56 = _coconut_match_data_fields(_coconut_match_temp_55, Ed25519, 'Ed25519', 0)  #583 (line in Coconut source)
                    if _coconut_match_temp_56 is not None:  #583 (line in Coconut source)
                        if not _coconut_match_kwargs:  #583 (line in Coconut source)
                            _coconut_match_check_5 = True  #583 (line in Coconut source)
            if _coconut_match_check_5:  #583 (line in Coconut source)

                return _coconut_tail_call_of(_Ed25519.generateSecretKey().__fmap__)(_coconut_partial(_okp_pair, Ed25519()))  #583 (line in Coconut source)

        if not _coconut_match_check_5:  #584 (line in Coconut source)
            if _coconut_match_args_len == 1:  #584 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[0]  #584 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_57, Ed448 if TYPE_CHECKING or _coconut_type(Ed448) is _coconut_type else _coconut_checkable(Ed448)):  #584 (line in Coconut source)
                    _coconut_match_temp_58 = _coconut_match_data_fields(_coconut_match_temp_57, Ed448, 'Ed448', 0)  #584 (line in Coconut source)
                    if _coconut_match_temp_58 is not None:  #584 (line in Coconut source)
                        if not _coconut_match_kwargs:  #584 (line in Coconut source)
                            _coconut_match_check_5 = True  #584 (line in Coconut source)
            if _coconut_match_check_5:  #584 (line in Coconut source)

                return _coconut_tail_call_of(_Ed448.generateSecretKey().__fmap__)(_coconut_partial(_okp_pair, Ed448()))  #584 (line in Coconut source)

        if not _coconut_match_check_5:  #585 (line in Coconut source)
            if _coconut_match_args_len == 1:  #585 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[0]  #585 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_59, X25519 if TYPE_CHECKING or _coconut_type(X25519) is _coconut_type else _coconut_checkable(X25519)):  #585 (line in Coconut source)
                    _coconut_match_temp_60 = _coconut_match_data_fields(_coconut_match_temp_59, X25519, 'X25519', 0)  #585 (line in Coconut source)
                    if _coconut_match_temp_60 is not None:  #585 (line in Coconut source)
                        if not _coconut_match_kwargs:  #585 (line in Coconut source)
                            _coconut_match_check_5 = True  #585 (line in Coconut source)
            if _coconut_match_check_5:  #585 (line in Coconut source)

                return _coconut_tail_call_of(_Curve25519.generateSecretKey().__fmap__)(_coconut_partial(_okp_pair, X25519()))  #585 (line in Coconut source)

        if not _coconut_match_check_5:  #586 (line in Coconut source)
            if _coconut_match_args_len == 1:  #586 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[0]  #586 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_61, X448 if TYPE_CHECKING or _coconut_type(X448) is _coconut_type else _coconut_checkable(X448)):  #586 (line in Coconut source)
                    _coconut_match_temp_62 = _coconut_match_data_fields(_coconut_match_temp_61, X448, 'X448', 0)  #586 (line in Coconut source)
                    if _coconut_match_temp_62 is not None:  #586 (line in Coconut source)
                        if not _coconut_match_kwargs:  #586 (line in Coconut source)
                            _coconut_match_check_5 = True  #586 (line in Coconut source)
            if _coconut_match_check_5:  #586 (line in Coconut source)

                return _coconut_tail_call_of(_Curve448.generateSecretKey().__fmap__)(_coconut_partial(_okp_pair, X448()))  #586 (line in Coconut source)



        if _coconut_match_check_5 is False:  #580 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def genOKP', _coconut_match_args, _coconut_match_kwargs)  #580 (line in Coconut source)




if TYPE_CHECKING:  #589 (line in Coconut source)
    def _okp_pair(crv: OKPCrv, secret: T.Any) -> OKPKeyParameters:  #589 (line in Coconut source)
        """Both parts of a key, from the secret one."""  #589 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_5() -> None:  #589 (line in Coconut source)
            if _coconut.isinstance(crv, Ed25519) or _coconut.isinstance(crv, Ed448) or _coconut.isinstance(crv, X25519) or _coconut.isinstance(crv, X448):  #589 (line in Coconut source)
                pass  #589 (line in Coconut source)
            else:  #589 (line in Coconut source)
                _coconut.match_must_be_total(crv)  #589 (line in Coconut source)
        if _coconut.isinstance(crv, Ed25519):  #592 (line in Coconut source)
            _coconut_case_k_0 = secret  #592 (line in Coconut source)
            return Ed25519Key(_Ed25519.toPublic(_coconut_case_k_0), Just(_coconut_case_k_0))  #592 (line in Coconut source)
        if _coconut.isinstance(crv, Ed448):  #593 (line in Coconut source)
            _coconut_case_k_1 = secret  #593 (line in Coconut source)
            return Ed448Key(_Ed448.toPublic(_coconut_case_k_1), Just(_coconut_case_k_1))  #593 (line in Coconut source)
        if _coconut.isinstance(crv, X25519):  #594 (line in Coconut source)
            _coconut_case_k_2 = secret  #594 (line in Coconut source)
            return X25519Key(_Curve25519.toPublic(_coconut_case_k_2), Just(_coconut_case_k_2))  #594 (line in Coconut source)
        if _coconut.isinstance(crv, X448):  #595 (line in Coconut source)
            _coconut_case_k_3 = secret  #595 (line in Coconut source)
            return X448Key(_Curve448.toPublic(_coconut_case_k_3), Just(_coconut_case_k_3))  #595 (line in Coconut source)


        raise _coconut.NotImplementedError  #589 (line in Coconut source)
else:  #589 (line in Coconut source)
    @_coconut_match_params('2 crv, secret', {"crv": 'OKPCrv', "secret": 'T.Any', "return": 'OKPKeyParameters'})  #589 (line in Coconut source)
    def _okp_pair(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #589 (line in Coconut source)
        """Both parts of a key, from the secret one."""  #589 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #589 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #589 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #589 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #589 (line in Coconut source)
        if not _coconut_match_check_6:  #592 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #592 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("k" in _coconut_match_kwargs)):  #592 (line in Coconut source)
                _coconut_match_temp_63 = _coconut_match_args[0]  #592 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("k")  #592 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_63, Ed25519 if TYPE_CHECKING or _coconut_type(Ed25519) is _coconut_type else _coconut_checkable(Ed25519)):  #592 (line in Coconut source)
                    _coconut_match_temp_65 = _coconut_match_data_fields(_coconut_match_temp_63, Ed25519, 'Ed25519', 0)  #592 (line in Coconut source)
                    _coconut_match_set_name_k = _coconut_match_temp_64  #592 (line in Coconut source)
                    if _coconut_match_temp_65 is not None:  #592 (line in Coconut source)
                        if not _coconut_match_kwargs:  #592 (line in Coconut source)
                            _coconut_match_check_6 = True  #592 (line in Coconut source)
            if _coconut_match_check_6:  #592 (line in Coconut source)
                k = _coconut_match_set_name_k  #592 (line in Coconut source)

                return Ed25519Key(_Ed25519.toPublic(k), Just(k))  #592 (line in Coconut source)

        if not _coconut_match_check_6:  #593 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #593 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("k" in _coconut_match_kwargs)):  #593 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_match_args[0]  #593 (line in Coconut source)
                _coconut_match_temp_67 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("k")  #593 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_66, Ed448 if TYPE_CHECKING or _coconut_type(Ed448) is _coconut_type else _coconut_checkable(Ed448)):  #593 (line in Coconut source)
                    _coconut_match_temp_68 = _coconut_match_data_fields(_coconut_match_temp_66, Ed448, 'Ed448', 0)  #593 (line in Coconut source)
                    _coconut_match_set_name_k = _coconut_match_temp_67  #593 (line in Coconut source)
                    if _coconut_match_temp_68 is not None:  #593 (line in Coconut source)
                        if not _coconut_match_kwargs:  #593 (line in Coconut source)
                            _coconut_match_check_6 = True  #593 (line in Coconut source)
            if _coconut_match_check_6:  #593 (line in Coconut source)
                k = _coconut_match_set_name_k  #593 (line in Coconut source)

                return Ed448Key(_Ed448.toPublic(k), Just(k))  #593 (line in Coconut source)

        if not _coconut_match_check_6:  #594 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #594 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("k" in _coconut_match_kwargs)):  #594 (line in Coconut source)
                _coconut_match_temp_69 = _coconut_match_args[0]  #594 (line in Coconut source)
                _coconut_match_temp_70 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("k")  #594 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_69, X25519 if TYPE_CHECKING or _coconut_type(X25519) is _coconut_type else _coconut_checkable(X25519)):  #594 (line in Coconut source)
                    _coconut_match_temp_71 = _coconut_match_data_fields(_coconut_match_temp_69, X25519, 'X25519', 0)  #594 (line in Coconut source)
                    _coconut_match_set_name_k = _coconut_match_temp_70  #594 (line in Coconut source)
                    if _coconut_match_temp_71 is not None:  #594 (line in Coconut source)
                        if not _coconut_match_kwargs:  #594 (line in Coconut source)
                            _coconut_match_check_6 = True  #594 (line in Coconut source)
            if _coconut_match_check_6:  #594 (line in Coconut source)
                k = _coconut_match_set_name_k  #594 (line in Coconut source)

                return X25519Key(_Curve25519.toPublic(k), Just(k))  #594 (line in Coconut source)

        if not _coconut_match_check_6:  #595 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #595 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("k" in _coconut_match_kwargs)):  #595 (line in Coconut source)
                _coconut_match_temp_72 = _coconut_match_args[0]  #595 (line in Coconut source)
                _coconut_match_temp_73 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("k")  #595 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_72, X448 if TYPE_CHECKING or _coconut_type(X448) is _coconut_type else _coconut_checkable(X448)):  #595 (line in Coconut source)
                    _coconut_match_temp_74 = _coconut_match_data_fields(_coconut_match_temp_72, X448, 'X448', 0)  #595 (line in Coconut source)
                    _coconut_match_set_name_k = _coconut_match_temp_73  #595 (line in Coconut source)
                    if _coconut_match_temp_74 is not None:  #595 (line in Coconut source)
                        if not _coconut_match_kwargs:  #595 (line in Coconut source)
                            _coconut_match_check_6 = True  #595 (line in Coconut source)
            if _coconut_match_check_6:  #595 (line in Coconut source)
                k = _coconut_match_set_name_k  #595 (line in Coconut source)

                return X448Key(_Curve448.toPublic(k), Just(k))  #595 (line in Coconut source)



        if _coconut_match_check_6 is False:  #589 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _okp_pair', _coconut_match_args, _coconut_match_kwargs)  #589 (line in Coconut source)




if TYPE_CHECKING:  #598 (line in Coconut source)
    @_coconut_tco  #598 (line in Coconut source)
    def genKeyMaterial(param: KeyMaterialGenParam) -> IO[KeyMaterial]:  #598 (line in Coconut source)
        """genKeyMaterial :: MonadRandom m => KeyMaterialGenParam -> m KeyMaterial"""  #598 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_6() -> None:  #598 (line in Coconut source)
            if _coconut.isinstance(param, ECGenParam) or _coconut.isinstance(param, RSAGenParam) or _coconut.isinstance(param, OctGenParam) or _coconut.isinstance(param, OKPGenParam):  #598 (line in Coconut source)
                pass  #598 (line in Coconut source)
            else:  #598 (line in Coconut source)
                _coconut.match_must_be_total(param)  #598 (line in Coconut source)
        if _coconut.isinstance(param, ECGenParam):  #601 (line in Coconut source)
            _coconut_case_crv_0 = param.crv  #601 (line in Coconut source)
            return genEC(_coconut_case_crv_0).__fmap__(ECKeyMaterial)  #601 (line in Coconut source)
        if _coconut.isinstance(param, RSAGenParam):  #602 (line in Coconut source)
            _coconut_case_size_0 = param.rsa_size  #602 (line in Coconut source)
            return genRSA(_coconut_case_size_0).__fmap__(RSAKeyMaterial)  #602 (line in Coconut source)
        if _coconut.isinstance(param, OctGenParam):  #603 (line in Coconut source)
            _coconut_case_size_1 = param.oct_size  #603 (line in Coconut source)
            return getRandomBytes(_coconut_case_size_1).__fmap__(  #604 (line in Coconut source)
                _coconut_base_compose(ScrubbedBytes, (OctKeyParameters, 0, False), (OctKeyMaterial, 0, False)))  #605 (line in Coconut source)
        if _coconut.isinstance(param, OKPGenParam):  #607 (line in Coconut source)
            _coconut_case_crv_1 = param.okp  #607 (line in Coconut source)
            return genOKP(_coconut_case_crv_1).__fmap__(OKPKeyMaterial)  #607 (line in Coconut source)


        # Keys from certificates and PEM files:


        raise _coconut.NotImplementedError  #598 (line in Coconut source)
else:  #598 (line in Coconut source)
    @_coconut_tco  #598 (line in Coconut source)
    @_coconut_match_params('1 param', {"param": 'KeyMaterialGenParam', "return": 'IO[KeyMaterial]'})  #598 (line in Coconut source)
    def genKeyMaterial(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #598 (line in Coconut source)
        """genKeyMaterial :: MonadRandom m => KeyMaterialGenParam -> m KeyMaterial"""  #598 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #598 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #598 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #598 (line in Coconut source)
        if not _coconut_match_check_7:  #601 (line in Coconut source)
            if _coconut_match_args_len == 1:  #601 (line in Coconut source)
                _coconut_match_temp_75 = _coconut_match_args[0]  #601 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_75, ECGenParam if TYPE_CHECKING or _coconut_type(ECGenParam) is _coconut_type else _coconut_checkable(ECGenParam)):  #601 (line in Coconut source)
                    _coconut_match_temp_76 = _coconut_match_temp_75 if _coconut_type(_coconut_match_temp_75) is ECGenParam and _coconut.len(_coconut_match_temp_75) == 1 else _coconut_match_data_fields(_coconut_match_temp_75, ECGenParam, 'ECGenParam', 1)  #601 (line in Coconut source)
                    if _coconut_match_temp_76 is not None:  #601 (line in Coconut source)
                        _coconut_match_set_name_crv = _coconut_match_temp_76[0]  #601 (line in Coconut source)
                        if not _coconut_match_kwargs:  #601 (line in Coconut source)
                            _coconut_match_check_7 = True  #601 (line in Coconut source)
            if _coconut_match_check_7:  #601 (line in Coconut source)
                crv = _coconut_match_set_name_crv  #601 (line in Coconut source)

                return _coconut_tail_call_of(genEC(crv).__fmap__)(ECKeyMaterial)  #601 (line in Coconut source)

        if not _coconut_match_check_7:  #602 (line in Coconut source)
            if _coconut_match_args_len == 1:  #602 (line in Coconut source)
                _coconut_match_temp_77 = _coconut_match_args[0]  #602 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_77, RSAGenParam if TYPE_CHECKING or _coconut_type(RSAGenParam) is _coconut_type else _coconut_checkable(RSAGenParam)):  #602 (line in Coconut source)
                    _coconut_match_temp_78 = _coconut_match_temp_77 if _coconut_type(_coconut_match_temp_77) is RSAGenParam and _coconut.len(_coconut_match_temp_77) == 1 else _coconut_match_data_fields(_coconut_match_temp_77, RSAGenParam, 'RSAGenParam', 1)  #602 (line in Coconut source)
                    if _coconut_match_temp_78 is not None:  #602 (line in Coconut source)
                        _coconut_match_set_name_size = _coconut_match_temp_78[0]  #602 (line in Coconut source)
                        if not _coconut_match_kwargs:  #602 (line in Coconut source)
                            _coconut_match_check_7 = True  #602 (line in Coconut source)
            if _coconut_match_check_7:  #602 (line in Coconut source)
                size = _coconut_match_set_name_size  #602 (line in Coconut source)

                return _coconut_tail_call_of(genRSA(size).__fmap__)(RSAKeyMaterial)  #602 (line in Coconut source)

        if not _coconut_match_check_7:  #603 (line in Coconut source)
            if _coconut_match_args_len == 1:  #603 (line in Coconut source)
                _coconut_match_temp_79 = _coconut_match_args[0]  #603 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_79, OctGenParam if TYPE_CHECKING or _coconut_type(OctGenParam) is _coconut_type else _coconut_checkable(OctGenParam)):  #603 (line in Coconut source)
                    _coconut_match_temp_80 = _coconut_match_temp_79 if _coconut_type(_coconut_match_temp_79) is OctGenParam and _coconut.len(_coconut_match_temp_79) == 1 else _coconut_match_data_fields(_coconut_match_temp_79, OctGenParam, 'OctGenParam', 1)  #603 (line in Coconut source)
                    if _coconut_match_temp_80 is not None:  #603 (line in Coconut source)
                        _coconut_match_set_name_size = _coconut_match_temp_80[0]  #603 (line in Coconut source)
                        if not _coconut_match_kwargs:  #603 (line in Coconut source)
                            _coconut_match_check_7 = True  #603 (line in Coconut source)
            if _coconut_match_check_7:  #603 (line in Coconut source)
                size = _coconut_match_set_name_size  #603 (line in Coconut source)

                return _coconut_tail_call_of(getRandomBytes(size).__fmap__)(_coconut_base_compose(  #604 (line in Coconut source)
                    ScrubbedBytes, (OctKeyParameters, 0, False), (OctKeyMaterial, 0, False)))  #605 (line in Coconut source)

        if not _coconut_match_check_7:  #607 (line in Coconut source)
            if _coconut_match_args_len == 1:  #607 (line in Coconut source)
                _coconut_match_temp_81 = _coconut_match_args[0]  #607 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_81, OKPGenParam if TYPE_CHECKING or _coconut_type(OKPGenParam) is _coconut_type else _coconut_checkable(OKPGenParam)):  #607 (line in Coconut source)
                    _coconut_match_temp_82 = _coconut_match_temp_81 if _coconut_type(_coconut_match_temp_81) is OKPGenParam and _coconut.len(_coconut_match_temp_81) == 1 else _coconut_match_data_fields(_coconut_match_temp_81, OKPGenParam, 'OKPGenParam', 1)  #607 (line in Coconut source)
                    if _coconut_match_temp_82 is not None:  #607 (line in Coconut source)
                        _coconut_match_set_name_crv = _coconut_match_temp_82[0]  #607 (line in Coconut source)
                        if not _coconut_match_kwargs:  #607 (line in Coconut source)
                            _coconut_match_check_7 = True  #607 (line in Coconut source)
            if _coconut_match_check_7:  #607 (line in Coconut source)
                crv = _coconut_match_set_name_crv  #607 (line in Coconut source)

                return _coconut_tail_call_of(genOKP(crv).__fmap__)(OKPKeyMaterial)  #607 (line in Coconut source)






        if _coconut_match_check_7 is False:  #598 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def genKeyMaterial', _coconut_match_args, _coconut_match_kwargs)  #598 (line in Coconut source)




_CRVS = {_curve_name(crv()): crv for crv in _CRV_NAMES}  #613 (line in Coconut source)


@_coconut_tco  #616 (line in Coconut source)
def ecParametersFromX509(  #616 (line in Coconut source)
    name: _ECC.CurveName,  #617 (line in Coconut source)
    b: bytes  #618 (line in Coconut source)
    ) -> Either[Error, ECKeyParameters]:  #619 (line in Coconut source)
    """ecParametersFromX509 :: (MonadError e m, AsError e) => PubKeyEC -> m ECKeyParameters"""  #620 (line in Coconut source)
    return _coconut_tail_call_of(_crv_of(name).__bind__)(lambda crv: _from_point(crv, decodePoint(curve(crv), b)))  #621 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ecParametersFromX509)  #616 (line in Coconut source)


if TYPE_CHECKING:  #624 (line in Coconut source)
    @_coconut_tco  #624 (line in Coconut source)
    def _from_point(crv: Crv, point: CryptoFailable[_ECC.AnyPoint]) -> Either[Error, ECKeyParameters]:  #624 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_7() -> None:  #624 (line in Coconut source)
            if _coconut.isinstance(point, _coconut.unhandled_data_type(CryptoPassed, 1)[0] or CryptoPassed) or _coconut.isinstance(point, _coconut.unhandled_data_type(CryptoFailed, 1)[0] or CryptoFailed):  #624 (line in Coconut source)
                pass  #624 (line in Coconut source)
            else:  #624 (line in Coconut source)
                _coconut.match_must_be_total(point)  #624 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, CryptoPassed, 'CryptoPassed', 1)  # type: _coconut_matched_fields  #629 (line in Coconut source)
        _coconut_case_fields_13 = _coconut_match_fields(None, CryptoFailed, 'CryptoFailed', 1)  # type: _coconut_matched_fields  #630 (line in Coconut source)
        if _coconut.isinstance(point, CryptoPassed):  #629 (line in Coconut source)
            q = _coconut.data_fields_tuple(_coconut.fields_of(CryptoPassed)(point))[0]  #629 (line in Coconut source)
            return Right(_ec_parameters(crv, q, nothing))  #629 (line in Coconut source)
        if _coconut.isinstance(point, CryptoFailed):  #630 (line in Coconut source)
            return Left(KeyMismatch("Invalid EC point"))  #630 (line in Coconut source)


        raise _coconut.NotImplementedError  #624 (line in Coconut source)
else:  #624 (line in Coconut source)
    @_coconut_tco  #624 (line in Coconut source)
    @_coconut_match_params('2 crv, point', {"crv": 'Crv', "point": 'CryptoFailable[_ECC.AnyPoint]', "return": 'Either[Error, ECKeyParameters]'})  #624 (line in Coconut source)
    def _from_point(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #624 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #624 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #624 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #624 (line in Coconut source)
        if not _coconut_match_check_8:  #629 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("crv" not in _coconut_match_kwargs):  #629 (line in Coconut source)
                _coconut_match_set_name_crv = _coconut_match_args[0]  #629 (line in Coconut source)
                _coconut_match_temp_83 = _coconut_match_args[1]  #629 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_83, CryptoPassed if TYPE_CHECKING or _coconut_type(CryptoPassed) is _coconut_type else _coconut_checkable(CryptoPassed)):  #629 (line in Coconut source)
                    _coconut_match_temp_84 = _coconut_match_fields(_coconut_match_temp_83, CryptoPassed, 'CryptoPassed', 1)  # type: _coconut_matched_fields  #629 (line in Coconut source)
                    if _coconut_match_temp_84 is not None:  #629 (line in Coconut source)
                        _coconut_match_set_name_q = _coconut_match_temp_84[0]  #629 (line in Coconut source)
                        if not _coconut_match_kwargs:  #629 (line in Coconut source)
                            _coconut_match_check_8 = True  #629 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_84 is None:  #629 (line in Coconut source)
                        _coconut_match_check_8 = None  #629 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_83, CryptoPassed, 'CryptoPassed', 1, ())  #629 (line in Coconut source)
            if _coconut_match_check_8:  #629 (line in Coconut source)
                crv = _coconut_match_set_name_crv  #629 (line in Coconut source)
                q = _coconut_match_set_name_q  #629 (line in Coconut source)

                return _coconut_tail_call_of(Right)(_ec_parameters(crv, q, nothing))  #629 (line in Coconut source)

        if not _coconut_match_check_8:  #630 (line in Coconut source)
            if _coconut_match_args_len == 2:  #630 (line in Coconut source)
                _coconut_match_temp_85 = _coconut_match_args[1]  #630 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_85, CryptoFailed if TYPE_CHECKING or _coconut_type(CryptoFailed) is _coconut_type else _coconut_checkable(CryptoFailed)):  #630 (line in Coconut source)
                    _coconut_match_temp_86 = _coconut_match_fields(_coconut_match_temp_85, CryptoFailed, 'CryptoFailed', 1)  # type: _coconut_matched_fields  #630 (line in Coconut source)
                    if _coconut_match_temp_86 is not None:  #630 (line in Coconut source)
                        if not _coconut_match_kwargs:  #630 (line in Coconut source)
                            _coconut_match_check_8 = True  #630 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_86 is None:  #630 (line in Coconut source)
                        _coconut_match_check_8 = None  #630 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_85, CryptoFailed, 'CryptoFailed', 1, ())  #630 (line in Coconut source)
            if _coconut_match_check_8:  #630 (line in Coconut source)

                return _coconut_tail_call_of(Left)(KeyMismatch("Invalid EC point"))  #630 (line in Coconut source)



        if not _coconut_match_check_8:  #624 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _from_point', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_8 is None and _coconut_match_left_out_4)  #624 (line in Coconut source)




@_coconut_tco  #633 (line in Coconut source)
def ecParametersFromX509Priv(  #633 (line in Coconut source)
    name: _ECC.CurveName,  #634 (line in Coconut source)
    d: int  #635 (line in Coconut source)
    ) -> Either[Error, ECKeyParameters]:  #636 (line in Coconut source)
    """ecParametersFromX509Priv :: (MonadError e m, AsError e) => PrivKeyEC -> m ECKeyParameters"""  #637 (line in Coconut source)
    return _coconut_tail_call_of(_crv_of(name).__fmap__)(  #638 (line in Coconut source)
        lambda crv: _ec_parameters(crv, pointBaseMul(curve(crv), d), Just(d)))  #639 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ecParametersFromX509Priv)  #633 (line in Coconut source)


@_coconut_tco  #643 (line in Coconut source)
def _crv_of(name: _ECC.CurveName) -> Either[Error, Crv]:  #643 (line in Coconut source)
    if name in _CRVS:  #644 (line in Coconut source)
        return _coconut_tail_call_of(Right)(_CRVS[name]())  #644 (line in Coconut source)
    return _coconut_tail_call_of(Left)(KeyMismatch("Unsupported curve"))  #644 (line in Coconut source)


# Signatures:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_crv_of)  #643 (line in Coconut source)


_EC_ALGS = {P_256: ES256(), P_384: ES384(), P_521: ES512(), Secp256k1: ES256K()}  #650 (line in Coconut source)


def curveAlgorithm(crv: Crv) -> Alg:  #653 (line in Coconut source)
    """The one algorithm that a curve is used with."""  #654 (line in Coconut source)
    return _EC_ALGS[type(crv)]  #655 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(curveAlgorithm)  #653 (line in Coconut source)


if TYPE_CHECKING:  #658 (line in Coconut source)
    @_coconut_tco  #658 (line in Coconut source)
    def _hash_of(alg: Alg) -> HashAlgorithm:  #658 (line in Coconut source)

        if (isinstance)(alg, (HS256, RS256, PS256, ES256, ES256K)):  #660 (line in Coconut source)
            return SHA256()  #660 (line in Coconut source)
        if (isinstance)(alg, (HS384, RS384, PS384, ES384)):  #661 (line in Coconut source)
            return SHA384()  #661 (line in Coconut source)
        return SHA512()  #662 (line in Coconut source)


else:  #658 (line in Coconut source)
    @_coconut_tco  #658 (line in Coconut source)
    @_coconut_match_params('0 alg', {"alg": 'Alg', "return": 'HashAlgorithm'})  #658 (line in Coconut source)
    def _hash_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #658 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #658 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #658 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #658 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #658 (line in Coconut source)
        if not _coconut_match_check_9:  #660 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #660 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("alg" in _coconut_match_kwargs)):  #660 (line in Coconut source)
                _coconut_match_temp_87 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("alg")  #660 (line in Coconut source)
                _coconut_match_set_name_alg = _coconut_match_temp_87  #660 (line in Coconut source)
                if not _coconut_match_kwargs:  #660 (line in Coconut source)
                    _coconut_match_check_9 = True  #660 (line in Coconut source)
            if _coconut_match_check_9:  #660 (line in Coconut source)
                alg = _coconut_match_set_name_alg  #660 (line in Coconut source)
                if (isinstance)(alg, (HS256, RS256, PS256, ES256, ES256K)):  #660 (line in Coconut source)

                    return _coconut_tail_call_of(SHA256)()  #660 (line in Coconut source)
                else:  #660 (line in Coconut source)
                    _coconut_match_check_9 = False  #660 (line in Coconut source)

        if not _coconut_match_check_9:  #661 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #661 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("alg" in _coconut_match_kwargs)):  #661 (line in Coconut source)
                _coconut_match_temp_88 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("alg")  #661 (line in Coconut source)
                _coconut_match_set_name_alg = _coconut_match_temp_88  #661 (line in Coconut source)
                if not _coconut_match_kwargs:  #661 (line in Coconut source)
                    _coconut_match_check_9 = True  #661 (line in Coconut source)
            if _coconut_match_check_9:  #661 (line in Coconut source)
                alg = _coconut_match_set_name_alg  #661 (line in Coconut source)
                if (isinstance)(alg, (HS384, RS384, PS384, ES384)):  #661 (line in Coconut source)

                    return _coconut_tail_call_of(SHA384)()  #661 (line in Coconut source)
                else:  #661 (line in Coconut source)
                    _coconut_match_check_9 = False  #661 (line in Coconut source)

        if not _coconut_match_check_9:  #662 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #662 (line in Coconut source)
            if _coconut_match_args_len == 1:  #662 (line in Coconut source)
                if not _coconut_match_kwargs:  #662 (line in Coconut source)
                    _coconut_match_check_9 = True  #662 (line in Coconut source)
            if _coconut_match_check_9:  #662 (line in Coconut source)

                return _coconut_tail_call_of(SHA512)()  #662 (line in Coconut source)



        if _coconut_match_check_9 is False:  #658 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _hash_of', _coconut_match_args, _coconut_match_kwargs)  #658 (line in Coconut source)




_HMAC, _PKCS, _WITH_PSS = (  #665 (line in Coconut source)
    (HS256, HS384, HS512), (RS256, RS384, RS512), (PS256, PS384, PS512))  #666 (line in Coconut source)


if TYPE_CHECKING:  #670 (line in Coconut source)
    def _key_type(key: KeyMaterial) -> str:  #670 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_8() -> None:  #670 (line in Coconut source)
            if _coconut.isinstance(key, ECKeyMaterial) or _coconut.isinstance(key, RSAKeyMaterial) or _coconut.isinstance(key, OctKeyMaterial) or _coconut.isinstance(key, OKPKeyMaterial):  #670 (line in Coconut source)
                pass  #670 (line in Coconut source)
            else:  #670 (line in Coconut source)
                _coconut.match_must_be_total(key)  #670 (line in Coconut source)
        if _coconut.isinstance(key, ECKeyMaterial):  #672 (line in Coconut source)
            _coconut_case_key_2 = key.ec  #672 (line in Coconut source)
            return f"ECDSA ({show(_coconut_case_key_2.ecCrv)})"  #672 (line in Coconut source)
        if _coconut.isinstance(key, RSAKeyMaterial):  #673 (line in Coconut source)
            return "RSA"  #673 (line in Coconut source)
        if _coconut.isinstance(key, OctKeyMaterial):  #674 (line in Coconut source)
            return "symmetric"  #674 (line in Coconut source)
        if _coconut.isinstance(key, OKPKeyMaterial):  #675 (line in Coconut source)
            return "OKP"  #675 (line in Coconut source)


        raise _coconut.NotImplementedError  #670 (line in Coconut source)
else:  #670 (line in Coconut source)
    @_coconut_match_params('1 key', {"key": 'KeyMaterial', "return": 'str'})  #670 (line in Coconut source)
    def _key_type(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #670 (line in Coconut source)

        _coconut_match_check_10 = False  # type: _coconut.bool  #670 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #670 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #670 (line in Coconut source)
        if not _coconut_match_check_10:  #672 (line in Coconut source)
            if _coconut_match_args_len == 1:  #672 (line in Coconut source)
                _coconut_match_temp_89 = _coconut_match_args[0]  #672 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_89, ECKeyMaterial if TYPE_CHECKING or _coconut_type(ECKeyMaterial) is _coconut_type else _coconut_checkable(ECKeyMaterial)):  #672 (line in Coconut source)
                    _coconut_match_temp_90 = _coconut_match_temp_89 if _coconut_type(_coconut_match_temp_89) is ECKeyMaterial and _coconut.len(_coconut_match_temp_89) == 1 else _coconut_match_data_fields(_coconut_match_temp_89, ECKeyMaterial, 'ECKeyMaterial', 1)  #672 (line in Coconut source)
                    if _coconut_match_temp_90 is not None:  #672 (line in Coconut source)
                        _coconut_match_set_name_key = _coconut_match_temp_90[0]  #672 (line in Coconut source)
                        if not _coconut_match_kwargs:  #672 (line in Coconut source)
                            _coconut_match_check_10 = True  #672 (line in Coconut source)
            if _coconut_match_check_10:  #672 (line in Coconut source)
                key = _coconut_match_set_name_key  #672 (line in Coconut source)

                return f"ECDSA ({show(key.ecCrv)})"  #672 (line in Coconut source)

        if not _coconut_match_check_10:  #673 (line in Coconut source)
            if _coconut_match_args_len == 1:  #673 (line in Coconut source)
                _coconut_match_temp_91 = _coconut_match_args[0]  #673 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_91, RSAKeyMaterial if TYPE_CHECKING or _coconut_type(RSAKeyMaterial) is _coconut_type else _coconut_checkable(RSAKeyMaterial)):  #673 (line in Coconut source)
                    _coconut_match_temp_92 = _coconut_match_temp_91 if _coconut_type(_coconut_match_temp_91) is RSAKeyMaterial and _coconut.len(_coconut_match_temp_91) == 1 else _coconut_match_data_fields(_coconut_match_temp_91, RSAKeyMaterial, 'RSAKeyMaterial', 1)  #673 (line in Coconut source)
                    if _coconut_match_temp_92 is not None:  #673 (line in Coconut source)
                        if not _coconut_match_kwargs:  #673 (line in Coconut source)
                            _coconut_match_check_10 = True  #673 (line in Coconut source)
            if _coconut_match_check_10:  #673 (line in Coconut source)

                return "RSA"  #673 (line in Coconut source)

        if not _coconut_match_check_10:  #674 (line in Coconut source)
            if _coconut_match_args_len == 1:  #674 (line in Coconut source)
                _coconut_match_temp_93 = _coconut_match_args[0]  #674 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_93, OctKeyMaterial if TYPE_CHECKING or _coconut_type(OctKeyMaterial) is _coconut_type else _coconut_checkable(OctKeyMaterial)):  #674 (line in Coconut source)
                    _coconut_match_temp_94 = _coconut_match_temp_93 if _coconut_type(_coconut_match_temp_93) is OctKeyMaterial and _coconut.len(_coconut_match_temp_93) == 1 else _coconut_match_data_fields(_coconut_match_temp_93, OctKeyMaterial, 'OctKeyMaterial', 1)  #674 (line in Coconut source)
                    if _coconut_match_temp_94 is not None:  #674 (line in Coconut source)
                        if not _coconut_match_kwargs:  #674 (line in Coconut source)
                            _coconut_match_check_10 = True  #674 (line in Coconut source)
            if _coconut_match_check_10:  #674 (line in Coconut source)

                return "symmetric"  #674 (line in Coconut source)

        if not _coconut_match_check_10:  #675 (line in Coconut source)
            if _coconut_match_args_len == 1:  #675 (line in Coconut source)
                _coconut_match_temp_95 = _coconut_match_args[0]  #675 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_95, OKPKeyMaterial if TYPE_CHECKING or _coconut_type(OKPKeyMaterial) is _coconut_type else _coconut_checkable(OKPKeyMaterial)):  #675 (line in Coconut source)
                    _coconut_match_temp_96 = _coconut_match_temp_95 if _coconut_type(_coconut_match_temp_95) is OKPKeyMaterial and _coconut.len(_coconut_match_temp_95) == 1 else _coconut_match_data_fields(_coconut_match_temp_95, OKPKeyMaterial, 'OKPKeyMaterial', 1)  #675 (line in Coconut source)
                    if _coconut_match_temp_96 is not None:  #675 (line in Coconut source)
                        if not _coconut_match_kwargs:  #675 (line in Coconut source)
                            _coconut_match_check_10 = True  #675 (line in Coconut source)
            if _coconut_match_check_10:  #675 (line in Coconut source)

                return "OKP"  #675 (line in Coconut source)



        if _coconut_match_check_10 is False:  #670 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _key_type', _coconut_match_args, _coconut_match_kwargs)  #670 (line in Coconut source)




@_coconut_tco  #678 (line in Coconut source)
def _mismatched(alg: Alg, key: KeyMaterial) -> Error:  #678 (line in Coconut source)
    return _coconut_tail_call_of(AlgorithmMismatch)(f"{show(alg)} cannot be used with {_key_type(key)} key")  #679 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mismatched)  #678 (line in Coconut source)


if TYPE_CHECKING:  #682 (line in Coconut source)
    @_coconut_tco  #682 (line in Coconut source)
    def _hmac(alg: Alg, key: OctKeyParameters, message: bytes) -> Either[Error, bytes]:  #682 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_9() -> None:  #682 (line in Coconut source)
            if _coconut.isinstance(key, OctKeyParameters):  #682 (line in Coconut source)
                pass  #682 (line in Coconut source)
            else:  #682 (line in Coconut source)
                _coconut.match_must_be_total(key)  #682 (line in Coconut source)
        if _coconut.isinstance(key, OctKeyParameters):  #684 (line in Coconut source)
            k = key.octK  #685 (line in Coconut source)
            _coconut_where_hash__0 = _hash_of(alg)  #689 (line in Coconut source)


            return (Left(KeySizeTooSmall())  #685 (line in Coconut source)
                if len(k) < hashDigestSize(_coconut_where_hash__0)  #686 (line in Coconut source)
                else Right(bytes(hmac(_coconut_where_hash__0, k, message))))  #687 (line in Coconut source)

        raise _coconut.NotImplementedError  #682 (line in Coconut source)
else:  #682 (line in Coconut source)
    @_coconut_tco  #682 (line in Coconut source)
    @_coconut_match_params('2 alg, key, message', {"alg": 'Alg', "key": 'OctKeyParameters', "message": 'bytes', "return": 'Either[Error, bytes]'})  #682 (line in Coconut source)
    def _hmac(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #682 (line in Coconut source)

        _coconut_match_check_11 = False  # type: _coconut.bool  #682 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #682 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #682 (line in Coconut source)
        if not _coconut_match_check_11:  #684 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("alg" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("message" in _coconut_match_kwargs)):  #684 (line in Coconut source)
                _coconut_match_set_name_alg = _coconut_match_args[0]  #684 (line in Coconut source)
                _coconut_match_temp_97 = _coconut_match_args[1]  #684 (line in Coconut source)
                _coconut_match_temp_98 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("message")  #684 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_97, OctKeyParameters if TYPE_CHECKING or _coconut_type(OctKeyParameters) is _coconut_type else _coconut_checkable(OctKeyParameters)):  #684 (line in Coconut source)
                    _coconut_match_temp_99 = _coconut_match_temp_97 if _coconut_type(_coconut_match_temp_97) is OctKeyParameters and _coconut.len(_coconut_match_temp_97) == 1 else _coconut_match_data_fields(_coconut_match_temp_97, OctKeyParameters, 'OctKeyParameters', 1)  #684 (line in Coconut source)
                    _coconut_match_set_name_message = _coconut_match_temp_98  #684 (line in Coconut source)
                    if _coconut_match_temp_99 is not None:  #684 (line in Coconut source)
                        _coconut_match_set_name_k = _coconut_match_temp_99[0]  #684 (line in Coconut source)
                        if not _coconut_match_kwargs:  #684 (line in Coconut source)
                            _coconut_match_check_11 = True  #684 (line in Coconut source)
            if _coconut_match_check_11:  #684 (line in Coconut source)
                alg = _coconut_match_set_name_alg  #684 (line in Coconut source)
                k = _coconut_match_set_name_k  #684 (line in Coconut source)
                message = _coconut_match_set_name_message  #684 (line in Coconut source)

                _coconut_where_hash__0 = _hash_of(alg)  #689 (line in Coconut source)


                if len(k) < hashDigestSize(_coconut_where_hash__0):  #686 (line in Coconut source)
                    return _coconut_tail_call_of(Left)(KeySizeTooSmall())  #685 (line in Coconut source)
                return _coconut_tail_call_of(Right)(bytes(hmac(_coconut_where_hash__0, k, message)))  #687 (line in Coconut source)


        if _coconut_match_check_11 is False:  #682 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _hmac', _coconut_match_args, _coconut_match_kwargs)  #682 (line in Coconut source)




@_coconut_tco  #692 (line in Coconut source)
def _rsa_signed(result: Either[_RSATypes.Error, bytes]) -> JOSE[bytes]:  #692 (line in Coconut source)
    _coconut_case_match_to_0 = result  #693 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #694 (line in Coconut source)
    if TYPE_CHECKING:  #694 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #694 (line in Coconut source)
        _coconut_match_set_name_signature = _coconut.unmatched  #694 (line in Coconut source)
        signature = _coconut.unmatched  #694 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #694 (line in Coconut source)
        _coconut_match_temp_100 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #694 (line in Coconut source)
        if _coconut_match_temp_100 is not None:  #694 (line in Coconut source)
            _coconut_match_set_name_signature = _coconut_match_temp_100[0]  #694 (line in Coconut source)
            _coconut_case_match_check_0 = True  #694 (line in Coconut source)
    if _coconut_case_match_check_0:  #694 (line in Coconut source)
        signature = _coconut_match_set_name_signature  #694 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #694 (line in Coconut source)
        return _coconut_tail_call_of(JOSE.__pure__)(signature)  #695 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #696 (line in Coconut source)
        if TYPE_CHECKING:  #696 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #696 (line in Coconut source)
            _coconut_match_set_name_err = _coconut.unmatched  #696 (line in Coconut source)
            err = _coconut.unmatched  #696 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #696 (line in Coconut source)
            _coconut_match_temp_101 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #696 (line in Coconut source)
            if _coconut_match_temp_101 is not None:  #696 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_match_temp_101[0]  #696 (line in Coconut source)
                _coconut_case_match_check_0 = True  #696 (line in Coconut source)
        if _coconut_case_match_check_0:  #696 (line in Coconut source)
            err = _coconut_match_set_name_err  #696 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #696 (line in Coconut source)
            return _coconut_tail_call_of(failing)(RSAError(err))  #697 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #693 (line in Coconut source)
        if TYPE_CHECKING:  #693 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #693 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #693 (line in Coconut source)
                _coconut.match_already_handled()  #693 (line in Coconut source)
            else:  #693 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #693 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #693 (line in Coconut source)
            assert not _coconut.isinstance(result, (_coconut.unhandled_data_type(Right, 1)[0] or Right, _coconut.unhandled_data_type(Left, 1)[0] or Left))  #693 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rsa_signed)  #692 (line in Coconut source)


@do  #700 (line in Coconut source)
@_coconut_lazy_annotated  #701 (line in Coconut source)
async def _sign_ec(  #701 (line in Coconut source)
    key: ECKeyParameters,  #702 (line in Coconut source)
    hash_: HashAlgorithm,  #703 (line in Coconut source)
    message: bytes  #704 (line in Coconut source)
    ) -> JOSE[bytes]:  #705 (line in Coconut source)
    d = await hoistEither(  #706 (line in Coconut source)
        maybe(Left(KeyMismatch("not an EC private key")), Right, key.ecD))  #707 (line in Coconut source)
    signature = await liftIO(  #709 (line in Coconut source)
        _ECDSA.sign(_ECDSA.PrivateKey(curve(key.ecCrv), d), hash_, message))  #710 (line in Coconut source)
    size = _coordinate_bytes(key.ecCrv)  #712 (line in Coconut source)
    return pure(  #713 (line in Coconut source)
        signature.sign_r.to_bytes(size, "big") + signature.sign_s.to_bytes(size, "big"))  #714 (line in Coconut source)



@do  #718 (line in Coconut source)
@_coconut_lazy_annotated  #719 (line in Coconut source)
async def _sign_rsa(alg: Alg, key: RSAKeyParameters, message: bytes) -> JOSE[bytes]:  #719 (line in Coconut source)
    private = await hoistEither(rsaPrivateKey(key))  #720 (line in Coconut source)
    return (bind)(liftIO(  #721 (line in Coconut source)
        _PKCS15.signSafer(Just(_hash_of(alg)), private, message)  #722 (line in Coconut source)
        if (isinstance)(alg, _PKCS)  #723 (line in Coconut source)
        else _PSS.signSafer(_PSS.defaultPSSParams(_hash_of(alg)), private, message)),  #724 (line in Coconut source)
        _rsa_signed)  #725 (line in Coconut source)



if TYPE_CHECKING:  #728 (line in Coconut source)
    @_coconut_tco  #728 (line in Coconut source)
    def _sign_okp(key: OKPKeyParameters, message: bytes) -> Either[Error, bytes]:  #728 (line in Coconut source)

        _coconut_case_fields_14 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #730 (line in Coconut source)
        _coconut_case_fields_15 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #732 (line in Coconut source)
        if _coconut.isinstance(key, Ed25519Key) and _coconut.isinstance(key.ed25519_secret, Just) and _coconut.bool():  #730 (line in Coconut source)
            _coconut_case_public_0 = key.ed25519_public  #730 (line in Coconut source)
            _coconut_case_secret_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(key.ed25519_secret))[0]  #730 (line in Coconut source)
            return Right(bytes(_Ed25519.sign(_coconut_case_secret_0, _coconut_case_public_0, message)))  #731 (line in Coconut source)
        if _coconut.isinstance(key, Ed448Key) and _coconut.isinstance(key.ed448_secret, Just) and _coconut.bool():  #732 (line in Coconut source)
            _coconut_case_public_1 = key.ed448_public  #732 (line in Coconut source)
            _coconut_case_secret_1 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(key.ed448_secret))[0]  #732 (line in Coconut source)
            return Right(bytes(_Ed448.sign(_coconut_case_secret_1, _coconut_case_public_1, message)))  #733 (line in Coconut source)
        _coconut_case_key_3 = _coconut_sentinel  #734 (line in Coconut source)
        if (isinstance)(_coconut_case_key_3, (Ed25519Key, Ed448Key)):  #734 (line in Coconut source)
            return Left(KeyMismatch("not a private key"))  #735 (line in Coconut source)
        return Left(KeyMismatch("not an EdDSA key"))  #736 (line in Coconut source)


else:  #728 (line in Coconut source)
    @_coconut_tco  #728 (line in Coconut source)
    @_coconut_match_params('0 key, message', {"key": 'OKPKeyParameters', "message": 'bytes', "return": 'Either[Error, bytes]'})  #728 (line in Coconut source)
    def _sign_okp(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #728 (line in Coconut source)

        _coconut_match_check_12 = False  # type: _coconut.bool  #728 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #728 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #728 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #728 (line in Coconut source)
        if not TYPE_CHECKING:  #728 (line in Coconut source)
            _coconut_match_temp_102 = _coconut_sentinel  #728 (line in Coconut source)
        if not _coconut_match_check_12:  #730 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #730 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("message" in _coconut_match_kwargs)):  #730 (line in Coconut source)
                _coconut_match_temp_103 = _coconut_match_args[0]  #730 (line in Coconut source)
                _coconut_match_temp_104 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("message")  #730 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_103, Ed25519Key if TYPE_CHECKING or _coconut_type(Ed25519Key) is _coconut_type else _coconut_checkable(Ed25519Key)):  #730 (line in Coconut source)
                    _coconut_match_temp_105 = _coconut_match_temp_103 if _coconut_type(_coconut_match_temp_103) is Ed25519Key and _coconut.len(_coconut_match_temp_103) == 2 else _coconut_match_data_fields(_coconut_match_temp_103, Ed25519Key, 'Ed25519Key', 2)  #730 (line in Coconut source)
                    _coconut_match_set_name_message = _coconut_match_temp_104  #730 (line in Coconut source)
                    if _coconut_match_temp_105 is not None:  #730 (line in Coconut source)
                        _coconut_match_set_name_public = _coconut_match_temp_105[0]  #730 (line in Coconut source)
                        _coconut_match_temp_106 = _coconut_match_temp_105[1]  #730 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_106, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #730 (line in Coconut source)
                            _coconut_match_temp_102 = _coconut_match_fields(_coconut_match_temp_106, Just, 'Just', 1)  # type: _coconut_matched_fields  #730 (line in Coconut source)
                            if _coconut_match_temp_102 is not None:  #730 (line in Coconut source)
                                _coconut_match_set_name_secret = _coconut_match_temp_102[0]  #730 (line in Coconut source)
                                if not _coconut_match_kwargs:  #730 (line in Coconut source)
                                    _coconut_match_check_12 = True  #730 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_102 is None:  #730 (line in Coconut source)
                                _coconut_match_check_12 = None  #730 (line in Coconut source)
                                _coconut_match_left_out_5 = (_coconut_match_temp_106, Just, 'Just', 1, ())  #730 (line in Coconut source)
            if _coconut_match_check_12:  #730 (line in Coconut source)
                public = _coconut_match_set_name_public  #730 (line in Coconut source)
                secret = _coconut_match_set_name_secret  #730 (line in Coconut source)
                message = _coconut_match_set_name_message  #730 (line in Coconut source)

                return _coconut_tail_call_of(Right)(bytes(_Ed25519.sign(secret, public, message)))  #731 (line in Coconut source)

        if not _coconut_match_check_12:  #732 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #732 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("message" in _coconut_match_kwargs)):  #732 (line in Coconut source)
                _coconut_match_temp_107 = _coconut_match_args[0]  #732 (line in Coconut source)
                _coconut_match_temp_108 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("message")  #732 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_107, Ed448Key if TYPE_CHECKING or _coconut_type(Ed448Key) is _coconut_type else _coconut_checkable(Ed448Key)):  #732 (line in Coconut source)
                    _coconut_match_temp_109 = _coconut_match_temp_107 if _coconut_type(_coconut_match_temp_107) is Ed448Key and _coconut.len(_coconut_match_temp_107) == 2 else _coconut_match_data_fields(_coconut_match_temp_107, Ed448Key, 'Ed448Key', 2)  #732 (line in Coconut source)
                    _coconut_match_set_name_message = _coconut_match_temp_108  #732 (line in Coconut source)
                    if _coconut_match_temp_109 is not None:  #732 (line in Coconut source)
                        _coconut_match_set_name_public = _coconut_match_temp_109[0]  #732 (line in Coconut source)
                        _coconut_match_temp_110 = _coconut_match_temp_109[1]  #732 (line in Coconut source)
                        if (not TYPE_CHECKING and _coconut_match_temp_102 is _coconut_match_temp_110 or _coconut.isinstance(_coconut_match_temp_110, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #732 (line in Coconut source)
                            _coconut_match_temp_111 = _coconut_match_fields(_coconut_match_temp_110, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_102 is not _coconut_match_temp_110 else _coconut_match_temp_110  # type: _coconut_matched_fields  #732 (line in Coconut source)
                            if _coconut_match_temp_111 is not None:  #732 (line in Coconut source)
                                _coconut_match_set_name_secret = _coconut_match_temp_111[0]  #732 (line in Coconut source)
                                if not _coconut_match_kwargs:  #732 (line in Coconut source)
                                    _coconut_match_check_12 = True  #732 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_111 is None:  #732 (line in Coconut source)
                                _coconut_match_check_12 = None  #732 (line in Coconut source)
                                _coconut_match_left_out_5 = (_coconut_match_temp_110, Just, 'Just', 1, ())  #732 (line in Coconut source)
            if _coconut_match_check_12:  #732 (line in Coconut source)
                public = _coconut_match_set_name_public  #732 (line in Coconut source)
                secret = _coconut_match_set_name_secret  #732 (line in Coconut source)
                message = _coconut_match_set_name_message  #732 (line in Coconut source)

                return _coconut_tail_call_of(Right)(bytes(_Ed448.sign(secret, public, message)))  #733 (line in Coconut source)

        if not _coconut_match_check_12:  #734 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #734 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("key" not in _coconut_match_kwargs):  #734 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_args[0]  #734 (line in Coconut source)
                if not _coconut_match_kwargs:  #734 (line in Coconut source)
                    _coconut_match_check_12 = True  #734 (line in Coconut source)
            if _coconut_match_check_12:  #734 (line in Coconut source)
                key = _coconut_match_set_name_key  #734 (line in Coconut source)
                if (isinstance)(key, (Ed25519Key, Ed448Key)):  #734 (line in Coconut source)

                    return _coconut_tail_call_of(Left)(KeyMismatch("not a private key"))  #735 (line in Coconut source)
                else:  #734 (line in Coconut source)
                    _coconut_match_check_12 = False  #734 (line in Coconut source)

        if not _coconut_match_check_12:  #736 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #736 (line in Coconut source)
            if _coconut_match_args_len == 2:  #736 (line in Coconut source)
                if not _coconut_match_kwargs:  #736 (line in Coconut source)
                    _coconut_match_check_12 = True  #736 (line in Coconut source)
            if _coconut_match_check_12:  #736 (line in Coconut source)

                return _coconut_tail_call_of(Left)(KeyMismatch("not an EdDSA key"))  #736 (line in Coconut source)



        if not _coconut_match_check_12:  #728 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _sign_okp', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_12 is None and _coconut_match_left_out_5)  #728 (line in Coconut source)




if TYPE_CHECKING:  #739 (line in Coconut source)
    @_coconut_tco  #739 (line in Coconut source)
    def sign(alg: Alg, key: KeyMaterial, message: bytes) -> JOSE[bytes]:  #739 (line in Coconut source)
        """
    sign :: (MonadRandom m, MonadError e m, AsError e) => Alg -> KeyMaterial -> ByteString -> m ByteString
    """  #739 (line in Coconut source)

        _coconut_case_fields_16 = _coconut_match_fields(None, Unsecured, 'Unsecured', 0)  # type: _coconut_matched_fields  #744 (line in Coconut source)
        _coconut_case_fields_17 = _coconut_match_fields(None, EdDSA, 'EdDSA', 0)  # type: _coconut_matched_fields  #751 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(Unsecured, _coconut.typing.cast(Unsecured, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #744 (line in Coconut source)
        if _coconut.is_instance(alg, _coconut_case_instance_4):  #744 (line in Coconut source)
            return JOSE.__pure__(b"")  #744 (line in Coconut source)
        if _coconut.isinstance(key, ECKeyMaterial):  #745 (line in Coconut source)
            _coconut_case_key_4 = key.ec  #745 (line in Coconut source)
            if alg == curveAlgorithm(_coconut_case_key_4.ecCrv):  #745 (line in Coconut source)
                return _sign_ec(_coconut_case_key_4, _hash_of(alg), message)  #746 (line in Coconut source)
        if _coconut.isinstance(key, RSAKeyMaterial) and _coconut.bool():  #747 (line in Coconut source)
            _coconut_case_alg_0 = _coconut_sentinel  #747 (line in Coconut source)
            _coconut_case_key_5 = key.rsa  #747 (line in Coconut source)
            return _sign_rsa(_coconut_case_alg_0, _coconut_case_key_5, message)  #748 (line in Coconut source)
        _coconut_case_instance_5 = _coconut.instance_of(_HMAC, _coconut.typing.cast(_HMAC, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #749 (line in Coconut source)
        if _coconut.is_instance(alg, _coconut_case_instance_5) and _coconut.isinstance(key, OctKeyMaterial):  #749 (line in Coconut source)
            _coconut_case_alg_1 = alg  #749 (line in Coconut source)
            _coconut_case_key_6 = key.oct  #749 (line in Coconut source)
            return hoistEither(_hmac(_coconut_case_alg_1, _coconut_case_key_6, message))  #750 (line in Coconut source)
        _coconut_case_instance_6 = _coconut.instance_of(EdDSA, _coconut.typing.cast(EdDSA, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #751 (line in Coconut source)
        if _coconut.is_instance(alg, _coconut_case_instance_6) and _coconut.isinstance(key, OKPKeyMaterial):  #751 (line in Coconut source)
            _coconut_case_key_7 = key.okp  #751 (line in Coconut source)
            return hoistEither(_sign_okp(_coconut_case_key_7, message))  #751 (line in Coconut source)
        _coconut_case_alg_2 = _coconut_case_key_8 = _coconut_sentinel  #752 (line in Coconut source)
        return failing(_mismatched(_coconut_case_alg_2, _coconut_case_key_8))  #752 (line in Coconut source)


else:  #739 (line in Coconut source)
    @_coconut_tco  #739 (line in Coconut source)
    @_coconut_match_params('0 alg, key, message', {"alg": 'Alg', "key": 'KeyMaterial', "message": 'bytes', "return": 'JOSE[bytes]'})  #739 (line in Coconut source)
    def sign(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #739 (line in Coconut source)
        """
    sign :: (MonadRandom m, MonadError e m, AsError e) => Alg -> KeyMaterial -> ByteString -> m ByteString
    """  #739 (line in Coconut source)

        _coconut_match_check_13 = False  # type: _coconut.bool  #739 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #739 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #739 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #739 (line in Coconut source)
        if not _coconut_match_check_13:  #744 (line in Coconut source)
            if _coconut_match_args_len == 3:  #744 (line in Coconut source)
                _coconut_match_temp_112 = _coconut_match_args[0]  #744 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_112, Unsecured if TYPE_CHECKING or _coconut_type(Unsecured) is _coconut_type else _coconut_checkable(Unsecured)):  #744 (line in Coconut source)
                    _coconut_match_temp_113 = _coconut_match_fields(_coconut_match_temp_112, Unsecured, 'Unsecured', 0)  # type: _coconut_matched_fields  #744 (line in Coconut source)
                    if _coconut_match_temp_113 is not None:  #744 (line in Coconut source)
                        if not _coconut_match_kwargs:  #744 (line in Coconut source)
                            _coconut_match_check_13 = True  #744 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_113 is None:  #744 (line in Coconut source)
                        _coconut_match_check_13 = None  #744 (line in Coconut source)
                        _coconut_match_left_out_6 = (_coconut_match_temp_112, Unsecured, 'Unsecured', 0, ())  #744 (line in Coconut source)
            if _coconut_match_check_13:  #744 (line in Coconut source)

                return _coconut_tail_call_of(JOSE.__pure__)(b"")  #744 (line in Coconut source)

        if not _coconut_match_check_13:  #745 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #745 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("alg" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("message" in _coconut_match_kwargs)):  #745 (line in Coconut source)
                _coconut_match_set_name_alg = _coconut_match_args[0]  #745 (line in Coconut source)
                _coconut_match_temp_114 = _coconut_match_args[1]  #745 (line in Coconut source)
                _coconut_match_temp_115 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("message")  #745 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_114, ECKeyMaterial if TYPE_CHECKING or _coconut_type(ECKeyMaterial) is _coconut_type else _coconut_checkable(ECKeyMaterial)):  #745 (line in Coconut source)
                    _coconut_match_temp_116 = _coconut_match_temp_114 if _coconut_type(_coconut_match_temp_114) is ECKeyMaterial and _coconut.len(_coconut_match_temp_114) == 1 else _coconut_match_data_fields(_coconut_match_temp_114, ECKeyMaterial, 'ECKeyMaterial', 1)  #745 (line in Coconut source)
                    _coconut_match_set_name_message = _coconut_match_temp_115  #745 (line in Coconut source)
                    if _coconut_match_temp_116 is not None:  #745 (line in Coconut source)
                        _coconut_match_set_name_key = _coconut_match_temp_116[0]  #745 (line in Coconut source)
                        if not _coconut_match_kwargs:  #745 (line in Coconut source)
                            _coconut_match_check_13 = True  #745 (line in Coconut source)
            if _coconut_match_check_13:  #745 (line in Coconut source)
                alg = _coconut_match_set_name_alg  #745 (line in Coconut source)
                key = _coconut_match_set_name_key  #745 (line in Coconut source)
                message = _coconut_match_set_name_message  #745 (line in Coconut source)
                if alg == curveAlgorithm(key.ecCrv):  #745 (line in Coconut source)

                    return _coconut_tail_call_of(_sign_ec)(key, _hash_of(alg), message)  #746 (line in Coconut source)
                else:  #745 (line in Coconut source)
                    _coconut_match_check_13 = False  #745 (line in Coconut source)

        if not _coconut_match_check_13:  #747 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #747 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("alg" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("message" in _coconut_match_kwargs)):  #747 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], (_PKCS + _WITH_PSS)):  #747 (line in Coconut source)
                    _coconut_match_set_name_alg = _coconut_match_args[0]  #747 (line in Coconut source)
                    _coconut_match_temp_117 = _coconut_match_args[1]  #747 (line in Coconut source)
                    _coconut_match_temp_118 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("message")  #747 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_117, RSAKeyMaterial if TYPE_CHECKING or _coconut_type(RSAKeyMaterial) is _coconut_type else _coconut_checkable(RSAKeyMaterial)):  #747 (line in Coconut source)
                        _coconut_match_temp_119 = _coconut_match_temp_117 if _coconut_type(_coconut_match_temp_117) is RSAKeyMaterial and _coconut.len(_coconut_match_temp_117) == 1 else _coconut_match_data_fields(_coconut_match_temp_117, RSAKeyMaterial, 'RSAKeyMaterial', 1)  #747 (line in Coconut source)
                        _coconut_match_set_name_message = _coconut_match_temp_118  #747 (line in Coconut source)
                        if _coconut_match_temp_119 is not None:  #747 (line in Coconut source)
                            _coconut_match_set_name_key = _coconut_match_temp_119[0]  #747 (line in Coconut source)
                            if not _coconut_match_kwargs:  #747 (line in Coconut source)
                                _coconut_match_check_13 = True  #747 (line in Coconut source)
            if _coconut_match_check_13:  #747 (line in Coconut source)
                alg = _coconut_match_set_name_alg  #747 (line in Coconut source)
                key = _coconut_match_set_name_key  #747 (line in Coconut source)
                message = _coconut_match_set_name_message  #747 (line in Coconut source)

                return _coconut_tail_call_of(_sign_rsa)(alg, key, message)  #748 (line in Coconut source)

        if not _coconut_match_check_13:  #749 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #749 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("alg" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("message" in _coconut_match_kwargs)):  #749 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], _HMAC):  #749 (line in Coconut source)
                    _coconut_match_set_name_alg = _coconut_match_args[0]  #749 (line in Coconut source)
                    _coconut_match_temp_120 = _coconut_match_args[1]  #749 (line in Coconut source)
                    _coconut_match_temp_121 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("message")  #749 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_120, OctKeyMaterial if TYPE_CHECKING or _coconut_type(OctKeyMaterial) is _coconut_type else _coconut_checkable(OctKeyMaterial)):  #749 (line in Coconut source)
                        _coconut_match_temp_122 = _coconut_match_temp_120 if _coconut_type(_coconut_match_temp_120) is OctKeyMaterial and _coconut.len(_coconut_match_temp_120) == 1 else _coconut_match_data_fields(_coconut_match_temp_120, OctKeyMaterial, 'OctKeyMaterial', 1)  #749 (line in Coconut source)
                        _coconut_match_set_name_message = _coconut_match_temp_121  #749 (line in Coconut source)
                        if _coconut_match_temp_122 is not None:  #749 (line in Coconut source)
                            _coconut_match_set_name_key = _coconut_match_temp_122[0]  #749 (line in Coconut source)
                            if not _coconut_match_kwargs:  #749 (line in Coconut source)
                                _coconut_match_check_13 = True  #749 (line in Coconut source)
            if _coconut_match_check_13:  #749 (line in Coconut source)
                alg = _coconut_match_set_name_alg  #749 (line in Coconut source)
                key = _coconut_match_set_name_key  #749 (line in Coconut source)
                message = _coconut_match_set_name_message  #749 (line in Coconut source)

                return _coconut_tail_call_of(hoistEither)(_hmac(alg, key, message))  #750 (line in Coconut source)

        if not _coconut_match_check_13:  #751 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #751 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("message" in _coconut_match_kwargs)):  #751 (line in Coconut source)
                _coconut_match_temp_123 = _coconut_match_args[0]  #751 (line in Coconut source)
                _coconut_match_temp_124 = _coconut_match_args[1]  #751 (line in Coconut source)
                _coconut_match_temp_125 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("message")  #751 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_123, EdDSA if TYPE_CHECKING or _coconut_type(EdDSA) is _coconut_type else _coconut_checkable(EdDSA))) and (_coconut.isinstance(_coconut_match_temp_124, OKPKeyMaterial if TYPE_CHECKING or _coconut_type(OKPKeyMaterial) is _coconut_type else _coconut_checkable(OKPKeyMaterial))):  #751 (line in Coconut source)
                    _coconut_match_temp_126 = _coconut_match_fields(_coconut_match_temp_123, EdDSA, 'EdDSA', 0)  # type: _coconut_matched_fields  #751 (line in Coconut source)
                    _coconut_match_temp_127 = _coconut_match_temp_124 if _coconut_type(_coconut_match_temp_124) is OKPKeyMaterial and _coconut.len(_coconut_match_temp_124) == 1 else _coconut_match_data_fields(_coconut_match_temp_124, OKPKeyMaterial, 'OKPKeyMaterial', 1)  #751 (line in Coconut source)
                    _coconut_match_set_name_message = _coconut_match_temp_125  #751 (line in Coconut source)
                    if (_coconut_match_temp_126 is not None) and (_coconut_match_temp_127 is not None):  #751 (line in Coconut source)
                        _coconut_match_set_name_key = _coconut_match_temp_127[0]  #751 (line in Coconut source)
                        if not _coconut_match_kwargs:  #751 (line in Coconut source)
                            _coconut_match_check_13 = True  #751 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_126 is None:  #751 (line in Coconut source)
                        _coconut_match_check_13 = None  #751 (line in Coconut source)
                        _coconut_match_left_out_6 = (_coconut_match_temp_123, EdDSA, 'EdDSA', 0, ())  #751 (line in Coconut source)
            if _coconut_match_check_13:  #751 (line in Coconut source)
                key = _coconut_match_set_name_key  #751 (line in Coconut source)
                message = _coconut_match_set_name_message  #751 (line in Coconut source)

                return _coconut_tail_call_of(hoistEither)(_sign_okp(key, message))  #751 (line in Coconut source)

        if not _coconut_match_check_13:  #752 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #752 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("alg" not in _coconut_match_kwargs) and ("key" not in _coconut_match_kwargs):  #752 (line in Coconut source)
                _coconut_match_set_name_alg = _coconut_match_args[0]  #752 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_args[1]  #752 (line in Coconut source)
                if not _coconut_match_kwargs:  #752 (line in Coconut source)
                    _coconut_match_check_13 = True  #752 (line in Coconut source)
            if _coconut_match_check_13:  #752 (line in Coconut source)
                alg = _coconut_match_set_name_alg  #752 (line in Coconut source)
                key = _coconut_match_set_name_key  #752 (line in Coconut source)

                return _coconut_tail_call_of(failing)(_mismatched(alg, key))  #752 (line in Coconut source)



        if not _coconut_match_check_13:  #739 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def sign', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_13 is None and _coconut_match_left_out_6)  #739 (line in Coconut source)




@_coconut_tco  #755 (line in Coconut source)
def _verify_ec(  #755 (line in Coconut source)
    key: ECKeyParameters,  #756 (line in Coconut source)
    hash_: HashAlgorithm,  #757 (line in Coconut source)
    message: bytes,  #758 (line in Coconut source)
    signature: bytes  #759 (line in Coconut source)
    ) -> bool:  #760 (line in Coconut source)
    _coconut_where_size_1 = _coordinate_bytes(key.ecCrv)  #773 (line in Coconut source)


    if TYPE_CHECKING:  #761 (line in Coconut source)
        return (len(signature) == 2 *  #762 (line in Coconut source)
            _coconut_where_size_1 and _ECDSA.verify(  #763 (line in Coconut source)
                hash_,  #764 (line in Coconut source)
                _ECDSA.PublicKey(curve(key.ecCrv), point(key)),  #765 (line in Coconut source)
                _ECDSA.Signature(  #766 (line in Coconut source)
                    int.from_bytes(signature[:_coconut_where_size_1], "big"),  #767 (line in Coconut source)
                    int.from_bytes(signature[_coconut_where_size_1:], "big")),  #768 (line in Coconut source)
                message))  #770 (line in Coconut source)
    else:  #762 (line in Coconut source)
        _coconut_tail_operand_0 = len(signature) == 2 * _coconut_where_size_1  #762 (line in Coconut source)
        if not _coconut_tail_operand_0:  #763 (line in Coconut source)
            return _coconut_tail_operand_0  #763 (line in Coconut source)
        return _coconut_tail_call_of(_ECDSA.verify)(  #763 (line in Coconut source)
                hash_,  #764 (line in Coconut source)
                _ECDSA.PublicKey(curve(key.ecCrv), point(key)),  #765 (line in Coconut source)
                _ECDSA.Signature(  #766 (line in Coconut source)
                    int.from_bytes(signature[:_coconut_where_size_1], "big"),  #767 (line in Coconut source)
                    int.from_bytes(signature[_coconut_where_size_1:], "big")),  #768 (line in Coconut source)
                message)  #770 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_verify_ec)  #755 (line in Coconut source)


if TYPE_CHECKING:  #776 (line in Coconut source)
    @_coconut_tco  #776 (line in Coconut source)
    def _verify_okp(key: OKPKeyParameters, message: bytes, signature: bytes) -> Either[Error, bool]:  #776 (line in Coconut source)

        if _coconut.isinstance(key, Ed25519Key):  #778 (line in Coconut source)
            _coconut_case_public_2 = key.ed25519_public  #778 (line in Coconut source)
            return fromCryptoFailable(_Ed25519.signature(signature)).__fmap__(  #779 (line in Coconut source)
                _coconut_partial(_Ed25519.verify, _coconut_case_public_2, message))  #780 (line in Coconut source)
        if _coconut.isinstance(key, Ed448Key):  #782 (line in Coconut source)
            _coconut_case_public_3 = key.ed448_public  #782 (line in Coconut source)
            return fromCryptoFailable(_Ed448.signature(signature)).__fmap__(  #783 (line in Coconut source)
                _coconut_partial(_Ed448.verify, _coconut_case_public_3, message))  #784 (line in Coconut source)
        return Left(AlgorithmMismatch("not an EdDSA key"))  #786 (line in Coconut source)


else:  #776 (line in Coconut source)
    @_coconut_tco  #776 (line in Coconut source)
    @_coconut_match_params('1 key, message, signature', {"key": 'OKPKeyParameters', "message": 'bytes', "signature": 'bytes', "return": 'Either[Error, bool]'})  #776 (line in Coconut source)
    def _verify_okp(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #776 (line in Coconut source)

        _coconut_match_check_14 = False  # type: _coconut.bool  #776 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #776 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #776 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #776 (line in Coconut source)
        if not _coconut_match_check_14:  #778 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #778 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("message" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("signature" in _coconut_match_kwargs)):  #778 (line in Coconut source)
                _coconut_match_temp_128 = _coconut_match_args[0]  #778 (line in Coconut source)
                _coconut_match_temp_129 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("message")  #778 (line in Coconut source)
                _coconut_match_temp_130 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("signature")  #778 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_128, Ed25519Key if TYPE_CHECKING or _coconut_type(Ed25519Key) is _coconut_type else _coconut_checkable(Ed25519Key)):  #778 (line in Coconut source)
                    _coconut_match_temp_131 = _coconut_match_temp_128 if _coconut_type(_coconut_match_temp_128) is Ed25519Key and _coconut.len(_coconut_match_temp_128) == 2 else _coconut_match_data_fields(_coconut_match_temp_128, Ed25519Key, 'Ed25519Key', 2)  #778 (line in Coconut source)
                    _coconut_match_set_name_message = _coconut_match_temp_129  #778 (line in Coconut source)
                    _coconut_match_set_name_signature = _coconut_match_temp_130  #778 (line in Coconut source)
                    if _coconut_match_temp_131 is not None:  #778 (line in Coconut source)
                        _coconut_match_set_name_public = _coconut_match_temp_131[0]  #778 (line in Coconut source)
                        if not _coconut_match_kwargs:  #778 (line in Coconut source)
                            _coconut_match_check_14 = True  #778 (line in Coconut source)
            if _coconut_match_check_14:  #778 (line in Coconut source)
                public = _coconut_match_set_name_public  #778 (line in Coconut source)
                message = _coconut_match_set_name_message  #778 (line in Coconut source)
                signature = _coconut_match_set_name_signature  #778 (line in Coconut source)

                return _coconut_tail_call_of(fromCryptoFailable(_Ed25519.signature(signature)).__fmap__)(_coconut_partial(  #779 (line in Coconut source)
                    _Ed25519.verify, public, message))  #780 (line in Coconut source)

        if not _coconut_match_check_14:  #782 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #782 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("message" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("signature" in _coconut_match_kwargs)):  #782 (line in Coconut source)
                _coconut_match_temp_132 = _coconut_match_args[0]  #782 (line in Coconut source)
                _coconut_match_temp_133 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("message")  #782 (line in Coconut source)
                _coconut_match_temp_134 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("signature")  #782 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_132, Ed448Key if TYPE_CHECKING or _coconut_type(Ed448Key) is _coconut_type else _coconut_checkable(Ed448Key)):  #782 (line in Coconut source)
                    _coconut_match_temp_135 = _coconut_match_temp_132 if _coconut_type(_coconut_match_temp_132) is Ed448Key and _coconut.len(_coconut_match_temp_132) == 2 else _coconut_match_data_fields(_coconut_match_temp_132, Ed448Key, 'Ed448Key', 2)  #782 (line in Coconut source)
                    _coconut_match_set_name_message = _coconut_match_temp_133  #782 (line in Coconut source)
                    _coconut_match_set_name_signature = _coconut_match_temp_134  #782 (line in Coconut source)
                    if _coconut_match_temp_135 is not None:  #782 (line in Coconut source)
                        _coconut_match_set_name_public = _coconut_match_temp_135[0]  #782 (line in Coconut source)
                        if not _coconut_match_kwargs:  #782 (line in Coconut source)
                            _coconut_match_check_14 = True  #782 (line in Coconut source)
            if _coconut_match_check_14:  #782 (line in Coconut source)
                public = _coconut_match_set_name_public  #782 (line in Coconut source)
                message = _coconut_match_set_name_message  #782 (line in Coconut source)
                signature = _coconut_match_set_name_signature  #782 (line in Coconut source)

                return _coconut_tail_call_of(fromCryptoFailable(_Ed448.signature(signature)).__fmap__)(_coconut_partial(  #783 (line in Coconut source)
                    _Ed448.verify, public, message))  #784 (line in Coconut source)

        if not _coconut_match_check_14:  #786 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #786 (line in Coconut source)
            if _coconut_match_args_len == 3:  #786 (line in Coconut source)
                if not _coconut_match_kwargs:  #786 (line in Coconut source)
                    _coconut_match_check_14 = True  #786 (line in Coconut source)
            if _coconut_match_check_14:  #786 (line in Coconut source)

                return _coconut_tail_call_of(Left)(AlgorithmMismatch("not an EdDSA key"))  #786 (line in Coconut source)



        if _coconut_match_check_14 is False:  #776 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _verify_okp', _coconut_match_args, _coconut_match_kwargs)  #776 (line in Coconut source)




if TYPE_CHECKING:  #789 (line in Coconut source)
    @_coconut_tco  #789 (line in Coconut source)
    def verify(alg: Alg, key: KeyMaterial, message: bytes, signature: bytes) -> Either[Error, bool]:  #789 (line in Coconut source)
        """
    verify :: (MonadError e m, AsError e) => Alg -> KeyMaterial -> ByteString -> ByteString -> m Bool
    -- whether the last is a signature of the message before it
    """  #789 (line in Coconut source)

        _coconut_case_fields_18 = _coconut_match_fields(None, Unsecured, 'Unsecured', 0)  # type: _coconut_matched_fields  #800 (line in Coconut source)
        _coconut_case_fields_19 = _coconut_match_fields(None, EdDSA, 'EdDSA', 0)  # type: _coconut_matched_fields  #812 (line in Coconut source)
        _coconut_case_instance_7 = _coconut.instance_of(Unsecured, _coconut.typing.cast(Unsecured, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #800 (line in Coconut source)
        if _coconut.is_instance(alg, _coconut_case_instance_7):  #800 (line in Coconut source)
            return Right(signature == b"")  #800 (line in Coconut source)
        if _coconut.isinstance(key, ECKeyMaterial):  #801 (line in Coconut source)
            _coconut_case_key_9 = key.ec  #802 (line in Coconut source)
            if alg == curveAlgorithm(_coconut_case_key_9.ecCrv):  #802 (line in Coconut source)
                return Right(_verify_ec(_coconut_case_key_9, _hash_of(alg), message, signature))  #803 (line in Coconut source)
        _coconut_case_instance_8 = _coconut.instance_of(_PKCS, _coconut.typing.cast(_PKCS, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #804 (line in Coconut source)
        if _coconut.is_instance(alg, _coconut_case_instance_8) and _coconut.isinstance(key, RSAKeyMaterial):  #804 (line in Coconut source)
            _coconut_case_alg_3 = alg  #804 (line in Coconut source)
            _coconut_case_key_10 = key.rsa  #804 (line in Coconut source)
            return Right(_PKCS15.verify(Just(_hash_of(_coconut_case_alg_3)), rsaPublicKey(_coconut_case_key_10), message, signature))  #805 (line in Coconut source)
        _coconut_case_instance_9 = _coconut.instance_of(_WITH_PSS, _coconut.typing.cast(_WITH_PSS, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #806 (line in Coconut source)
        if _coconut.is_instance(alg, _coconut_case_instance_9) and _coconut.isinstance(key, RSAKeyMaterial):  #806 (line in Coconut source)
            _coconut_case_alg_4 = _coconut_sentinel  #806 (line in Coconut source)
            _coconut_case_key_11 = key.rsa  #806 (line in Coconut source)
            return Right(_PSS.verify(  #807 (line in Coconut source)
                _PSS.defaultPSSParams(_hash_of(_coconut_case_alg_4)), rsaPublicKey(_coconut_case_key_11), message, signature))  #808 (line in Coconut source)
        _coconut_case_instance_10 = _coconut.instance_of(_HMAC, _coconut.typing.cast(_HMAC, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #810 (line in Coconut source)
        if _coconut.is_instance(alg, _coconut_case_instance_10) and _coconut.isinstance(key, OctKeyMaterial):  #810 (line in Coconut source)
            _coconut_case_alg_5 = alg  #810 (line in Coconut source)
            _coconut_case_key_12 = key.oct  #810 (line in Coconut source)
            return _hmac(_coconut_case_alg_5, _coconut_case_key_12, message).__fmap__(_coconut_partial(constEq, signature))  #811 (line in Coconut source)
        _coconut_case_instance_11 = _coconut.instance_of(EdDSA, _coconut.typing.cast(EdDSA, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #812 (line in Coconut source)
        if _coconut.is_instance(alg, _coconut_case_instance_11) and _coconut.isinstance(key, OKPKeyMaterial):  #812 (line in Coconut source)
            _coconut_case_key_13 = key.okp  #812 (line in Coconut source)
            return _verify_okp(_coconut_case_key_13, message, signature)  #813 (line in Coconut source)
        _coconut_case_alg_6 = _coconut_case_key_14 = _coconut_sentinel  #814 (line in Coconut source)
        return Left(_mismatched(_coconut_case_alg_6, _coconut_case_key_14))  #814 (line in Coconut source)


else:  #789 (line in Coconut source)
    @_coconut_tco  #789 (line in Coconut source)
    @_coconut_match_params('0 alg, key, message, signature', {"alg": 'Alg', "key": 'KeyMaterial', "message": 'bytes', "signature": 'bytes', "return": 'Either[Error, bool]'})  #789 (line in Coconut source)
    def verify(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #789 (line in Coconut source)
        """
    verify :: (MonadError e m, AsError e) => Alg -> KeyMaterial -> ByteString -> ByteString -> m Bool
    -- whether the last is a signature of the message before it
    """  #789 (line in Coconut source)

        _coconut_match_check_15 = False  # type: _coconut.bool  #789 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #789 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #789 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #789 (line in Coconut source)
        if not _coconut_match_check_15:  #800 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #800 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("signature" in _coconut_match_kwargs)):  #800 (line in Coconut source)
                _coconut_match_temp_136 = _coconut_match_args[0]  #800 (line in Coconut source)
                _coconut_match_temp_137 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("signature")  #800 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_136, Unsecured if TYPE_CHECKING or _coconut_type(Unsecured) is _coconut_type else _coconut_checkable(Unsecured)):  #800 (line in Coconut source)
                    _coconut_match_temp_138 = _coconut_match_fields(_coconut_match_temp_136, Unsecured, 'Unsecured', 0)  # type: _coconut_matched_fields  #800 (line in Coconut source)
                    _coconut_match_set_name_signature = _coconut_match_temp_137  #800 (line in Coconut source)
                    if _coconut_match_temp_138 is not None:  #800 (line in Coconut source)
                        if not _coconut_match_kwargs:  #800 (line in Coconut source)
                            _coconut_match_check_15 = True  #800 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_138 is None:  #800 (line in Coconut source)
                        _coconut_match_check_15 = None  #800 (line in Coconut source)
                        _coconut_match_left_out_7 = (_coconut_match_temp_136, Unsecured, 'Unsecured', 0, ())  #800 (line in Coconut source)
            if _coconut_match_check_15:  #800 (line in Coconut source)
                signature = _coconut_match_set_name_signature  #800 (line in Coconut source)

                return _coconut_tail_call_of(Right)(signature == b"")  #800 (line in Coconut source)

        if not _coconut_match_check_15:  #801 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #801 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("alg" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("message" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("signature" in _coconut_match_kwargs)):  #801 (line in Coconut source)
                _coconut_match_set_name_alg = _coconut_match_args[0]  #801 (line in Coconut source)
                _coconut_match_temp_139 = _coconut_match_args[1]  #801 (line in Coconut source)
                _coconut_match_temp_140 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("message")  #801 (line in Coconut source)
                _coconut_match_temp_141 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("signature")  #801 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_139, ECKeyMaterial if TYPE_CHECKING or _coconut_type(ECKeyMaterial) is _coconut_type else _coconut_checkable(ECKeyMaterial)):  #801 (line in Coconut source)
                    _coconut_match_temp_142 = _coconut_match_temp_139 if _coconut_type(_coconut_match_temp_139) is ECKeyMaterial and _coconut.len(_coconut_match_temp_139) == 1 else _coconut_match_data_fields(_coconut_match_temp_139, ECKeyMaterial, 'ECKeyMaterial', 1)  #801 (line in Coconut source)
                    _coconut_match_set_name_message = _coconut_match_temp_140  #801 (line in Coconut source)
                    _coconut_match_set_name_signature = _coconut_match_temp_141  #801 (line in Coconut source)
                    if _coconut_match_temp_142 is not None:  #801 (line in Coconut source)
                        _coconut_match_set_name_key = _coconut_match_temp_142[0]  #801 (line in Coconut source)
                        if not _coconut_match_kwargs:  #801 (line in Coconut source)
                            _coconut_match_check_15 = True  #801 (line in Coconut source)
            if _coconut_match_check_15:  #801 (line in Coconut source)
                alg = _coconut_match_set_name_alg  #801 (line in Coconut source)
                key = _coconut_match_set_name_key  #801 (line in Coconut source)
                message = _coconut_match_set_name_message  #801 (line in Coconut source)
                signature = _coconut_match_set_name_signature  #801 (line in Coconut source)
                if alg == curveAlgorithm(key.ecCrv):  #802 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(_verify_ec(key, _hash_of(alg), message, signature))  #803 (line in Coconut source)
                else:  #802 (line in Coconut source)
                    _coconut_match_check_15 = False  #801 (line in Coconut source)

        if not _coconut_match_check_15:  #804 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #804 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("alg" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("message" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("signature" in _coconut_match_kwargs)):  #804 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], _PKCS):  #804 (line in Coconut source)
                    _coconut_match_set_name_alg = _coconut_match_args[0]  #804 (line in Coconut source)
                    _coconut_match_temp_143 = _coconut_match_args[1]  #804 (line in Coconut source)
                    _coconut_match_temp_144 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("message")  #804 (line in Coconut source)
                    _coconut_match_temp_145 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("signature")  #804 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_143, RSAKeyMaterial if TYPE_CHECKING or _coconut_type(RSAKeyMaterial) is _coconut_type else _coconut_checkable(RSAKeyMaterial)):  #804 (line in Coconut source)
                        _coconut_match_temp_146 = _coconut_match_temp_143 if _coconut_type(_coconut_match_temp_143) is RSAKeyMaterial and _coconut.len(_coconut_match_temp_143) == 1 else _coconut_match_data_fields(_coconut_match_temp_143, RSAKeyMaterial, 'RSAKeyMaterial', 1)  #804 (line in Coconut source)
                        _coconut_match_set_name_message = _coconut_match_temp_144  #804 (line in Coconut source)
                        _coconut_match_set_name_signature = _coconut_match_temp_145  #804 (line in Coconut source)
                        if _coconut_match_temp_146 is not None:  #804 (line in Coconut source)
                            _coconut_match_set_name_key = _coconut_match_temp_146[0]  #804 (line in Coconut source)
                            if not _coconut_match_kwargs:  #804 (line in Coconut source)
                                _coconut_match_check_15 = True  #804 (line in Coconut source)
            if _coconut_match_check_15:  #804 (line in Coconut source)
                alg = _coconut_match_set_name_alg  #804 (line in Coconut source)
                key = _coconut_match_set_name_key  #804 (line in Coconut source)
                message = _coconut_match_set_name_message  #804 (line in Coconut source)
                signature = _coconut_match_set_name_signature  #804 (line in Coconut source)

                return _coconut_tail_call_of(Right)(_PKCS15.verify(Just(_hash_of(alg)), rsaPublicKey(key), message, signature))  #805 (line in Coconut source)

        if not _coconut_match_check_15:  #806 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #806 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("alg" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("message" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("signature" in _coconut_match_kwargs)):  #806 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], _WITH_PSS):  #806 (line in Coconut source)
                    _coconut_match_set_name_alg = _coconut_match_args[0]  #806 (line in Coconut source)
                    _coconut_match_temp_147 = _coconut_match_args[1]  #806 (line in Coconut source)
                    _coconut_match_temp_148 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("message")  #806 (line in Coconut source)
                    _coconut_match_temp_149 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("signature")  #806 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_147, RSAKeyMaterial if TYPE_CHECKING or _coconut_type(RSAKeyMaterial) is _coconut_type else _coconut_checkable(RSAKeyMaterial)):  #806 (line in Coconut source)
                        _coconut_match_temp_150 = _coconut_match_temp_147 if _coconut_type(_coconut_match_temp_147) is RSAKeyMaterial and _coconut.len(_coconut_match_temp_147) == 1 else _coconut_match_data_fields(_coconut_match_temp_147, RSAKeyMaterial, 'RSAKeyMaterial', 1)  #806 (line in Coconut source)
                        _coconut_match_set_name_message = _coconut_match_temp_148  #806 (line in Coconut source)
                        _coconut_match_set_name_signature = _coconut_match_temp_149  #806 (line in Coconut source)
                        if _coconut_match_temp_150 is not None:  #806 (line in Coconut source)
                            _coconut_match_set_name_key = _coconut_match_temp_150[0]  #806 (line in Coconut source)
                            if not _coconut_match_kwargs:  #806 (line in Coconut source)
                                _coconut_match_check_15 = True  #806 (line in Coconut source)
            if _coconut_match_check_15:  #806 (line in Coconut source)
                alg = _coconut_match_set_name_alg  #806 (line in Coconut source)
                key = _coconut_match_set_name_key  #806 (line in Coconut source)
                message = _coconut_match_set_name_message  #806 (line in Coconut source)
                signature = _coconut_match_set_name_signature  #806 (line in Coconut source)

                return _coconut_tail_call_of(Right)(_PSS.verify(  #807 (line in Coconut source)
                    _PSS.defaultPSSParams(_hash_of(alg)), rsaPublicKey(key), message, signature))  #808 (line in Coconut source)

        if not _coconut_match_check_15:  #810 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #810 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("alg" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("message" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("signature" in _coconut_match_kwargs)):  #810 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], _HMAC):  #810 (line in Coconut source)
                    _coconut_match_set_name_alg = _coconut_match_args[0]  #810 (line in Coconut source)
                    _coconut_match_temp_151 = _coconut_match_args[1]  #810 (line in Coconut source)
                    _coconut_match_temp_152 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("message")  #810 (line in Coconut source)
                    _coconut_match_temp_153 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("signature")  #810 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_151, OctKeyMaterial if TYPE_CHECKING or _coconut_type(OctKeyMaterial) is _coconut_type else _coconut_checkable(OctKeyMaterial)):  #810 (line in Coconut source)
                        _coconut_match_temp_154 = _coconut_match_temp_151 if _coconut_type(_coconut_match_temp_151) is OctKeyMaterial and _coconut.len(_coconut_match_temp_151) == 1 else _coconut_match_data_fields(_coconut_match_temp_151, OctKeyMaterial, 'OctKeyMaterial', 1)  #810 (line in Coconut source)
                        _coconut_match_set_name_message = _coconut_match_temp_152  #810 (line in Coconut source)
                        _coconut_match_set_name_signature = _coconut_match_temp_153  #810 (line in Coconut source)
                        if _coconut_match_temp_154 is not None:  #810 (line in Coconut source)
                            _coconut_match_set_name_key = _coconut_match_temp_154[0]  #810 (line in Coconut source)
                            if not _coconut_match_kwargs:  #810 (line in Coconut source)
                                _coconut_match_check_15 = True  #810 (line in Coconut source)
            if _coconut_match_check_15:  #810 (line in Coconut source)
                alg = _coconut_match_set_name_alg  #810 (line in Coconut source)
                key = _coconut_match_set_name_key  #810 (line in Coconut source)
                message = _coconut_match_set_name_message  #810 (line in Coconut source)
                signature = _coconut_match_set_name_signature  #810 (line in Coconut source)

                return _coconut_tail_call_of(_hmac(alg, key, message).__fmap__)(_coconut_partial(constEq, signature))  #811 (line in Coconut source)

        if not _coconut_match_check_15:  #812 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #812 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("message" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("signature" in _coconut_match_kwargs)):  #812 (line in Coconut source)
                _coconut_match_temp_155 = _coconut_match_args[0]  #812 (line in Coconut source)
                _coconut_match_temp_156 = _coconut_match_args[1]  #812 (line in Coconut source)
                _coconut_match_temp_157 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("message")  #812 (line in Coconut source)
                _coconut_match_temp_158 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("signature")  #812 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_155, EdDSA if TYPE_CHECKING or _coconut_type(EdDSA) is _coconut_type else _coconut_checkable(EdDSA))) and (_coconut.isinstance(_coconut_match_temp_156, OKPKeyMaterial if TYPE_CHECKING or _coconut_type(OKPKeyMaterial) is _coconut_type else _coconut_checkable(OKPKeyMaterial))):  #812 (line in Coconut source)
                    _coconut_match_temp_159 = _coconut_match_fields(_coconut_match_temp_155, EdDSA, 'EdDSA', 0)  # type: _coconut_matched_fields  #812 (line in Coconut source)
                    _coconut_match_temp_160 = _coconut_match_temp_156 if _coconut_type(_coconut_match_temp_156) is OKPKeyMaterial and _coconut.len(_coconut_match_temp_156) == 1 else _coconut_match_data_fields(_coconut_match_temp_156, OKPKeyMaterial, 'OKPKeyMaterial', 1)  #812 (line in Coconut source)
                    _coconut_match_set_name_message = _coconut_match_temp_157  #812 (line in Coconut source)
                    _coconut_match_set_name_signature = _coconut_match_temp_158  #812 (line in Coconut source)
                    if (_coconut_match_temp_159 is not None) and (_coconut_match_temp_160 is not None):  #812 (line in Coconut source)
                        _coconut_match_set_name_key = _coconut_match_temp_160[0]  #812 (line in Coconut source)
                        if not _coconut_match_kwargs:  #812 (line in Coconut source)
                            _coconut_match_check_15 = True  #812 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_159 is None:  #812 (line in Coconut source)
                        _coconut_match_check_15 = None  #812 (line in Coconut source)
                        _coconut_match_left_out_7 = (_coconut_match_temp_155, EdDSA, 'EdDSA', 0, ())  #812 (line in Coconut source)
            if _coconut_match_check_15:  #812 (line in Coconut source)
                key = _coconut_match_set_name_key  #812 (line in Coconut source)
                message = _coconut_match_set_name_message  #812 (line in Coconut source)
                signature = _coconut_match_set_name_signature  #812 (line in Coconut source)

                return _coconut_tail_call_of(_verify_okp)(key, message, signature)  #813 (line in Coconut source)

        if not _coconut_match_check_15:  #814 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #814 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("alg" not in _coconut_match_kwargs) and ("key" not in _coconut_match_kwargs):  #814 (line in Coconut source)
                _coconut_match_set_name_alg = _coconut_match_args[0]  #814 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_args[1]  #814 (line in Coconut source)
                if not _coconut_match_kwargs:  #814 (line in Coconut source)
                    _coconut_match_check_15 = True  #814 (line in Coconut source)
            if _coconut_match_check_15:  #814 (line in Coconut source)
                alg = _coconut_match_set_name_alg  #814 (line in Coconut source)
                key = _coconut_match_set_name_key  #814 (line in Coconut source)

                return _coconut_tail_call_of(Left)(_mismatched(alg, key))  #814 (line in Coconut source)



        if not _coconut_match_check_15:  #789 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def verify', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_15 is None and _coconut_match_left_out_7)  #789 (line in Coconut source)




__all__ = [  #817 (line in Coconut source)
    "Crv",  #818 (line in Coconut source)
    "P_256",  #819 (line in Coconut source)
    "P_384",  #820 (line in Coconut source)
    "P_521",  #821 (line in Coconut source)
    "Secp256k1",  #822 (line in Coconut source)
    "curve",  #823 (line in Coconut source)
    "ECKeyParameters",  #824 (line in Coconut source)
    "point",  #825 (line in Coconut source)
    "ecPrivateKey",  #826 (line in Coconut source)
    "RSAPrivateKeyOthElem",  #827 (line in Coconut source)
    "RSAPrivateKeyOptionalParameters",  #828 (line in Coconut source)
    "RSAPrivateKeyParameters",  #829 (line in Coconut source)
    "RSAKeyParameters",  #830 (line in Coconut source)
    "toRSAPublicKeyParameters",  #831 (line in Coconut source)
    "toRSAKeyParameters",  #832 (line in Coconut source)
    "rsaPublicKey",  #833 (line in Coconut source)
    "rsaPrivateKey",  #834 (line in Coconut source)
    "OctKeyParameters",  #835 (line in Coconut source)
    "OKPCrv",  #836 (line in Coconut source)
    "Ed25519",  #837 (line in Coconut source)
    "Ed448",  #838 (line in Coconut source)
    "X25519",  #839 (line in Coconut source)
    "X448",  #840 (line in Coconut source)
    "OKPKeyParameters",  #841 (line in Coconut source)
    "Ed25519Key",  #842 (line in Coconut source)
    "Ed448Key",  #843 (line in Coconut source)
    "X25519Key",  #844 (line in Coconut source)
    "X448Key",  #845 (line in Coconut source)
    "KeyMaterial",  #846 (line in Coconut source)
    "ECKeyMaterial",  #847 (line in Coconut source)
    "RSAKeyMaterial",  #848 (line in Coconut source)
    "OctKeyMaterial",  #849 (line in Coconut source)
    "OKPKeyMaterial",  #850 (line in Coconut source)
    "asPublicKey",  #851 (line in Coconut source)
    "KeyMaterialGenParam",  #852 (line in Coconut source)
    "ECGenParam",  #853 (line in Coconut source)
    "RSAGenParam",  #854 (line in Coconut source)
    "OctGenParam",  #855 (line in Coconut source)
    "OKPGenParam",  #856 (line in Coconut source)
    "genEC",  #857 (line in Coconut source)
    "genRSA",  #858 (line in Coconut source)
    "genOKP",  #859 (line in Coconut source)
    "genKeyMaterial",  #860 (line in Coconut source)
    "ecParametersFromX509",  #861 (line in Coconut source)
    "ecParametersFromX509Priv",  #862 (line in Coconut source)
    "curveAlgorithm",  #863 (line in Coconut source)
    "sign",  #864 (line in Coconut source)
    "verify"]  #865 (line in Coconut source)
