#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x3c06e18d

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/Web/JWT.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Web.JWT (the jwt package): JSON web tokens, which a server signs, so that it
can believe what they say when they come back. This module is meant to be
imported qualified.

    key = JWT.hmacSecret("secret-key")
    token = JWT.encodeSigned(key, JWT.JOSEHeader(), JWT.JWTClaimsSet(
        iss=JWT.stringOrURI("Foo"),
        exp=JWT.numericDate(now + nominalDay),
        unregisteredClaims=JWT.ClaimsMap({"admin": Bool(True)}),
    ))

    match JWT.decodeAndVerifySignature(JWT.toVerify(key), token):
        case Just(jwt):
            jwt.claims.iss    # Just(Foo)
        case Nothing():
            ...               # someone made it up

Anyone can read a token's claims, and as in Haskell, nothing here looks at when
it expires: compare its exp and nbf with the time (secondsSinceEpoch and
getPOSIXTime), and its aud with who you are. Signatures are made with a secret
that both sides know (HS256) or an RSA key (RS256). Which of them a token has to
have depends on the key that you check it with, never on what it says itself.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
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



if TYPE_CHECKING:  #26 (line in Coconut source)
    import typing as T  #26 (line in Coconut source)
else:  #26 (line in Coconut source)
    try:  #26 (line in Coconut source)
        T = _coconut.typing  #26 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #26 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #26 (line in Coconut source)
from fractions import Fraction  #27 (line in Coconut source)

from prelude.base.classes import alt  #29 (line in Coconut source)
from prelude.base.classes import fmap  #29 (line in Coconut source)
from prelude.base.do_notation import do  #30 (line in Coconut source)
from prelude.base.types import Either  #31 (line in Coconut source)
from prelude.base.types import Just  #31 (line in Coconut source)
from prelude.base.types import Left  #31 (line in Coconut source)
from prelude.base.types import Maybe  #31 (line in Coconut source)
from prelude.base.types import Right  #31 (line in Coconut source)
from prelude.base.types import either  #31 (line in Coconut source)
from prelude.base.types import maybe  #31 (line in Coconut source)
from prelude.base.types import nothing  #31 (line in Coconut source)
from prelude.Crypto.Hash.Algorithms import SHA256  #32 (line in Coconut source)
from prelude.Crypto.MAC.HMAC import hmac  #33 (line in Coconut source)
import prelude.Crypto.PubKey.RSA.PKCS15 as _RSA  #34 (line in Coconut source)
from prelude.Crypto.PubKey.RSA.Types import PrivateKey  #35 (line in Coconut source)
from prelude.Crypto.PubKey.RSA.Types import PublicKey  #35 (line in Coconut source)
import prelude.Data.Aeson as _A  #36 (line in Coconut source)
from prelude.Data.ByteArray import constEq  #37 (line in Coconut source)
from prelude.Data.ByteArray.Encoding import Base64URLUnpadded  #38 (line in Coconut source)
from prelude.Data.ByteArray.Encoding import convertFromBase  #38 (line in Coconut source)
from prelude.Data.ByteArray.Encoding import convertToBase  #38 (line in Coconut source)
from prelude.Data.Scientific import Scientific  #43 (line in Coconut source)
from prelude.Data.Scientific import fromFloatDigits  #43 (line in Coconut source)
from prelude.Data.Scientific import normalize  #43 (line in Coconut source)
from prelude.Data.Scientific import unsafeFromRational  #43 (line in Coconut source)
from prelude.Data.Time.Clock import NominalDiffTime  #49 (line in Coconut source)
from prelude.Data.Time.Clock import secondsToNominalDiffTime  #49 (line in Coconut source)
from prelude.Data.X509 import PrivKeyRSA  #50 (line in Coconut source)
from prelude.Data.X509 import PubKeyRSA  #50 (line in Coconut source)
from prelude.Data.X509.Memory import readKeyFileFromMemory  #51 (line in Coconut source)
from prelude.Data.X509.Memory import readPubKeyFileFromMemory  #51 (line in Coconut source)
from prelude.Network.URI import URI  #52 (line in Coconut source)
from prelude.Network.URI import parseURI  #52 (line in Coconut source)
from prelude.Network.URI import uriToString  #52 (line in Coconut source)
from prelude.typevars import TypeForm  #53 (line in Coconut source)


# Keys:


class _coconut_union_VerifySigner(_coconut.union_base):  #59 (line in Coconut source)
    """
    data VerifySigner = VerifyHMACSecret ByteString | VerifyRSAPrivateKey PrivateKey | VerifyRSAPublicKey PublicKey
    -- what checks a signature
    """  #63 (line in Coconut source)
    __slots__ = ()  #59 (line in Coconut source)
    if TYPE_CHECKING:  #59 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[VerifyHMACSecret], _coconut.typing.Type[VerifyRSAPrivateKey], _coconut.typing.Type[VerifyRSAPublicKey]], ...]]'  #59 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_VerifySigner]]'  #59 (line in Coconut source)
    else:  #59 (line in Coconut source)
        _coconut_union_variants = ('VerifyHMACSecret', 'VerifyRSAPrivateKey', 'VerifyRSAPublicKey')  #59 (line in Coconut source)

    def __show__(self: VerifySigner) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #69 (line in Coconut source)
        return f"<{type(self).__name__}>"  #69 (line in Coconut source)


    @_coconut_tco  #71 (line in Coconut source)
    def __repr__(self: VerifySigner) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #71 (line in Coconut source)
        return _coconut_tail_call_of(self.__show__)()  #71 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #59 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_VerifySigner = _coconut.class_named(_coconut_py_str('VerifySigner'))(_coconut_union_VerifySigner)  #59 (line in Coconut source)
class VerifyHMACSecret(_coconut_union_VerifySigner, _coconut.NamedTuple("VerifyHMACSecret", [("secret", 'bytes')]), _coconut.union_variant):  #64 (line in Coconut source)
    __slots__ = ()  #64 (line in Coconut source)
    _coconut_is_data = True  #64 (line in Coconut source)
    __match_args__ = ('secret',)  #64 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #64 (line in Coconut source)
    def __eq__(self, other):  #64 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #64 (line in Coconut source)
    def __hash__(self):  #64 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #64 (line in Coconut source)
    if not TYPE_CHECKING:  #64 (line in Coconut source)
        secret: bytes  #64 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #64 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #64 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #64 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #64 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (secret,) = _coconut.data_field_getters(1)  #64 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #64 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('secret',))  #64 (line in Coconut source)
class VerifyRSAPrivateKey(_coconut_union_VerifySigner, _coconut.NamedTuple("VerifyRSAPrivateKey", [("key", 'PrivateKey')]), _coconut.union_variant):  #65 (line in Coconut source)
    __slots__ = ()  #65 (line in Coconut source)
    _coconut_is_data = True  #65 (line in Coconut source)
    __match_args__ = ('key',)  #65 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #65 (line in Coconut source)
    def __eq__(self, other):  #65 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #65 (line in Coconut source)
    def __hash__(self):  #65 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #65 (line in Coconut source)
    if not TYPE_CHECKING:  #65 (line in Coconut source)
        key: PrivateKey  #65 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #65 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #65 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #65 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #65 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (key,) = _coconut.data_field_getters(1)  #65 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #65 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('key',))  #65 (line in Coconut source)
class VerifyRSAPublicKey(_coconut_union_VerifySigner, _coconut.NamedTuple("VerifyRSAPublicKey", [("public", 'PublicKey')]), _coconut.union_variant):  #66 (line in Coconut source)
    __slots__ = ()  #66 (line in Coconut source)
    _coconut_is_data = True  #66 (line in Coconut source)
    __match_args__ = ('public',)  #66 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #66 (line in Coconut source)
    def __eq__(self, other):  #66 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #66 (line in Coconut source)
    def __hash__(self):  #66 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #66 (line in Coconut source)
    if not TYPE_CHECKING:  #66 (line in Coconut source)
        public: PublicKey  #66 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #66 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #66 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #66 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #66 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (public,) = _coconut.data_field_getters(1)  #66 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #66 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('public',))  #66 (line in Coconut source)

if TYPE_CHECKING:  #59 (line in Coconut source)
    VerifySigner: _coconut.typing.TypeAlias = VerifyHMACSecret | VerifyRSAPrivateKey | VerifyRSAPublicKey  #59 (line in Coconut source)
else:  #59 (line in Coconut source)
    _coconut_union_VerifySigner.__union_variants__ = (VerifyHMACSecret, VerifyRSAPrivateKey, VerifyRSAPublicKey)  #59 (line in Coconut source)
    _coconut_union_VerifySigner.__union__ = _coconut_union_VerifySigner  #59 (line in Coconut source)
    VerifySigner = _coconut_union_VerifySigner  #59 (line in Coconut source)

class _coconut_union_EncodeSigner(_coconut.union_base):  #74 (line in Coconut source)
    """
    data EncodeSigner = EncodeHMACSecret ByteString | EncodeRSAPrivateKey PrivateKey
    -- what makes a signature
    """  #78 (line in Coconut source)
    __slots__ = ()  #74 (line in Coconut source)
    if TYPE_CHECKING:  #74 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[EncodeHMACSecret], _coconut.typing.Type[EncodeRSAPrivateKey]], ...]]'  #74 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_EncodeSigner]]'  #74 (line in Coconut source)
    else:  #74 (line in Coconut source)
        _coconut_union_variants = ('EncodeHMACSecret', 'EncodeRSAPrivateKey')  #74 (line in Coconut source)

    def __show__(self: EncodeSigner) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #83 (line in Coconut source)
        return f"<{type(self).__name__}>"  #83 (line in Coconut source)


    @_coconut_tco  #85 (line in Coconut source)
    def __repr__(self: EncodeSigner) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #85 (line in Coconut source)
        return _coconut_tail_call_of(self.__show__)()  #85 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #74 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_EncodeSigner = _coconut.class_named(_coconut_py_str('EncodeSigner'))(_coconut_union_EncodeSigner)  #74 (line in Coconut source)
class EncodeHMACSecret(_coconut_union_EncodeSigner, _coconut.NamedTuple("EncodeHMACSecret", [("secret", 'bytes')]), _coconut.union_variant):  #79 (line in Coconut source)
    __slots__ = ()  #79 (line in Coconut source)
    _coconut_is_data = True  #79 (line in Coconut source)
    __match_args__ = ('secret',)  #79 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #79 (line in Coconut source)
    def __eq__(self, other):  #79 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #79 (line in Coconut source)
    def __hash__(self):  #79 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #79 (line in Coconut source)
    if not TYPE_CHECKING:  #79 (line in Coconut source)
        secret: bytes  #79 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #79 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #79 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #79 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #79 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (secret,) = _coconut.data_field_getters(1)  #79 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #79 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('secret',))  #79 (line in Coconut source)
class EncodeRSAPrivateKey(_coconut_union_EncodeSigner, _coconut.NamedTuple("EncodeRSAPrivateKey", [("key", 'PrivateKey')]), _coconut.union_variant):  #80 (line in Coconut source)
    __slots__ = ()  #80 (line in Coconut source)
    _coconut_is_data = True  #80 (line in Coconut source)
    __match_args__ = ('key',)  #80 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #80 (line in Coconut source)
    def __eq__(self, other):  #80 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #80 (line in Coconut source)
    def __hash__(self):  #80 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #80 (line in Coconut source)
    if not TYPE_CHECKING:  #80 (line in Coconut source)
        key: PrivateKey  #80 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #80 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #80 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #80 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #80 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (key,) = _coconut.data_field_getters(1)  #80 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #80 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('key',))  #80 (line in Coconut source)

if TYPE_CHECKING:  #74 (line in Coconut source)
    EncodeSigner: _coconut.typing.TypeAlias = EncodeHMACSecret | EncodeRSAPrivateKey  #74 (line in Coconut source)
else:  #74 (line in Coconut source)
    _coconut_union_EncodeSigner.__union_variants__ = (EncodeHMACSecret, EncodeRSAPrivateKey)  #74 (line in Coconut source)
    _coconut_union_EncodeSigner.__union__ = _coconut_union_EncodeSigner  #74 (line in Coconut source)
    EncodeSigner = _coconut_union_EncodeSigner  #74 (line in Coconut source)

def hmacSecret(secret: str) -> EncodeSigner:  #88 (line in Coconut source)
    """
    hmacSecret :: Text -> EncodeSigner
    -- for a secret of bytes, use EncodeHMACSecret. It should be as long as a
    --  hash, 32 bytes, and random
    """  #93 (line in Coconut source)
    return EncodeHMACSecret(secret.encode())  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hmacSecret)  #88 (line in Coconut source)


if TYPE_CHECKING:  #97 (line in Coconut source)
    def toVerify(signer: EncodeSigner) -> VerifySigner:  #97 (line in Coconut source)
        """
    toVerify :: EncodeSigner -> VerifySigner
    """  #97 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #97 (line in Coconut source)
            if _coconut.isinstance(signer, EncodeHMACSecret) or _coconut.isinstance(signer, EncodeRSAPrivateKey):  #97 (line in Coconut source)
                pass  #97 (line in Coconut source)
            else:  #97 (line in Coconut source)
                _coconut.match_must_be_total(signer)  #97 (line in Coconut source)
        if _coconut.isinstance(signer, EncodeHMACSecret):  #102 (line in Coconut source)
            secret = signer.secret  #102 (line in Coconut source)
            return VerifyHMACSecret(secret)  #102 (line in Coconut source)
        if _coconut.isinstance(signer, EncodeRSAPrivateKey):  #103 (line in Coconut source)
            key = signer.key  #103 (line in Coconut source)
            return VerifyRSAPrivateKey(key)  #103 (line in Coconut source)


        raise _coconut.NotImplementedError  #97 (line in Coconut source)
else:  #97 (line in Coconut source)
    @_coconut_match_params('1 signer', {"signer": 'EncodeSigner', "return": 'VerifySigner'})  #97 (line in Coconut source)
    def toVerify(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #97 (line in Coconut source)
        """
    toVerify :: EncodeSigner -> VerifySigner
    """  #97 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #97 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #97 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #97 (line in Coconut source)
        if not _coconut_match_check_0:  #102 (line in Coconut source)
            if _coconut_match_args_len == 1:  #102 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #102 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, EncodeHMACSecret):  #102 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is EncodeHMACSecret and _coconut.len(_coconut_match_temp_0) == 1 else _coconut_match_data_fields(_coconut_match_temp_0, EncodeHMACSecret, 'EncodeHMACSecret', 1)  #102 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #102 (line in Coconut source)
                        _coconut_match_set_name_secret = _coconut_match_temp_1[0]  #102 (line in Coconut source)
                        if not _coconut_match_kwargs:  #102 (line in Coconut source)
                            _coconut_match_check_0 = True  #102 (line in Coconut source)
            if _coconut_match_check_0:  #102 (line in Coconut source)
                secret = _coconut_match_set_name_secret  #102 (line in Coconut source)

                return VerifyHMACSecret(secret)  #102 (line in Coconut source)

        if not _coconut_match_check_0:  #103 (line in Coconut source)
            if _coconut_match_args_len == 1:  #103 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #103 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, EncodeRSAPrivateKey):  #103 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is EncodeRSAPrivateKey and _coconut.len(_coconut_match_temp_2) == 1 else _coconut_match_data_fields(_coconut_match_temp_2, EncodeRSAPrivateKey, 'EncodeRSAPrivateKey', 1)  #103 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #103 (line in Coconut source)
                        _coconut_match_set_name_key = _coconut_match_temp_3[0]  #103 (line in Coconut source)
                        if not _coconut_match_kwargs:  #103 (line in Coconut source)
                            _coconut_match_check_0 = True  #103 (line in Coconut source)
            if _coconut_match_check_0:  #103 (line in Coconut source)
                key = _coconut_match_set_name_key  #103 (line in Coconut source)

                return VerifyRSAPrivateKey(key)  #103 (line in Coconut source)



        if _coconut_match_check_0 is False:  #97 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def toVerify', _coconut_match_args, _coconut_match_kwargs)  #97 (line in Coconut source)




@_coconut_tco  #106 (line in Coconut source)
def readRsaSecret(pem: bytes) -> Maybe[PrivateKey]:  #106 (line in Coconut source)
    """
    readRsaSecret :: ByteString -> Maybe PrivateKey
    -- from what's in a PEM file with one key
    """  #110 (line in Coconut source)
    _coconut_case_match_to_0 = readKeyFileFromMemory(pem)  #111 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #112 (line in Coconut source)
    if TYPE_CHECKING:  #112 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #112 (line in Coconut source)
        _coconut_match_set_name_key = _coconut.unmatched  #112 (line in Coconut source)
        key = _coconut.unmatched  #112 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 1):  #112 (line in Coconut source)
        _coconut_match_temp_4 = _coconut_case_match_to_0[0]  #112 (line in Coconut source)
        if _coconut.isinstance(_coconut_match_temp_4, PrivKeyRSA if TYPE_CHECKING or _coconut_type(PrivKeyRSA) is _coconut_type else _coconut_checkable(PrivKeyRSA)):  #112 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, PrivKeyRSA, 'PrivKeyRSA', 1)  # type: _coconut_matched_fields  #112 (line in Coconut source)
            if _coconut_match_temp_5 is not None:  #112 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_5[0]  #112 (line in Coconut source)
                _coconut_case_match_check_0 = True  #112 (line in Coconut source)
    if _coconut_case_match_check_0:  #112 (line in Coconut source)
        key = _coconut_match_set_name_key  #112 (line in Coconut source)
    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #112 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [PrivKeyRSA(key)]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #112 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #112 (line in Coconut source)
        return _coconut_tail_call_of(Just)(key)  #113 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #114 (line in Coconut source)
        return nothing  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readRsaSecret)  #106 (line in Coconut source)


@_coconut_tco  #118 (line in Coconut source)
def readRsaPublicKey(pem: bytes) -> Maybe[PublicKey]:  #118 (line in Coconut source)
    """
    readRsaPublicKey :: ByteString -> Maybe PublicKey
    -- from what's in a PEM file with one key
    """  #122 (line in Coconut source)
    _coconut_case_match_to_1 = readPubKeyFileFromMemory(pem)  #123 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #124 (line in Coconut source)
    if TYPE_CHECKING:  #124 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #124 (line in Coconut source)
        _coconut_match_set_name_key = _coconut.unmatched  #124 (line in Coconut source)
        key = _coconut.unmatched  #124 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_1) == 1):  #124 (line in Coconut source)
        _coconut_match_temp_6 = _coconut_case_match_to_1[0]  #124 (line in Coconut source)
        if _coconut.isinstance(_coconut_match_temp_6, PubKeyRSA if TYPE_CHECKING or _coconut_type(PubKeyRSA) is _coconut_type else _coconut_checkable(PubKeyRSA)):  #124 (line in Coconut source)
            _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, PubKeyRSA, 'PubKeyRSA', 1)  # type: _coconut_matched_fields  #124 (line in Coconut source)
            if _coconut_match_temp_7 is not None:  #124 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_7[0]  #124 (line in Coconut source)
                _coconut_case_match_check_1 = True  #124 (line in Coconut source)
    if _coconut_case_match_check_1:  #124 (line in Coconut source)
        key = _coconut_match_set_name_key  #124 (line in Coconut source)
    if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #124 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [PubKeyRSA(key)]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #124 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #124 (line in Coconut source)
        return _coconut_tail_call_of(Just)(key)  #125 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #126 (line in Coconut source)
        return nothing  #127 (line in Coconut source)


# What's in a token:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readRsaPublicKey)  #118 (line in Coconut source)


class _coconut_union_StringOrURI(_coconut.union_base):  #133 (line in Coconut source)
    """
    data StringOrURI
    -- made by stringOrURI, and shown as its text
    """  #137 (line in Coconut source)
    __slots__ = ()  #133 (line in Coconut source)
    if TYPE_CHECKING:  #133 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_S], _coconut.typing.Type[_U]], ...]]'  #133 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_StringOrURI]]'  #133 (line in Coconut source)
    else:  #133 (line in Coconut source)
        _coconut_union_variants = ('_S', '_U')  #133 (line in Coconut source)

    @_coconut_tco  #142 (line in Coconut source)
    def __show__(self: StringOrURI) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #142 (line in Coconut source)
        return _coconut_tail_call_of(stringOrURIToText)(self)  #142 (line in Coconut source)


    @_coconut_tco  #144 (line in Coconut source)
    def __repr__(self: StringOrURI) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #144 (line in Coconut source)
        return _coconut_tail_call_of(self.__show__)()  #144 (line in Coconut source)


    @_coconut_tco  #146 (line in Coconut source)
    def __toJSON__(self: StringOrURI) -> _A.Value:  # pyright: ignore[reportGeneralTypeIssues]  #146 (line in Coconut source)
        return _coconut_tail_call_of(_A.String)(stringOrURIToText(self))  #146 (line in Coconut source)


    @staticmethod  #148 (line in Coconut source)
    @_coconut_tco  #149 (line in Coconut source)
    def __parseJSON__(v: _A.Value) -> Either[str, StringOrURI]:  #149 (line in Coconut source)
        return _coconut_tail_call_of(_A.withText)("StringOrURI", lambda s: Right(_string_or_uri(s)), v)  #150 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #133 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_StringOrURI = _coconut.class_named(_coconut_py_str('StringOrURI'))(_coconut_union_StringOrURI)  #133 (line in Coconut source)
class _S(_coconut_union_StringOrURI, _coconut.NamedTuple("_S", [("text", 'str')]), _coconut.union_variant):  #138 (line in Coconut source)
    __slots__ = ()  #138 (line in Coconut source)
    _coconut_is_data = True  #138 (line in Coconut source)
    __match_args__ = ('text',)  #138 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #138 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #138 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #138 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #138 (line in Coconut source)
    def __eq__(self, other):  #138 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #138 (line in Coconut source)
    def __hash__(self):  #138 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #138 (line in Coconut source)
    if not TYPE_CHECKING:  #138 (line in Coconut source)
        text: str  #138 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #138 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #138 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #138 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #138 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #138 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #138 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #138 (line in Coconut source)
class _U(_coconut_union_StringOrURI, _coconut.NamedTuple("_U", [("uri", 'URI')]), _coconut.union_variant):  #139 (line in Coconut source)
    __slots__ = ()  #139 (line in Coconut source)
    _coconut_is_data = True  #139 (line in Coconut source)
    __match_args__ = ('uri',)  #139 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #139 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #139 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #139 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #139 (line in Coconut source)
    def __eq__(self, other):  #139 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #139 (line in Coconut source)
    def __hash__(self):  #139 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #139 (line in Coconut source)
    if not TYPE_CHECKING:  #139 (line in Coconut source)
        uri: URI  #139 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #139 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #139 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #139 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #139 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (uri,) = _coconut.data_field_getters(1)  #139 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #139 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('uri',))  #139 (line in Coconut source)

if TYPE_CHECKING:  #133 (line in Coconut source)
    StringOrURI: _coconut.typing.TypeAlias = _S | _U  #133 (line in Coconut source)
else:  #133 (line in Coconut source)
    _coconut_union_StringOrURI.__union_variants__ = (_S, _U)  #133 (line in Coconut source)
    _coconut_union_StringOrURI.__union__ = _coconut_union_StringOrURI  #133 (line in Coconut source)
    StringOrURI = _coconut_union_StringOrURI  #133 (line in Coconut source)

@_coconut_tco  #153 (line in Coconut source)
def _string_or_uri(s: str) -> StringOrURI:  #153 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(_S(s), _U, parseURI(s))  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_string_or_uri)  #153 (line in Coconut source)


@_coconut_tco  #156 (line in Coconut source)
def stringOrURI(s: str) -> Maybe[StringOrURI]:  #156 (line in Coconut source)
    """
    stringOrURI :: Text -> Maybe StringOrURI
    """  #159 (line in Coconut source)
    return _coconut_tail_call_of(Just)(_string_or_uri(s))  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stringOrURI)  #156 (line in Coconut source)


if TYPE_CHECKING:  #163 (line in Coconut source)
    @_coconut_tco  #163 (line in Coconut source)
    def stringOrURIToText(s: StringOrURI) -> str:  #163 (line in Coconut source)
        """
    stringOrURIToText :: StringOrURI -> Text
    """  #163 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #163 (line in Coconut source)
            if _coconut.isinstance(s, _S) or _coconut.isinstance(s, _U):  #163 (line in Coconut source)
                pass  #163 (line in Coconut source)
            else:  #163 (line in Coconut source)
                _coconut.match_must_be_total(s)  #163 (line in Coconut source)
        if _coconut.isinstance(s, _S):  #168 (line in Coconut source)
            text = s.text  #168 (line in Coconut source)
            return text  #168 (line in Coconut source)
        if _coconut.isinstance(s, _U):  #169 (line in Coconut source)
            uri = s.uri  #169 (line in Coconut source)
            return uriToString(ident, uri)("")  #169 (line in Coconut source)


        raise _coconut.NotImplementedError  #163 (line in Coconut source)
else:  #163 (line in Coconut source)
    @_coconut_tco  #163 (line in Coconut source)
    @_coconut_match_params('1 s', {"s": 'StringOrURI', "return": 'str'})  #163 (line in Coconut source)
    def stringOrURIToText(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #163 (line in Coconut source)
        """
    stringOrURIToText :: StringOrURI -> Text
    """  #163 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #163 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #163 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #163 (line in Coconut source)
        if not _coconut_match_check_1:  #168 (line in Coconut source)
            if _coconut_match_args_len == 1:  #168 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #168 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, _S):  #168 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is _S and _coconut.len(_coconut_match_temp_8) == 1 else _coconut_match_data_fields(_coconut_match_temp_8, _S, '_S', 1)  #168 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #168 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_9[0]  #168 (line in Coconut source)
                        if not _coconut_match_kwargs:  #168 (line in Coconut source)
                            _coconut_match_check_1 = True  #168 (line in Coconut source)
            if _coconut_match_check_1:  #168 (line in Coconut source)
                text = _coconut_match_set_name_text  #168 (line in Coconut source)

                return text  #168 (line in Coconut source)

        if not _coconut_match_check_1:  #169 (line in Coconut source)
            if _coconut_match_args_len == 1:  #169 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #169 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, _U):  #169 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is _U and _coconut.len(_coconut_match_temp_10) == 1 else _coconut_match_data_fields(_coconut_match_temp_10, _U, '_U', 1)  #169 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #169 (line in Coconut source)
                        _coconut_match_set_name_uri = _coconut_match_temp_11[0]  #169 (line in Coconut source)
                        if not _coconut_match_kwargs:  #169 (line in Coconut source)
                            _coconut_match_check_1 = True  #169 (line in Coconut source)
            if _coconut_match_check_1:  #169 (line in Coconut source)
                uri = _coconut_match_set_name_uri  #169 (line in Coconut source)

                return _coconut_tail_call_of(uriToString(ident, uri))("")  #169 (line in Coconut source)



        if _coconut_match_check_1 is False:  #163 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def stringOrURIToText', _coconut_match_args, _coconut_match_kwargs)  #163 (line in Coconut source)




class NumericDate(_coconut.NamedTuple("NumericDate", [("seconds", 'Scientific')])):  #172 (line in Coconut source)
    """
    newtype NumericDate = NumericDate Scientific
    -- seconds since 1970, made by numericDate
    """  #176 (line in Coconut source)

    __slots__ = ()  #172 (line in Coconut source)
    _coconut_is_data = True  #172 (line in Coconut source)
    __match_args__ = ('seconds',)  #172 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #172 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #172 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #172 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #172 (line in Coconut source)
    def __eq__(self, other):  #172 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #172 (line in Coconut source)
    def __hash__(self):  #172 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #172 (line in Coconut source)
    if not TYPE_CHECKING:  #172 (line in Coconut source)
        seconds: Scientific  #172 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #172 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #172 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #172 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #172 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #172 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (seconds,) = _coconut.data_field_getters(1)  #172 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #172 (line in Coconut source)

    @_coconut_tco  #178 (line in Coconut source)
    def __toJSON__(self) -> _A.Value:  #178 (line in Coconut source)
        return _coconut_tail_call_of(_A.Number)(self.seconds)  #178 (line in Coconut source)


    @staticmethod  #180 (line in Coconut source)
    @_coconut_tco  #181 (line in Coconut source)
    def __parseJSON__(v: _A.Value) -> Either[str, NumericDate]:  #181 (line in Coconut source)
        return _coconut_tail_call_of(_A.withScientific)("exp claim", _bounded, v)  #182 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('seconds',))  #182 (line in Coconut source)

if TYPE_CHECKING:  #185 (line in Coconut source)
    @_coconut_tco  #185 (line in Coconut source)
    def _scientific(n: _coconut.typing.Union[int, float, Fraction, Scientific]) -> Scientific:  #185 (line in Coconut source)

        if _coconut.isinstance(n, int):  #187 (line in Coconut source)
            _coconut_case_n_0 = n  #187 (line in Coconut source)
            return Scientific(_coconut_case_n_0)  #187 (line in Coconut source)
        if _coconut.isinstance(n, float):  #188 (line in Coconut source)
            _coconut_case_n_1 = n  #188 (line in Coconut source)
            return fromFloatDigits(_coconut_case_n_1)  #188 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Scientific, _coconut.typing.cast(Scientific, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #189 (line in Coconut source)
        if _coconut.is_instance(n, _coconut_case_instance_0):  #189 (line in Coconut source)
            _coconut_case_n_2 = n  #189 (line in Coconut source)
            return _coconut_case_n_2  #189 (line in Coconut source)
        return unsafeFromRational(n)  #190 (line in Coconut source)


else:  #185 (line in Coconut source)
    @_coconut_tco  #185 (line in Coconut source)
    @_coconut_match_params('0 n', {"n": '_coconut.typing.Union[int, float, Fraction, Scientific]', "return": 'Scientific'})  #185 (line in Coconut source)
    def _scientific(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #185 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #185 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #185 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #185 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #185 (line in Coconut source)
        if not _coconut_match_check_2:  #187 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #187 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)):  #187 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #187 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_12, int):  #187 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_12  #187 (line in Coconut source)
                    if not _coconut_match_kwargs:  #187 (line in Coconut source)
                        _coconut_match_check_2 = True  #187 (line in Coconut source)
            if _coconut_match_check_2:  #187 (line in Coconut source)
                n = _coconut_match_set_name_n  #187 (line in Coconut source)

                return _coconut_tail_call_of(Scientific)(n)  #187 (line in Coconut source)

        if not _coconut_match_check_2:  #188 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #188 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)):  #188 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #188 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_13, float):  #188 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_13  #188 (line in Coconut source)
                    if not _coconut_match_kwargs:  #188 (line in Coconut source)
                        _coconut_match_check_2 = True  #188 (line in Coconut source)
            if _coconut_match_check_2:  #188 (line in Coconut source)
                n = _coconut_match_set_name_n  #188 (line in Coconut source)

                return _coconut_tail_call_of(fromFloatDigits)(n)  #188 (line in Coconut source)

        if not _coconut_match_check_2:  #189 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #189 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)):  #189 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #189 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_14, Scientific):  #189 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_14  #189 (line in Coconut source)
                    if not _coconut_match_kwargs:  #189 (line in Coconut source)
                        _coconut_match_check_2 = True  #189 (line in Coconut source)
            if _coconut_match_check_2:  #189 (line in Coconut source)
                n = _coconut_match_set_name_n  #189 (line in Coconut source)

                return n  #189 (line in Coconut source)

        if not _coconut_match_check_2:  #190 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #190 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)):  #190 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #190 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_15  #190 (line in Coconut source)
                if not _coconut_match_kwargs:  #190 (line in Coconut source)
                    _coconut_match_check_2 = True  #190 (line in Coconut source)
            if _coconut_match_check_2:  #190 (line in Coconut source)
                n = _coconut_match_set_name_n  #190 (line in Coconut source)

                return _coconut_tail_call_of(unsafeFromRational)(n)  #190 (line in Coconut source)



        if _coconut_match_check_2 is False:  #185 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _scientific', _coconut_match_args, _coconut_match_kwargs)  #185 (line in Coconut source)




@_coconut_tco  #193 (line in Coconut source)
def _bounded(n: _coconut.typing.Union[int, float, Scientific]) -> Either[str, NumericDate]:  #193 (line in Coconut source)
    # (a number such as 1e999999999 would take forever to write out)
    date = normalize(_scientific(n))  #195 (line in Coconut source)
    if date.base10Exponent > 12:  #198 (line in Coconut source)
        return _coconut_tail_call_of(Left)("NumericDate too far into future")  #197 (line in Coconut source)
    return _coconut_tail_call_of(Right)(NumericDate(date))  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bounded)  #193 (line in Coconut source)


@_coconut_tco  #203 (line in Coconut source)
def numericDate(t: _coconut.typing.Union[NominalDiffTime, int]) -> Maybe[NumericDate]:  #203 (line in Coconut source)
    """
    numericDate :: NominalDiffTime -> Maybe NumericDate
    -- from how long after 1970 it is, as getPOSIXTime says, if it isn't before
    """  #207 (line in Coconut source)
    if t < 0:  #208 (line in Coconut source)
        return nothing  #208 (line in Coconut source)
    return _coconut_tail_call_of(Just)(NumericDate(normalize(_scientific(  #208 (line in Coconut source)
        t if (_coconut.isinstance)(t, int) else T.cast(NominalDiffTime, t).seconds()))))  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(numericDate)  #203 (line in Coconut source)


@_coconut_tco  #213 (line in Coconut source)
def secondsSinceEpoch(date: NumericDate) -> NominalDiffTime:  #213 (line in Coconut source)
    """
    secondsSinceEpoch :: NumericDate -> NominalDiffTime
    """  #216 (line in Coconut source)
    return _coconut_tail_call_of(secondsToNominalDiffTime)(date.seconds)  #217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(secondsSinceEpoch)  #213 (line in Coconut source)


class _coconut_union_Algorithm(_coconut.union_base):  #220 (line in Coconut source)
    """
    data Algorithm
        = HS256   -- HMAC with SHA-256
        | RS256   -- RSA with SHA-256
    """  #225 (line in Coconut source)
    __slots__ = ()  #220 (line in Coconut source)
    if TYPE_CHECKING:  #220 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[HS256], _coconut.typing.Type[RS256]], ...]]'  #220 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Algorithm]]'  #220 (line in Coconut source)
    else:  #220 (line in Coconut source)
        _coconut_union_variants = ('HS256', 'RS256')  #220 (line in Coconut source)

    @_coconut_tco  #230 (line in Coconut source)
    def __toJSON__(self: Algorithm) -> _A.Value:  # pyright: ignore[reportGeneralTypeIssues]  #230 (line in Coconut source)
        return _coconut_tail_call_of(_A.String)(type(self).__name__)  #230 (line in Coconut source)


    if TYPE_CHECKING:  #232 (line in Coconut source)
        @staticmethod  #232 (line in Coconut source)
        @_coconut_tco  #232 (line in Coconut source)
        def __parseJSON__(v: _A.Value) -> Either[str, Algorithm]:  #232 (line in Coconut source)

            _coconut_case_fields_0 = _coconut_match_fields(None, _A.String, '_A.String', 1)  # type: _coconut_matched_fields  #235 (line in Coconut source)
            _coconut_case_fields_1 = _coconut_match_fields(None, _A.String, '_A.String', 1)  # type: _coconut_matched_fields  #236 (line in Coconut source)
            if _coconut.isinstance(v, _A.String) and _coconut.bool():  #235 (line in Coconut source)
                _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(_A.String)(v))[0]  #235 (line in Coconut source)
                assert _coconut_case_item_0 == "HS256"  #235 (line in Coconut source)
                return Right(HS256())  #235 (line in Coconut source)
            if _coconut.isinstance(v, _A.String) and _coconut.bool():  #236 (line in Coconut source)
                _coconut_case_item_1 = _coconut.data_fields_tuple(_coconut.fields_of(_A.String)(v))[0]  #236 (line in Coconut source)
                assert _coconut_case_item_1 == "RS256"  #236 (line in Coconut source)
                return Right(RS256())  #236 (line in Coconut source)
            return Left("mzero")  #237 (line in Coconut source)


    else:  #232 (line in Coconut source)
        @staticmethod  #232 (line in Coconut source)
        @_coconut_tco  #233 (line in Coconut source)
        @_coconut_match_params('1 v', {"v": '_A.Value', "return": 'Either[str, Algorithm]'}, classdict=_coconut.locals())  #233 (line in Coconut source)
        def __parseJSON__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #233 (line in Coconut source)

            _coconut_match_check_3 = False  # type: _coconut.bool  #233 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #233 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #233 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #233 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #233 (line in Coconut source)
            if not TYPE_CHECKING:  #233 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_sentinel  #233 (line in Coconut source)
            if not _coconut_match_check_3:  #235 (line in Coconut source)
                if not TYPE_CHECKING:  #235 (line in Coconut source)
                    _coconut_case_fact_0 = (_coconut_isinstance(_coconut_match_args[0], _A.String)) if _coconut_match_args_len == 1 else False  #235 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0:  #235 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #235 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_args[0]  #235 (line in Coconut source)
                        if (not TYPE_CHECKING or _coconut_isinstance(_coconut_match_temp_17, _A.String)):  #235 (line in Coconut source)
                            _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_17, _A.String, '_A.String', 1)  # type: _coconut_matched_fields  #235 (line in Coconut source)
                            if (_coconut_match_temp_16 is not None) and (_coconut_match_temp_16[0] == "HS256"):  #235 (line in Coconut source)
                                if not _coconut_match_kwargs:  #235 (line in Coconut source)
                                    _coconut_match_check_3 = True  #235 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_16 is None:  #235 (line in Coconut source)
                                _coconut_match_check_3 = None  #235 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_17, _A.String, '_A.String', 1, ())  #235 (line in Coconut source)
                    if _coconut_match_check_3:  #235 (line in Coconut source)

                        return _coconut_tail_call_of(Right)(HS256())  #235 (line in Coconut source)

            if not _coconut_match_check_3:  #236 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0:  #236 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #236 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_args[0]  #236 (line in Coconut source)
                        if (not TYPE_CHECKING or _coconut_isinstance(_coconut_match_temp_18, _A.String)):  #236 (line in Coconut source)
                            _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_18, _A.String, '_A.String', 1) if TYPE_CHECKING or _coconut_match_temp_16 is not _coconut_match_temp_18 else _coconut_match_temp_18  # type: _coconut_matched_fields  #236 (line in Coconut source)
                            if (_coconut_match_temp_19 is not None) and (_coconut_match_temp_19[0] == "RS256"):  #236 (line in Coconut source)
                                if not _coconut_match_kwargs:  #236 (line in Coconut source)
                                    _coconut_match_check_3 = True  #236 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_19 is None:  #236 (line in Coconut source)
                                _coconut_match_check_3 = None  #236 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_18, _A.String, '_A.String', 1, ())  #236 (line in Coconut source)
                    if _coconut_match_check_3:  #236 (line in Coconut source)

                        return _coconut_tail_call_of(Right)(RS256())  #236 (line in Coconut source)

            if not _coconut_match_check_3:  #237 (line in Coconut source)
                if _coconut_match_args_len == 1:  #237 (line in Coconut source)
                    if not _coconut_match_kwargs:  #237 (line in Coconut source)
                        _coconut_match_check_3 = True  #237 (line in Coconut source)
                if _coconut_match_check_3:  #237 (line in Coconut source)

                    return _coconut_tail_call_of(Left)("mzero")  #237 (line in Coconut source)



            if not _coconut_match_check_3:  #233 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __parseJSON__', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_0)  #233 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #220 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Algorithm = _coconut.class_named(_coconut_py_str('Algorithm'))(_coconut_union_Algorithm)  #220 (line in Coconut source)
class HS256(_coconut_union_Algorithm, _coconut.collections.namedtuple("HS256", ()), _coconut.union_variant):  #226 (line in Coconut source)
    __slots__ = ()  #226 (line in Coconut source)
    _coconut_is_data = True  #226 (line in Coconut source)
    __match_args__ = ()  #226 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #226 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #226 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #226 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #226 (line in Coconut source)
    def __eq__(self, other):  #226 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #226 (line in Coconut source)
    def __hash__(self):  #226 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #226 (line in Coconut source)
    if not TYPE_CHECKING:  #226 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #226 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #226 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #226 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #226 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #226 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #226 (line in Coconut source)

class RS256(_coconut_union_Algorithm, _coconut.collections.namedtuple("RS256", ()), _coconut.union_variant):  #227 (line in Coconut source)
    __slots__ = ()  #227 (line in Coconut source)
    _coconut_is_data = True  #227 (line in Coconut source)
    __match_args__ = ()  #227 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #227 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #227 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #227 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #227 (line in Coconut source)
    def __eq__(self, other):  #227 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #227 (line in Coconut source)
    def __hash__(self):  #227 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #227 (line in Coconut source)
    if not TYPE_CHECKING:  #227 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #227 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #227 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #227 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #227 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #227 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #227 (line in Coconut source)


if TYPE_CHECKING:  #220 (line in Coconut source)
    Algorithm: _coconut.typing.TypeAlias = HS256 | RS256  #220 (line in Coconut source)
else:  #220 (line in Coconut source)
    _coconut_union_Algorithm.__union_variants__ = (HS256, RS256)  #220 (line in Coconut source)
    _coconut_union_Algorithm.__union__ = _coconut_union_Algorithm  #220 (line in Coconut source)
    Algorithm = _coconut_union_Algorithm  #220 (line in Coconut source)

class JOSEHeader(_coconut.NamedTuple("JOSEHeader", [("typ", 'Maybe[str]'), ("cty", 'Maybe[str]'), ("alg", 'Maybe[Algorithm]'), ("kid", 'Maybe[str]')])):  #240 (line in Coconut source)
    """
    data JOSEHeader = JOSEHeader {typ :: Maybe Text, cty :: Maybe Text, alg :: Maybe Algorithm, kid :: Maybe Text}
    -- typ and alg are filled in when a token is made; kid is which key it was
    --  signed with
    """  #250 (line in Coconut source)
    __slots__ = ()  #240 (line in Coconut source)
    _coconut_is_data = True  #240 (line in Coconut source)
    __match_args__ = ('typ', 'cty', 'alg', 'kid')  #240 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #240 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #240 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #240 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #240 (line in Coconut source)
    def __eq__(self, other):  #240 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #240 (line in Coconut source)
    def __hash__(self):  #240 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #240 (line in Coconut source)
    if not TYPE_CHECKING:  #240 (line in Coconut source)
        typ: Maybe[str]  #240 (line in Coconut source)
        cty: Maybe[str]  #240 (line in Coconut source)
        alg: Maybe[Algorithm]  #240 (line in Coconut source)
        kid: Maybe[str]  #240 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #240 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #240 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #240 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #240 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #240 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (typ, cty, alg, kid,) = _coconut.data_field_getters(4)  #240 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #240 (line in Coconut source)
    def __new__(cls,  #240 (line in Coconut source)
        typ: Maybe[str]=nothing,  #241 (line in Coconut source)
        cty: Maybe[str]=nothing,  #242 (line in Coconut source)
        alg: Maybe[Algorithm]=nothing,  #243 (line in Coconut source)
        kid: Maybe[str]=nothing):  #244 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (typ, cty, alg, kid))  #240 (line in Coconut source)
    if not TYPE_CHECKING:  #240 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3]}  #240 (line in Coconut source)
        _field_defaults = {"typ": __new__.__defaults__[0], "cty": __new__.__defaults__[1], "alg": __new__.__defaults__[2], "kid": __new__.__defaults__[3]}  #240 (line in Coconut source)
    __record_syntax__ = True  #251 (line in Coconut source)

    def __mappend__(self, other: JOSEHeader) -> JOSEHeader:  #253 (line in Coconut source)
        return JOSEHeader(  #253 (line in Coconut source)
            *map(alt, self, other))  #254 (line in Coconut source)


    @staticmethod  #257 (line in Coconut source)
    def __mempty__() -> JOSEHeader:  #258 (line in Coconut source)
        return JOSEHeader()  #258 (line in Coconut source)


    @_coconut_tco  #260 (line in Coconut source)
    def __toJSON__(self) -> _A.Value:  #260 (line in Coconut source)
        return _coconut_tail_call_of(_A.object)(_present(self, JOSEHeader._fields))  #260 (line in Coconut source)


    @staticmethod  #262 (line in Coconut source)
    @_coconut_tco  #263 (line in Coconut source)
    def __parseJSON__(v: _A.Value) -> Either[str, JOSEHeader]:  #263 (line in Coconut source)
        return _coconut_tail_call_of(_A.withObject)("JOSEHeader", _header, v)  #264 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('typ', 'cty', 'alg', 'kid'))  #264 (line in Coconut source)

def _present(values: _coconut.typing.Iterable[T.Any], names: _coconut.typing.Iterable[str]) -> T.List[(_coconut.typing.Tuple[str, _A.Value])]:  #267 (line in Coconut source)
    """The fields that there are."""  #268 (line in Coconut source)
    return [_A.pair(name, x.x) for name, x in zip(names, values) if (isinstance)(x, Just)]  #269 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_present)  #267 (line in Coconut source)


@do  #272 (line in Coconut source)
@_coconut_lazy_annotated  #273 (line in Coconut source)
async def _header(o: T.Mapping[str, _A.Value]) -> Either[str, JOSEHeader]:  #273 (line in Coconut source)
    typ = await _A.fieldMaybe(o, "typ", str)  #274 (line in Coconut source)
    cty = await _A.fieldMaybe(o, "cty", str)  #275 (line in Coconut source)
    alg = await _A.fieldMaybe(o, "alg", Algorithm)  #276 (line in Coconut source)
    kid = await _A.fieldMaybe(o, "kid", str)  #277 (line in Coconut source)
    return Right(JOSEHeader(typ, cty, alg, kid))  #278 (line in Coconut source)



class ClaimsMap(_coconut.NamedTuple("ClaimsMap", [("unClaimsMap", 'T.Mapping[str, _A.Value]')])):  #281 (line in Coconut source)
    """
    newtype ClaimsMap = ClaimsMap {unClaimsMap :: Map Text Value}
    -- the first has precedence when two are joined
    """  #285 (line in Coconut source)
    __slots__ = ()  #281 (line in Coconut source)
    _coconut_is_data = True  #281 (line in Coconut source)
    __match_args__ = ('unClaimsMap',)  #281 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #281 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #281 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #281 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #281 (line in Coconut source)
    def __eq__(self, other):  #281 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #281 (line in Coconut source)
    def __hash__(self):  #281 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #281 (line in Coconut source)
    if not TYPE_CHECKING:  #281 (line in Coconut source)
        unClaimsMap: T.Mapping[str, _A.Value]  #281 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #281 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #281 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #281 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #281 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #281 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unClaimsMap,) = _coconut.data_field_getters(1)  #281 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #281 (line in Coconut source)
    def __new__(cls, unClaimsMap: T.Mapping[str, _A.Value]=frozendict()):  #281 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (unClaimsMap,))  #281 (line in Coconut source)
    if not TYPE_CHECKING:  #281 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0]}  #281 (line in Coconut source)
        _field_defaults = {"unClaimsMap": __new__.__defaults__[0]}  #281 (line in Coconut source)
    __record_syntax__ = True  #286 (line in Coconut source)

    def __mappend__(self, other: ClaimsMap) -> ClaimsMap:  #288 (line in Coconut source)
        return ClaimsMap(frozendict({**other.unClaimsMap, **self.unClaimsMap}))  #289 (line in Coconut source)


    @staticmethod  #291 (line in Coconut source)
    def __mempty__() -> ClaimsMap:  #292 (line in Coconut source)
        return ClaimsMap()  #292 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unClaimsMap',))  #292 (line in Coconut source)

_REGISTERED = ("iss", "sub", "aud", "exp", "nbf", "iat", "jti")  #295 (line in Coconut source)


def _unregistered(claims: T.Mapping[str, _A.Value]) -> T.Dict[str, _A.Value]:  #298 (line in Coconut source)
    return {name: claims[name] for name in sorted(claims) if name not in _REGISTERED}  #299 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unregistered)  #298 (line in Coconut source)


class JWTClaimsSet(_coconut.NamedTuple("JWTClaimsSet", [("iss", 'Maybe[StringOrURI]'), ("sub", 'Maybe[StringOrURI]'), ("aud", 'Maybe[Either[StringOrURI, _coconut.typing.Sequence[StringOrURI]]]'), ("exp", 'Maybe[NumericDate]'), ("nbf", 'Maybe[NumericDate]'), ("iat", 'Maybe[NumericDate]'), ("jti", 'Maybe[StringOrURI]'), ("unregisteredClaims", 'ClaimsMap')])):  #302 (line in Coconut source)
    """
    data JWTClaimsSet = JWTClaimsSet {
        iss :: Maybe StringOrURI   -- who made it
      , sub :: Maybe StringOrURI   -- who it's about
      , aud :: Maybe (Either StringOrURI [StringOrURI])   -- who it's for
      , exp :: Maybe NumericDate   -- when it isn't any good anymore
      , nbf :: Maybe NumericDate   -- when it starts to be
      , iat :: Maybe NumericDate   -- when it was made
      , jti :: Maybe StringOrURI   -- which one it is
      , unregisteredClaims :: ClaimsMap
    }
    """  #323 (line in Coconut source)
    __slots__ = ()  #302 (line in Coconut source)
    _coconut_is_data = True  #302 (line in Coconut source)
    __match_args__ = ('iss', 'sub', 'aud', 'exp', 'nbf', 'iat', 'jti', 'unregisteredClaims')  #302 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #302 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #302 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #302 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #302 (line in Coconut source)
    def __eq__(self, other):  #302 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #302 (line in Coconut source)
    def __hash__(self):  #302 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #302 (line in Coconut source)
    if not TYPE_CHECKING:  #302 (line in Coconut source)
        iss: Maybe[StringOrURI]  #302 (line in Coconut source)
        sub: Maybe[StringOrURI]  #302 (line in Coconut source)
        aud: Maybe[Either[StringOrURI, _coconut.typing.Sequence[StringOrURI]]]  #302 (line in Coconut source)
        exp: Maybe[NumericDate]  #302 (line in Coconut source)
        nbf: Maybe[NumericDate]  #302 (line in Coconut source)
        iat: Maybe[NumericDate]  #302 (line in Coconut source)
        jti: Maybe[StringOrURI]  #302 (line in Coconut source)
        unregisteredClaims: ClaimsMap  #302 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #302 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #302 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #302 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #302 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #302 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (iss, sub, aud, exp, nbf, iat, jti, unregisteredClaims,) = _coconut.data_field_getters(8)  #302 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #302 (line in Coconut source)
    def __new__(cls,  #302 (line in Coconut source)
        iss: Maybe[StringOrURI]=nothing,  #303 (line in Coconut source)
        sub: Maybe[StringOrURI]=nothing,  #304 (line in Coconut source)
        aud: Maybe[Either[StringOrURI, _coconut.typing.Sequence[StringOrURI]]]=nothing,  #305 (line in Coconut source)
        exp: Maybe[NumericDate]=nothing,  #306 (line in Coconut source)
        nbf: Maybe[NumericDate]=nothing,  #307 (line in Coconut source)
        iat: Maybe[NumericDate]=nothing,  #308 (line in Coconut source)
        jti: Maybe[StringOrURI]=nothing,  #309 (line in Coconut source)
        unregisteredClaims: ClaimsMap=ClaimsMap()):  #310 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (iss, sub, aud, exp, nbf, iat, jti, unregisteredClaims))  #302 (line in Coconut source)
    if not TYPE_CHECKING:  #302 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7]}  #302 (line in Coconut source)
        _field_defaults = {"iss": __new__.__defaults__[0], "sub": __new__.__defaults__[1], "aud": __new__.__defaults__[2], "exp": __new__.__defaults__[3], "nbf": __new__.__defaults__[4], "iat": __new__.__defaults__[5], "jti": __new__.__defaults__[6], "unregisteredClaims": __new__.__defaults__[7]}  #302 (line in Coconut source)
    __record_syntax__ = True  #324 (line in Coconut source)

    def __mappend__(self, other: JWTClaimsSet) -> JWTClaimsSet:  #326 (line in Coconut source)
        return JWTClaimsSet(  #326 (line in Coconut source)
            *_coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: map(alt, self[:-1], other[:-1]),  #327 (line in Coconut source)
            lambda: (self.unregisteredClaims.__mappend__(other.unregisteredClaims),)))))  #328 (line in Coconut source)


    @staticmethod  #331 (line in Coconut source)
    def __mempty__() -> JWTClaimsSet:  #332 (line in Coconut source)
        return JWTClaimsSet()  #332 (line in Coconut source)


    @_coconut_tco  #334 (line in Coconut source)
    def __toJSON__(self) -> _A.Value:  #334 (line in Coconut source)
        return _coconut_tail_call_of(_A.object)([  #334 (line in Coconut source)
            *_present(  #335 (line in Coconut source)
                self._replace(aud=fmap(_coconut_partial(either, ident, ident), self.aud)), _REGISTERED),  #336 (line in Coconut source)
            *_unregistered(self.unregisteredClaims.unClaimsMap).items()])  #338 (line in Coconut source)


    @staticmethod  #341 (line in Coconut source)
    @_coconut_tco  #342 (line in Coconut source)
    def __parseJSON__(v: _A.Value) -> Either[str, JWTClaimsSet]:  #342 (line in Coconut source)
        return _coconut_tail_call_of(_A.withObject)("JWTClaimsSet", _claims, v)  #343 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('iss', 'sub', 'aud', 'exp', 'nbf', 'iat', 'jti', 'unregisteredClaims'))  #343 (line in Coconut source)

if TYPE_CHECKING:  #346 (line in Coconut source)
    @_coconut_tco  #346 (line in Coconut source)
    def _audience(v: _coconut.typing.Optional[_A.Value]) -> Either[str, Maybe[Either[StringOrURI, _coconut.typing.Sequence[StringOrURI]]]]:  #346 (line in Coconut source)

        _coconut_case_fields_2 = _coconut_match_fields(None, _A.Array, '_A.Array', 1)  # type: _coconut_matched_fields  #348 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, _A.String, '_A.String', 1)  # type: _coconut_matched_fields  #354 (line in Coconut source)
        if _coconut.isinstance(v, _A.Array):  #348 (line in Coconut source)
            _coconut_case_v_0 = v  #348 (line in Coconut source)
            _coconut_type_expr_0 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[StringOrURI]  #349 (line in Coconut source)
            _coconut_case_match_to_2 = _A.parseJSON(_coconut.Annotated['_coconut.typing.Sequence[StringOrURI]', _coconut_type_expr_0], _coconut_case_v_0)  #349 (line in Coconut source)
            _coconut_case_match_check_2 = False  # type: _coconut.bool  #350 (line in Coconut source)
            if TYPE_CHECKING:  #350 (line in Coconut source)
                _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #350 (line in Coconut source)
                _coconut_match_set_name_audiences = _coconut.unmatched  #350 (line in Coconut source)
                audiences = _coconut.unmatched  #350 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #350 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_fields(_coconut_case_match_to_2, Right, 'Right', 1)  # type: _coconut_matched_fields  #350 (line in Coconut source)
                if _coconut_match_temp_20 is not None:  #350 (line in Coconut source)
                    _coconut_match_set_name_audiences = _coconut_match_temp_20[0]  #350 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #350 (line in Coconut source)
            if _coconut_case_match_check_2:  #350 (line in Coconut source)
                audiences = _coconut_match_set_name_audiences  #350 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #350 (line in Coconut source)
                return Right(Just(Right(audiences)))  #351 (line in Coconut source)
            if _coconut_case_match_check_2 is False:  #352 (line in Coconut source)
                if TYPE_CHECKING:  #352 (line in Coconut source)
                    _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #352 (line in Coconut source)
                    _coconut_match_set_name_err = _coconut.unmatched  #352 (line in Coconut source)
                    err = _coconut.unmatched  #352 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_2, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #352 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_fields(_coconut_case_match_to_2, Left, 'Left', 1)  # type: _coconut_matched_fields  #352 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #352 (line in Coconut source)
                        _coconut_match_set_name_err = _coconut_match_temp_21[0]  #352 (line in Coconut source)
                        _coconut_case_match_check_2 = True  #352 (line in Coconut source)
                if _coconut_case_match_check_2:  #352 (line in Coconut source)
                    err = _coconut_match_set_name_err  #352 (line in Coconut source)
                if _coconut_case_match_check_2 is True:  #352 (line in Coconut source)
                    return Left(err)  #353 (line in Coconut source)
            if _coconut_case_match_check_2 is False:  #349 (line in Coconut source)
                if TYPE_CHECKING:  #349 (line in Coconut source)
                    _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #349 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #349 (line in Coconut source)
                        _coconut.match_already_handled()  #349 (line in Coconut source)
                    else:  #349 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_case_match_to_2)  #349 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_case_match_to_2)  #349 (line in Coconut source)

            return None  #348 (line in Coconut source)
        if _coconut.isinstance(v, _A.String):  #354 (line in Coconut source)
            s = _coconut.data_fields_tuple(_coconut.fields_of(_A.String)(v))[0]  #354 (line in Coconut source)
            return Right(Just(Left(_string_or_uri(s))))  #354 (line in Coconut source)
        return Right(nothing)  #355 (line in Coconut source)


else:  #346 (line in Coconut source)
    @_coconut_tco  #346 (line in Coconut source)
    @_coconut_match_params('0 v', {"v": '_coconut.typing.Optional[_A.Value]', "return": 'Either[str, Maybe[Either[StringOrURI, _coconut.typing.Sequence[StringOrURI]]]]'})  #346 (line in Coconut source)
    def _audience(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #346 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #346 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #346 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #346 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #346 (line in Coconut source)
        if not _coconut_match_check_4:  #348 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #348 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("v" in _coconut_match_kwargs)):  #348 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("v")  #348 (line in Coconut source)
                if _coconut_isinstance(_coconut_match_temp_22, _A.Array):  #348 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_22  #348 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_22, _A.Array, '_A.Array', 1)  # type: _coconut_matched_fields  #348 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #348 (line in Coconut source)
                        if not _coconut_match_kwargs:  #348 (line in Coconut source)
                            _coconut_match_check_4 = True  #348 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_23 is None:  #348 (line in Coconut source)
                        _coconut_match_check_4 = None  #348 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_22, _A.Array, '_A.Array', 1, ())  #348 (line in Coconut source)
            if _coconut_match_check_4:  #348 (line in Coconut source)
                v = _coconut_match_set_name_v  #348 (line in Coconut source)

                _coconut_type_expr_0 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[StringOrURI]  #349 (line in Coconut source)
                _coconut_case_match_to_2 = _A.parseJSON(_coconut.Annotated['_coconut.typing.Sequence[StringOrURI]', _coconut_type_expr_0], v)  #349 (line in Coconut source)
                _coconut_case_match_check_2 = False  # type: _coconut.bool  #350 (line in Coconut source)
                if TYPE_CHECKING:  #350 (line in Coconut source)
                    _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #350 (line in Coconut source)
                    _coconut_match_set_name_audiences = _coconut.unmatched  #350 (line in Coconut source)
                    audiences = _coconut.unmatched  #350 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_2, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #350 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_fields(_coconut_case_match_to_2, Right, 'Right', 1)  # type: _coconut_matched_fields  #350 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #350 (line in Coconut source)
                        _coconut_match_set_name_audiences = _coconut_match_temp_20[0]  #350 (line in Coconut source)
                        _coconut_case_match_check_2 = True  #350 (line in Coconut source)
                if _coconut_case_match_check_2:  #350 (line in Coconut source)
                    audiences = _coconut_match_set_name_audiences  #350 (line in Coconut source)
                if _coconut_case_match_check_2 is True:  #350 (line in Coconut source)
                    return _coconut_tail_call_of(Right)(Just(Right(audiences)))  #351 (line in Coconut source)
                if _coconut_case_match_check_2 is False:  #352 (line in Coconut source)
                    if TYPE_CHECKING:  #352 (line in Coconut source)
                        _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #352 (line in Coconut source)
                        _coconut_match_set_name_err = _coconut.unmatched  #352 (line in Coconut source)
                        err = _coconut.unmatched  #352 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_2, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #352 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut_match_fields(_coconut_case_match_to_2, Left, 'Left', 1)  # type: _coconut_matched_fields  #352 (line in Coconut source)
                        if _coconut_match_temp_21 is not None:  #352 (line in Coconut source)
                            _coconut_match_set_name_err = _coconut_match_temp_21[0]  #352 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #352 (line in Coconut source)
                    if _coconut_case_match_check_2:  #352 (line in Coconut source)
                        err = _coconut_match_set_name_err  #352 (line in Coconut source)
                    if _coconut_case_match_check_2 is True:  #352 (line in Coconut source)
                        return _coconut_tail_call_of(Left)(err)  #353 (line in Coconut source)
                if _coconut_case_match_check_2 is False:  #349 (line in Coconut source)
                    if TYPE_CHECKING:  #349 (line in Coconut source)
                        _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #349 (line in Coconut source)
                        if _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #349 (line in Coconut source)
                            _coconut.match_already_handled()  #349 (line in Coconut source)
                        else:  #349 (line in Coconut source)
                            _coconut.match_must_be_total(_coconut_case_match_to_2)  #349 (line in Coconut source)
                            _coconut.match_unhandled(_coconut_case_match_to_2)  #349 (line in Coconut source)


        if not _coconut_match_check_4:  #354 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #354 (line in Coconut source)
            if _coconut_match_args_len == 1:  #354 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0]  #354 (line in Coconut source)
                if _coconut_isinstance(_coconut_match_temp_24, _A.String):  #354 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_24, _A.String, '_A.String', 1)  # type: _coconut_matched_fields  #354 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #354 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_25[0]  #354 (line in Coconut source)
                        if not _coconut_match_kwargs:  #354 (line in Coconut source)
                            _coconut_match_check_4 = True  #354 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_25 is None:  #354 (line in Coconut source)
                        _coconut_match_check_4 = None  #354 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_24, _A.String, '_A.String', 1, ())  #354 (line in Coconut source)
            if _coconut_match_check_4:  #354 (line in Coconut source)
                s = _coconut_match_set_name_s  #354 (line in Coconut source)

                return _coconut_tail_call_of(Right)(Just(Left(_string_or_uri(s))))  #354 (line in Coconut source)

        if not _coconut_match_check_4:  #355 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #355 (line in Coconut source)
            if _coconut_match_args_len == 1:  #355 (line in Coconut source)
                if not _coconut_match_kwargs:  #355 (line in Coconut source)
                    _coconut_match_check_4 = True  #355 (line in Coconut source)
            if _coconut_match_check_4:  #355 (line in Coconut source)

                return _coconut_tail_call_of(Right)(nothing)  #355 (line in Coconut source)



        if not _coconut_match_check_4:  #346 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _audience', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_4 is None and _coconut_match_left_out_1)  #346 (line in Coconut source)




@do  #358 (line in Coconut source)
@_coconut_lazy_annotated  #359 (line in Coconut source)
async def _claims(o: T.Mapping[str, _A.Value]) -> Either[str, JWTClaimsSet]:  #359 (line in Coconut source)
    iss = await _A.fieldMaybe(o, "iss", StringOrURI)  #360 (line in Coconut source)
    sub = await _A.fieldMaybe(o, "sub", StringOrURI)  #361 (line in Coconut source)
    aud = await _audience(o.get("aud"))  #362 (line in Coconut source)
    exp = await _A.fieldMaybe(o, "exp", NumericDate)  #363 (line in Coconut source)
    nbf = await _A.fieldMaybe(o, "nbf", NumericDate)  #364 (line in Coconut source)
    iat = await _A.fieldMaybe(o, "iat", NumericDate)  #365 (line in Coconut source)
    jti = await _A.fieldMaybe(o, "jti", StringOrURI)  #366 (line in Coconut source)
    rest = ClaimsMap(frozendict(_unregistered(o)))  #367 (line in Coconut source)
    return Right(JWTClaimsSet(iss, sub, aud, exp, nbf, iat, jti, rest))  #368 (line in Coconut source)



@_coconut_tco  #371 (line in Coconut source)
def auds(claims: JWTClaimsSet) -> _coconut.typing.Sequence[StringOrURI]:  #371 (line in Coconut source)
    """
    auds :: JWTClaimsSet -> [StringOrURI]
    -- everyone it's for
    """  #375 (line in Coconut source)
    return _coconut_tail_call_of(maybe)([], _coconut_lambda_partial(either, lambda x: [x,], ident), claims.aud)  #376 (line in Coconut source)


# Tokens:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(auds)  #371 (line in Coconut source)


class Signature(_coconut.NamedTuple("Signature", [("text", 'str')])):  #382 (line in Coconut source)
    """
    newtype Signature = Signature Text
    """  #385 (line in Coconut source)

    __slots__ = ()  #382 (line in Coconut source)
    _coconut_is_data = True  #382 (line in Coconut source)
    __match_args__ = ('text',)  #382 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #382 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #382 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #382 (line in Coconut source)
    if not TYPE_CHECKING:  #382 (line in Coconut source)
        text: str  #382 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #382 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #382 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #382 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #382 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #382 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #382 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #382 (line in Coconut source)

    @_coconut_tco  #387 (line in Coconut source)
    def __eq__(self, other: object) -> bool:  #387 (line in Coconut source)
        if TYPE_CHECKING:  #388 (line in Coconut source)
            return (_coconut.isinstance)(other, Signature) and constEq(  #388 (line in Coconut source)
                self.text.encode(), T.cast(Signature, other).text.encode())  #389 (line in Coconut source)
        else:  #388 (line in Coconut source)
            _coconut_tail_operand_0 = (_coconut.isinstance)(other, Signature)  #388 (line in Coconut source)
            if not _coconut_tail_operand_0:  #388 (line in Coconut source)
                return _coconut_tail_operand_0  #388 (line in Coconut source)
            return _coconut_tail_call_of(constEq)(  #388 (line in Coconut source)
                self.text.encode(), T.cast(Signature, other).text.encode())  #389 (line in Coconut source)



    def __ne__(self, other: object) -> bool:  #392 (line in Coconut source)
        return not self == other  #392 (line in Coconut source)


    def __hash__(self) -> int:  #394 (line in Coconut source)
        return hash(self.text)  #394 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #394 (line in Coconut source)

class _coconut_union_JWT(_coconut.union_base):  #397 (line in Coconut source)
    """
    data JWT r where
        Unverified :: JOSEHeader -> JWTClaimsSet -> Signature -> Text -> JWT UnverifiedJWT
        Verified   :: JOSEHeader -> JWTClaimsSet -> Signature -> JWT VerifiedJWT
    -- the functions here say which of them they take and return, so pyright
    --  finds where a token that nobody has checked is used as one that was
    """  #404 (line in Coconut source)

    __slots__ = ()  #397 (line in Coconut source)
    if TYPE_CHECKING:  #397 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Unverified], _coconut.typing.Type[Verified]], ...]]'  #397 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_JWT]]'  #397 (line in Coconut source)
    else:  #397 (line in Coconut source)
        _coconut_union_variants = ('Unverified', 'Verified')  #397 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_JWT = _coconut.class_named(_coconut_py_str('JWT'))(_coconut_union_JWT)  #397 (line in Coconut source)
class Unverified(_coconut_union_JWT, _coconut.NamedTuple("Unverified", [("header", 'JOSEHeader'), ("claims", 'JWTClaimsSet'), ("sig", 'Signature'), ("signed", 'str')]), _coconut.union_variant):  #406 (line in Coconut source)
    __slots__ = ()  #406 (line in Coconut source)
    _coconut_is_data = True  #406 (line in Coconut source)
    __match_args__ = ('header', 'claims', 'sig', 'signed')  #406 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #406 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #406 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #406 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #406 (line in Coconut source)
    def __eq__(self, other):  #406 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #406 (line in Coconut source)
    def __hash__(self):  #406 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #406 (line in Coconut source)
    if not TYPE_CHECKING:  #406 (line in Coconut source)
        header: JOSEHeader  #406 (line in Coconut source)
        claims: JWTClaimsSet  #406 (line in Coconut source)
        sig: Signature  #406 (line in Coconut source)
        signed: str  #406 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #406 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #406 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #406 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #406 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #406 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (header, claims, sig, signed,) = _coconut.data_field_getters(4)  #406 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #406 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('header', 'claims', 'sig', 'signed'))  #406 (line in Coconut source)

class Verified(_coconut_union_JWT, _coconut.NamedTuple("Verified", [("header", 'JOSEHeader'), ("claims", 'JWTClaimsSet'), ("sig", 'Signature')]), _coconut.union_variant):  #413 (line in Coconut source)
    __slots__ = ()  #413 (line in Coconut source)
    _coconut_is_data = True  #413 (line in Coconut source)
    __match_args__ = ('header', 'claims', 'sig')  #413 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #413 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #413 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #413 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #413 (line in Coconut source)
    def __eq__(self, other):  #413 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #413 (line in Coconut source)
    def __hash__(self):  #413 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #413 (line in Coconut source)
    if not TYPE_CHECKING:  #413 (line in Coconut source)
        header: JOSEHeader  #413 (line in Coconut source)
        claims: JWTClaimsSet  #413 (line in Coconut source)
        sig: Signature  #413 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #413 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #413 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #413 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #413 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #413 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (header, claims, sig,) = _coconut.data_field_getters(3)  #413 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #413 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('header', 'claims', 'sig'))  #413 (line in Coconut source)


if TYPE_CHECKING:  #397 (line in Coconut source)
    JWT: _coconut.typing.TypeAlias = Unverified | Verified  #397 (line in Coconut source)
else:  #397 (line in Coconut source)
    _coconut_union_JWT.__union_variants__ = (Unverified, Verified)  #397 (line in Coconut source)
    _coconut_union_JWT.__union__ = _coconut_union_JWT  #397 (line in Coconut source)
    JWT = _coconut_union_JWT  #397 (line in Coconut source)

def claims(jwt: JWT) -> JWTClaimsSet:  #416 (line in Coconut source)
    """
    claims :: JWT r -> JWTClaimsSet
    """  #419 (line in Coconut source)
    return jwt.claims  #420 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(claims)  #416 (line in Coconut source)


def header(jwt: JWT) -> JOSEHeader:  #423 (line in Coconut source)
    """
    header :: JWT r -> JOSEHeader
    """  #426 (line in Coconut source)
    return jwt.header  #427 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(header)  #423 (line in Coconut source)


if TYPE_CHECKING:  #430 (line in Coconut source)
    @_coconut_tco  #430 (line in Coconut source)
    def signature(jwt: JWT) -> Maybe[Signature]:  #430 (line in Coconut source)
        """
    signature :: JWT r -> Maybe Signature
    -- if it's been checked
    """  #430 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #430 (line in Coconut source)
            if _coconut.isinstance(jwt, Verified) or _coconut.isinstance(jwt, Unverified):  #430 (line in Coconut source)
                pass  #430 (line in Coconut source)
            else:  #430 (line in Coconut source)
                _coconut.match_must_be_total(jwt)  #430 (line in Coconut source)
        if _coconut.isinstance(jwt, Verified):  #436 (line in Coconut source)
            sig = jwt.sig  #436 (line in Coconut source)
            return Just(sig)  #436 (line in Coconut source)
        if _coconut.isinstance(jwt, Unverified):  #437 (line in Coconut source)
            return nothing  #437 (line in Coconut source)


        raise _coconut.NotImplementedError  #430 (line in Coconut source)
else:  #430 (line in Coconut source)
    @_coconut_tco  #430 (line in Coconut source)
    @_coconut_match_params('1 jwt', {"jwt": 'JWT', "return": 'Maybe[Signature]'})  #430 (line in Coconut source)
    def signature(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #430 (line in Coconut source)
        """
    signature :: JWT r -> Maybe Signature
    -- if it's been checked
    """  #430 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #430 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #430 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #430 (line in Coconut source)
        if not _coconut_match_check_5:  #436 (line in Coconut source)
            if _coconut_match_args_len == 1:  #436 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0]  #436 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_26, Verified):  #436 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_temp_26 if _coconut_type(_coconut_match_temp_26) is Verified and _coconut.len(_coconut_match_temp_26) == 3 else _coconut_match_data_fields(_coconut_match_temp_26, Verified, 'Verified', 3)  #436 (line in Coconut source)
                    if _coconut_match_temp_27 is not None:  #436 (line in Coconut source)
                        _coconut_match_set_name_sig = _coconut_match_temp_27[2]  #436 (line in Coconut source)
                        if not _coconut_match_kwargs:  #436 (line in Coconut source)
                            _coconut_match_check_5 = True  #436 (line in Coconut source)
            if _coconut_match_check_5:  #436 (line in Coconut source)
                sig = _coconut_match_set_name_sig  #436 (line in Coconut source)

                return _coconut_tail_call_of(Just)(sig)  #436 (line in Coconut source)

        if not _coconut_match_check_5:  #437 (line in Coconut source)
            if _coconut_match_args_len == 1:  #437 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0]  #437 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, Unverified):  #437 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_temp_28 if _coconut_type(_coconut_match_temp_28) is Unverified and _coconut.len(_coconut_match_temp_28) == 4 else _coconut_match_data_fields(_coconut_match_temp_28, Unverified, 'Unverified', 4)  #437 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #437 (line in Coconut source)
                        if not _coconut_match_kwargs:  #437 (line in Coconut source)
                            _coconut_match_check_5 = True  #437 (line in Coconut source)
            if _coconut_match_check_5:  #437 (line in Coconut source)

                return nothing  #437 (line in Coconut source)



        if _coconut_match_check_5 is False:  #430 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def signature', _coconut_match_args, _coconut_match_kwargs)  #430 (line in Coconut source)




@_coconut_tco  #440 (line in Coconut source)
def _encoded(x: T.Any) -> str:  #440 (line in Coconut source)
    return _coconut_tail_call_of(convertToBase(Base64URLUnpadded(), _A.encode(x)).decode)()  #440 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_encoded)  #440 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #443 (line in Coconut source)

@_coconut_tco  #443 (line in Coconut source)
def _decoded(tp: TypeForm[_coconut_typevar_A_0], s: str) -> Maybe[_coconut_typevar_A_0]:  #443 (line in Coconut source)
    return _coconut_tail_call_of(either)(  #443 (line in Coconut source)
        const(nothing), _coconut_partial(_A.decode, tp), convertFromBase(Base64URLUnpadded(), s.encode()))  #444 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decoded)  #443 (line in Coconut source)


if TYPE_CHECKING:  #448 (line in Coconut source)
    @_coconut_tco  #448 (line in Coconut source)
    def _sign(signer: EncodeSigner, message: str) -> str:  #448 (line in Coconut source)
        """The signature of a message, in base 64."""  #448 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #448 (line in Coconut source)
            if _coconut.isinstance(signer, EncodeHMACSecret) or _coconut.isinstance(signer, EncodeRSAPrivateKey):  #448 (line in Coconut source)
                pass  #448 (line in Coconut source)
            else:  #448 (line in Coconut source)
                _coconut.match_must_be_total(signer)  #448 (line in Coconut source)
        if _coconut.isinstance(signer, EncodeHMACSecret):  #451 (line in Coconut source)
            secret = signer.secret  #451 (line in Coconut source)
            return convertToBase(  #452 (line in Coconut source)
                Base64URLUnpadded(), hmac(SHA256(), secret, message.encode())  #453 (line in Coconut source)
                ).decode()  #454 (line in Coconut source)
        if _coconut.isinstance(signer, EncodeRSAPrivateKey):  #455 (line in Coconut source)
            key = signer.key  #455 (line in Coconut source)
            _coconut_case_match_to_3 = _RSA.sign(nothing, Just(SHA256()), key, message.encode())  #456 (line in Coconut source)
            _coconut_case_match_check_3 = False  # type: _coconut.bool  #457 (line in Coconut source)
            if TYPE_CHECKING:  #457 (line in Coconut source)
                _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #457 (line in Coconut source)
                _coconut_match_set_name_signature = _coconut.unmatched  #457 (line in Coconut source)
                signature = _coconut.unmatched  #457 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #457 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_fields(_coconut_case_match_to_3, Right, 'Right', 1)  # type: _coconut_matched_fields  #457 (line in Coconut source)
                if _coconut_match_temp_30 is not None:  #457 (line in Coconut source)
                    _coconut_match_set_name_signature = _coconut_match_temp_30[0]  #457 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #457 (line in Coconut source)
            if _coconut_case_match_check_3:  #457 (line in Coconut source)
                signature = _coconut_match_set_name_signature  #457 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #457 (line in Coconut source)
                return convertToBase(Base64URLUnpadded(), signature).decode()  #458 (line in Coconut source)
            if _coconut_case_match_check_3 is False:  #459 (line in Coconut source)
                if TYPE_CHECKING:  #459 (line in Coconut source)
                    _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #459 (line in Coconut source)
                    _coconut_match_set_name_err = _coconut.unmatched  #459 (line in Coconut source)
                    err = _coconut.unmatched  #459 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_3, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #459 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_fields(_coconut_case_match_to_3, Left, 'Left', 1)  # type: _coconut_matched_fields  #459 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #459 (line in Coconut source)
                        _coconut_match_set_name_err = _coconut_match_temp_31[0]  #459 (line in Coconut source)
                        _coconut_case_match_check_3 = True  #459 (line in Coconut source)
                if _coconut_case_match_check_3:  #459 (line in Coconut source)
                    err = _coconut_match_set_name_err  #459 (line in Coconut source)
                if _coconut_case_match_check_3 is True:  #459 (line in Coconut source)
                    raise ValueError(f"Web.JWT: can't sign with this key: {err}")  #460 (line in Coconut source)


            if _coconut_case_match_check_3 is False:  #456 (line in Coconut source)
                if TYPE_CHECKING:  #456 (line in Coconut source)
                    _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #456 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #456 (line in Coconut source)
                        _coconut.match_already_handled()  #456 (line in Coconut source)
                    else:  #456 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_case_match_to_3)  #456 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_case_match_to_3)  #456 (line in Coconut source)

            return None  #455 (line in Coconut source)
        raise _coconut.NotImplementedError  #448 (line in Coconut source)
else:  #448 (line in Coconut source)
    @_coconut_tco  #448 (line in Coconut source)
    @_coconut_match_params('1 signer, message', {"signer": 'EncodeSigner', "message": 'str', "return": 'str'})  #448 (line in Coconut source)
    def _sign(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #448 (line in Coconut source)
        """The signature of a message, in base 64."""  #448 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #448 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #448 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #448 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #448 (line in Coconut source)
        if not _coconut_match_check_6:  #451 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #451 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("message" in _coconut_match_kwargs)):  #451 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0]  #451 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("message")  #451 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_32, EncodeHMACSecret):  #451 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_temp_32 if _coconut_type(_coconut_match_temp_32) is EncodeHMACSecret and _coconut.len(_coconut_match_temp_32) == 1 else _coconut_match_data_fields(_coconut_match_temp_32, EncodeHMACSecret, 'EncodeHMACSecret', 1)  #451 (line in Coconut source)
                    _coconut_match_set_name_message = _coconut_match_temp_33  #451 (line in Coconut source)
                    if _coconut_match_temp_34 is not None:  #451 (line in Coconut source)
                        _coconut_match_set_name_secret = _coconut_match_temp_34[0]  #451 (line in Coconut source)
                        if not _coconut_match_kwargs:  #451 (line in Coconut source)
                            _coconut_match_check_6 = True  #451 (line in Coconut source)
            if _coconut_match_check_6:  #451 (line in Coconut source)
                secret = _coconut_match_set_name_secret  #451 (line in Coconut source)
                message = _coconut_match_set_name_message  #451 (line in Coconut source)

                return _coconut_tail_call_of(convertToBase(  #452 (line in Coconut source)
                    Base64URLUnpadded(), hmac(SHA256(), secret, message.encode())  #453 (line in Coconut source)
                    ).decode)()  #454 (line in Coconut source)

        if not _coconut_match_check_6:  #455 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #455 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("message" in _coconut_match_kwargs)):  #455 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[0]  #455 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("message")  #455 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_35, EncodeRSAPrivateKey):  #455 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_temp_35 if _coconut_type(_coconut_match_temp_35) is EncodeRSAPrivateKey and _coconut.len(_coconut_match_temp_35) == 1 else _coconut_match_data_fields(_coconut_match_temp_35, EncodeRSAPrivateKey, 'EncodeRSAPrivateKey', 1)  #455 (line in Coconut source)
                    _coconut_match_set_name_message = _coconut_match_temp_36  #455 (line in Coconut source)
                    if _coconut_match_temp_37 is not None:  #455 (line in Coconut source)
                        _coconut_match_set_name_key = _coconut_match_temp_37[0]  #455 (line in Coconut source)
                        if not _coconut_match_kwargs:  #455 (line in Coconut source)
                            _coconut_match_check_6 = True  #455 (line in Coconut source)
            if _coconut_match_check_6:  #455 (line in Coconut source)
                key = _coconut_match_set_name_key  #455 (line in Coconut source)
                message = _coconut_match_set_name_message  #455 (line in Coconut source)

                _coconut_case_match_to_3 = _RSA.sign(nothing, Just(SHA256()), key, message.encode())  #456 (line in Coconut source)
                _coconut_case_match_check_3 = False  # type: _coconut.bool  #457 (line in Coconut source)
                if TYPE_CHECKING:  #457 (line in Coconut source)
                    _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #457 (line in Coconut source)
                    _coconut_match_set_name_signature = _coconut.unmatched  #457 (line in Coconut source)
                    signature = _coconut.unmatched  #457 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_3, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #457 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_fields(_coconut_case_match_to_3, Right, 'Right', 1)  # type: _coconut_matched_fields  #457 (line in Coconut source)
                    if _coconut_match_temp_30 is not None:  #457 (line in Coconut source)
                        _coconut_match_set_name_signature = _coconut_match_temp_30[0]  #457 (line in Coconut source)
                        _coconut_case_match_check_3 = True  #457 (line in Coconut source)
                if _coconut_case_match_check_3:  #457 (line in Coconut source)
                    signature = _coconut_match_set_name_signature  #457 (line in Coconut source)
                if _coconut_case_match_check_3 is True:  #457 (line in Coconut source)
                    return _coconut_tail_call_of(convertToBase(Base64URLUnpadded(), signature).decode)()  #458 (line in Coconut source)
                if _coconut_case_match_check_3 is False:  #459 (line in Coconut source)
                    if TYPE_CHECKING:  #459 (line in Coconut source)
                        _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #459 (line in Coconut source)
                        _coconut_match_set_name_err = _coconut.unmatched  #459 (line in Coconut source)
                        err = _coconut.unmatched  #459 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_3, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #459 (line in Coconut source)
                        _coconut_match_temp_31 = _coconut_match_fields(_coconut_case_match_to_3, Left, 'Left', 1)  # type: _coconut_matched_fields  #459 (line in Coconut source)
                        if _coconut_match_temp_31 is not None:  #459 (line in Coconut source)
                            _coconut_match_set_name_err = _coconut_match_temp_31[0]  #459 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #459 (line in Coconut source)
                    if _coconut_case_match_check_3:  #459 (line in Coconut source)
                        err = _coconut_match_set_name_err  #459 (line in Coconut source)
                    if _coconut_case_match_check_3 is True:  #459 (line in Coconut source)
                        raise ValueError(f"Web.JWT: can't sign with this key: {err}")  #460 (line in Coconut source)


                if _coconut_case_match_check_3 is False:  #456 (line in Coconut source)
                    if TYPE_CHECKING:  #456 (line in Coconut source)
                        _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #456 (line in Coconut source)
                        if _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #456 (line in Coconut source)
                            _coconut.match_already_handled()  #456 (line in Coconut source)
                        else:  #456 (line in Coconut source)
                            _coconut.match_must_be_total(_coconut_case_match_to_3)  #456 (line in Coconut source)
                            _coconut.match_unhandled(_coconut_case_match_to_3)  #456 (line in Coconut source)


        if _coconut_match_check_6 is False:  #448 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _sign', _coconut_match_args, _coconut_match_kwargs)  #448 (line in Coconut source)




if TYPE_CHECKING:  #463 (line in Coconut source)
    @_coconut_tco  #463 (line in Coconut source)
    def _signed(signer: VerifySigner, signature: Signature, message: str) -> bool:  #463 (line in Coconut source)
        """Whether a signature is of a message."""  #463 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_4() -> None:  #463 (line in Coconut source)
            if _coconut.isinstance(signer, VerifyHMACSecret) or _coconut.isinstance(signer, VerifyRSAPrivateKey) or _coconut.isinstance(signer, VerifyRSAPublicKey):  #463 (line in Coconut source)
                pass  #463 (line in Coconut source)
            else:  #463 (line in Coconut source)
                _coconut.match_must_be_total(signer)  #463 (line in Coconut source)
        if _coconut.isinstance(signer, VerifyHMACSecret):  #466 (line in Coconut source)
            secret = signer.secret  #466 (line in Coconut source)
            return signature == Signature(_sign(EncodeHMACSecret(secret), message))  #467 (line in Coconut source)
        if _coconut.isinstance(signer, VerifyRSAPrivateKey):  #468 (line in Coconut source)
            _coconut_case_key_0 = signer.key  #468 (line in Coconut source)
            return signature == Signature(_sign(EncodeRSAPrivateKey(_coconut_case_key_0), message))  #469 (line in Coconut source)
        if _coconut.isinstance(signer, VerifyRSAPublicKey):  #470 (line in Coconut source)
            _coconut_case_key_1 = signer.public  #470 (line in Coconut source)
            return either(  #470 (line in Coconut source)
                const(False),  #471 (line in Coconut source)
                _coconut_partial(_RSA.verify, Just(SHA256()), _coconut_case_key_1, message.encode()),  #472 (line in Coconut source)
                convertFromBase(Base64URLUnpadded(), signature.text.encode()))  #473 (line in Coconut source)


        raise _coconut.NotImplementedError  #463 (line in Coconut source)
else:  #463 (line in Coconut source)
    @_coconut_tco  #463 (line in Coconut source)
    @_coconut_match_params('1 signer, signature, message', {"signer": 'VerifySigner', "signature": 'Signature', "message": 'str', "return": 'bool'})  #463 (line in Coconut source)
    def _signed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #463 (line in Coconut source)
        """Whether a signature is of a message."""  #463 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #463 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #463 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #463 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #463 (line in Coconut source)
        if not _coconut_match_check_7:  #466 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #466 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("signature" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("message" in _coconut_match_kwargs)):  #466 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0]  #466 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("signature")  #466 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("message")  #466 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_38, VerifyHMACSecret):  #466 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_temp_38 if _coconut_type(_coconut_match_temp_38) is VerifyHMACSecret and _coconut.len(_coconut_match_temp_38) == 1 else _coconut_match_data_fields(_coconut_match_temp_38, VerifyHMACSecret, 'VerifyHMACSecret', 1)  #466 (line in Coconut source)
                    _coconut_match_set_name_signature = _coconut_match_temp_39  #466 (line in Coconut source)
                    _coconut_match_set_name_message = _coconut_match_temp_40  #466 (line in Coconut source)
                    if _coconut_match_temp_41 is not None:  #466 (line in Coconut source)
                        _coconut_match_set_name_secret = _coconut_match_temp_41[0]  #466 (line in Coconut source)
                        if not _coconut_match_kwargs:  #466 (line in Coconut source)
                            _coconut_match_check_7 = True  #466 (line in Coconut source)
            if _coconut_match_check_7:  #466 (line in Coconut source)
                secret = _coconut_match_set_name_secret  #466 (line in Coconut source)
                signature = _coconut_match_set_name_signature  #466 (line in Coconut source)
                message = _coconut_match_set_name_message  #466 (line in Coconut source)

                return signature == Signature(_sign(EncodeHMACSecret(secret), message))  #467 (line in Coconut source)

        if not _coconut_match_check_7:  #468 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #468 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("signature" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("message" in _coconut_match_kwargs)):  #468 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[0]  #468 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("signature")  #468 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("message")  #468 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_42, VerifyRSAPrivateKey):  #468 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_temp_42 if _coconut_type(_coconut_match_temp_42) is VerifyRSAPrivateKey and _coconut.len(_coconut_match_temp_42) == 1 else _coconut_match_data_fields(_coconut_match_temp_42, VerifyRSAPrivateKey, 'VerifyRSAPrivateKey', 1)  #468 (line in Coconut source)
                    _coconut_match_set_name_signature = _coconut_match_temp_43  #468 (line in Coconut source)
                    _coconut_match_set_name_message = _coconut_match_temp_44  #468 (line in Coconut source)
                    if _coconut_match_temp_45 is not None:  #468 (line in Coconut source)
                        _coconut_match_set_name_key = _coconut_match_temp_45[0]  #468 (line in Coconut source)
                        if not _coconut_match_kwargs:  #468 (line in Coconut source)
                            _coconut_match_check_7 = True  #468 (line in Coconut source)
            if _coconut_match_check_7:  #468 (line in Coconut source)
                key = _coconut_match_set_name_key  #468 (line in Coconut source)
                signature = _coconut_match_set_name_signature  #468 (line in Coconut source)
                message = _coconut_match_set_name_message  #468 (line in Coconut source)

                return signature == Signature(_sign(EncodeRSAPrivateKey(key), message))  #469 (line in Coconut source)

        if not _coconut_match_check_7:  #470 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #470 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("signature" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("message" in _coconut_match_kwargs)):  #470 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[0]  #470 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("signature")  #470 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("message")  #470 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_46, VerifyRSAPublicKey):  #470 (line in Coconut source)
                    _coconut_match_temp_49 = _coconut_match_temp_46 if _coconut_type(_coconut_match_temp_46) is VerifyRSAPublicKey and _coconut.len(_coconut_match_temp_46) == 1 else _coconut_match_data_fields(_coconut_match_temp_46, VerifyRSAPublicKey, 'VerifyRSAPublicKey', 1)  #470 (line in Coconut source)
                    _coconut_match_set_name_signature = _coconut_match_temp_47  #470 (line in Coconut source)
                    _coconut_match_set_name_message = _coconut_match_temp_48  #470 (line in Coconut source)
                    if _coconut_match_temp_49 is not None:  #470 (line in Coconut source)
                        _coconut_match_set_name_key = _coconut_match_temp_49[0]  #470 (line in Coconut source)
                        if not _coconut_match_kwargs:  #470 (line in Coconut source)
                            _coconut_match_check_7 = True  #470 (line in Coconut source)
            if _coconut_match_check_7:  #470 (line in Coconut source)
                key = _coconut_match_set_name_key  #470 (line in Coconut source)
                signature = _coconut_match_set_name_signature  #470 (line in Coconut source)
                message = _coconut_match_set_name_message  #470 (line in Coconut source)

                return _coconut_tail_call_of(either)(  #470 (line in Coconut source)
                    const(False),  #471 (line in Coconut source)
                    _coconut_partial(_RSA.verify, Just(SHA256()), key, message.encode()),  #472 (line in Coconut source)
                    convertFromBase(Base64URLUnpadded(), signature.text.encode()))  #473 (line in Coconut source)



        if _coconut_match_check_7 is False:  #463 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _signed', _coconut_match_args, _coconut_match_kwargs)  #463 (line in Coconut source)




def encodeSigned(signer: EncodeSigner, header: JOSEHeader, claims: JWTClaimsSet) -> str:  #477 (line in Coconut source)
    """
    encodeSigned :: EncodeSigner -> JOSEHeader -> JWTClaimsSet -> Text
    """  #480 (line in Coconut source)
    alg = HS256() if (_coconut.isinstance)(signer, EncodeHMACSecret) else RS256()  #481 (line in Coconut source)
    message = (  #482 (line in Coconut source)
        f"{_encoded(header._replace(typ=Just('JWT'), alg=Just(alg)))}.{_encoded(claims)}")  #483 (line in Coconut source)
    return f"{message}.{_sign(signer, message)}"  #485 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeSigned)  #477 (line in Coconut source)


def encodeUnsigned(claims: JWTClaimsSet, header: JOSEHeader) -> str:  #488 (line in Coconut source)
    """
    encodeUnsigned :: JWTClaimsSet -> JOSEHeader -> Text
    -- which nobody can believe
    """  #492 (line in Coconut source)
    return f"{_encoded(header._replace(typ=Just('JWT'), alg=Just(HS256())))}.{_encoded(claims)}."  #493 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeUnsigned)  #488 (line in Coconut source)


@_coconut_tco  #496 (line in Coconut source)
def decode(token: str) -> Maybe[Unverified]:  #496 (line in Coconut source)
    """
    decode :: Text -> Maybe (JWT UnverifiedJWT)
    -- without checking its signature: to find out which key it should be
    --  checked with, for example
    """  #501 (line in Coconut source)
    _coconut_case_match_to_4 = token.split(".")  #502 (line in Coconut source)
    _coconut_case_match_check_4 = False  # type: _coconut.bool  #503 (line in Coconut source)
    if TYPE_CHECKING:  #503 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_4,)))  #503 (line in Coconut source)
        _coconut_match_set_name_head = _coconut.unmatched  #503 (line in Coconut source)
        _coconut_match_set_name_body = _coconut.unmatched  #503 (line in Coconut source)
        _coconut_match_set_name_sig = _coconut.unmatched  #503 (line in Coconut source)
        head = _coconut.unmatched  #503 (line in Coconut source)
        body = _coconut.unmatched  #503 (line in Coconut source)
        sig = _coconut.unmatched  #503 (line in Coconut source)
    if (not TYPE_CHECKING and _coconut_type(_coconut_case_match_to_4) in _coconut_iterable_types or _coconut.isinstance(_coconut_case_match_to_4, _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_4, "ndim", 1) != 0)):  #503 (line in Coconut source)
        _coconut_match_temp_50 = _coconut.list(_coconut_case_match_to_4) if TYPE_CHECKING or _coconut_type(_coconut_case_match_to_4) is not _coconut.list else _coconut_case_match_to_4  #503 (line in Coconut source)
        if _coconut.len(_coconut_match_temp_50) >= 3:  #503 (line in Coconut source)
            _coconut_match_set_name_head = _coconut_match_temp_50[0]  #503 (line in Coconut source)
            _coconut_match_set_name_body = _coconut_match_temp_50[1]  #503 (line in Coconut source)
            _coconut_match_set_name_sig = _coconut_match_temp_50[2]  #503 (line in Coconut source)
            _coconut_case_match_check_4 = True  #503 (line in Coconut source)
    if _coconut_case_match_check_4:  #503 (line in Coconut source)
        head = _coconut_match_set_name_head  #503 (line in Coconut source)
        body = _coconut_match_set_name_body  #503 (line in Coconut source)
        sig = _coconut_match_set_name_sig  #503 (line in Coconut source)
    if _coconut_case_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_4, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.list)) and (not _coconut.isinstance(_coconut_case_match_to_4, _coconut.abc.Sequence) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.str_like_types))):  #503 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [head, body, sig, *_]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #503 (line in Coconut source)
    if _coconut_case_match_check_4 is True:  #503 (line in Coconut source)
        return _coconut_tail_call_of(_decoded(JOSEHeader, head).__bind__)(  #504 (line in Coconut source)
            lambda h: _decoded(JWTClaimsSet, body).__fmap__(  #505 (line in Coconut source)
                lambda c: Unverified(h, c, Signature(sig), f"{head}.{body}")))  #506 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #509 (line in Coconut source)
        return nothing  #510 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decode)  #496 (line in Coconut source)


@_coconut_tco  #513 (line in Coconut source)
def verify(signer: VerifySigner, jwt: Unverified) -> Maybe[Verified]:  #513 (line in Coconut source)
    """
    verify :: VerifySigner -> JWT UnverifiedJWT -> Maybe (JWT VerifiedJWT)
    """  #516 (line in Coconut source)
    if _signed(signer, jwt.sig, jwt.signed):  #519 (line in Coconut source)
        return _coconut_tail_call_of(Just)(Verified(jwt.header, jwt.claims, jwt.sig))  #518 (line in Coconut source)
    return nothing  #520 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(verify)  #513 (line in Coconut source)


@_coconut_tco  #524 (line in Coconut source)
def decodeAndVerifySignature(signer: VerifySigner, token: str) -> Maybe[Verified]:  #524 (line in Coconut source)
    """
    decodeAndVerifySignature :: VerifySigner -> Text -> Maybe (JWT VerifiedJWT)
    """  #527 (line in Coconut source)
    return _coconut_tail_call_of(decode(token).__bind__)(lambda jwt: verify(signer, jwt))  #528 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeAndVerifySignature)  #524 (line in Coconut source)


@_coconut_tco  #531 (line in Coconut source)
def tokenIssuer(token: str) -> Maybe[StringOrURI]:  #531 (line in Coconut source)
    """
    tokenIssuer :: Text -> Maybe StringOrURI
    -- who a token says it's from
    """  #535 (line in Coconut source)
    return _coconut_tail_call_of(decode(token).__bind__)(((lambda _coconut_obj: _coconut_obj.claims.iss) if TYPE_CHECKING else _coconut.operator.attrgetter("claims.iss")))  #536 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tokenIssuer)  #531 (line in Coconut source)


__all__ = [  #539 (line in Coconut source)
    "VerifySigner",  #540 (line in Coconut source)
    "VerifyHMACSecret",  #541 (line in Coconut source)
    "VerifyRSAPrivateKey",  #542 (line in Coconut source)
    "VerifyRSAPublicKey",  #543 (line in Coconut source)
    "EncodeSigner",  #544 (line in Coconut source)
    "EncodeHMACSecret",  #545 (line in Coconut source)
    "EncodeRSAPrivateKey",  #546 (line in Coconut source)
    "hmacSecret",  #547 (line in Coconut source)
    "toVerify",  #548 (line in Coconut source)
    "readRsaSecret",  #549 (line in Coconut source)
    "readRsaPublicKey",  #550 (line in Coconut source)
    "StringOrURI",  #551 (line in Coconut source)
    "stringOrURI",  #552 (line in Coconut source)
    "stringOrURIToText",  #553 (line in Coconut source)
    "NumericDate",  #554 (line in Coconut source)
    "numericDate",  #555 (line in Coconut source)
    "secondsSinceEpoch",  #556 (line in Coconut source)
    "Algorithm",  #557 (line in Coconut source)
    "HS256",  #558 (line in Coconut source)
    "RS256",  #559 (line in Coconut source)
    "JOSEHeader",  #560 (line in Coconut source)
    "ClaimsMap",  #561 (line in Coconut source)
    "JWTClaimsSet",  #562 (line in Coconut source)
    "auds",  #563 (line in Coconut source)
    "Signature",  #564 (line in Coconut source)
    "JWT",  #565 (line in Coconut source)
    "Unverified",  #566 (line in Coconut source)
    "Verified",  #567 (line in Coconut source)
    "claims",  #568 (line in Coconut source)
    "header",  #569 (line in Coconut source)
    "signature",  #570 (line in Coconut source)
    "encodeSigned",  #571 (line in Coconut source)
    "encodeUnsigned",  #572 (line in Coconut source)
    "decode",  #573 (line in Coconut source)
    "verify",  #574 (line in Coconut source)
    "decodeAndVerifySignature",  #575 (line in Coconut source)
    "tokenIssuer"]  #576 (line in Coconut source)
