#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xda7bbe9d

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Crypto/JOSE/JWS.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Crypto.JOSE.JWS (the jose package): signed messages (RFC 7515).

    @do
    async def signed(key: JWK) -> JOSE[CompactJWS]:
        header = await makeJWSHeader(key)
        return signJWS(b"message", Identity((header, key)))

    @do
    async def message(key: JWK, text: str) -> JOSE[bytes]:
        jws = await decodeCompact(CompactJWS, text)
        return verifyJWS_(key, jws)

A CompactJWS is text that fits in a URL, a FlattenedJWS is JSON, and a
GeneralJWS is JSON with any number of signatures.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-2])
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



if TYPE_CHECKING:  #18 (line in Coconut source)
    import typing as T  #18 (line in Coconut source)
else:  #18 (line in Coconut source)
    try:  #18 (line in Coconut source)
        T = _coconut.typing  #18 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #18 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #18 (line in Coconut source)

from prelude.base.classes import pure  #20 (line in Coconut source)
from prelude.base.do_notation import do  #21 (line in Coconut source)
from prelude.base.foldable import mapM  #22 (line in Coconut source)
from prelude.base.types import either  #23 (line in Coconut source)
from prelude.base.types import Either  #23 (line in Coconut source)
from prelude.base.types import Just  #23 (line in Coconut source)
from prelude.base.types import Left  #23 (line in Coconut source)
from prelude.base.types import Maybe  #23 (line in Coconut source)
from prelude.base.types import maybe  #23 (line in Coconut source)
from prelude.base.types import nothing  #23 (line in Coconut source)
from prelude.base.types import Right  #23 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Crypto.JOSE.Compact")  # NOQA (re-exported)  #24 (line in Coconut source)
from prelude.Crypto.JOSE.Compact import *  # NOQA (re-exported)  #24 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (re-exported)  #24 (line in Coconut source)
import prelude.Crypto.JOSE.Compact as _Compact  #25 (line in Coconut source)
_coconut_star_import_1 = _coconut_star_import(_coconut.globals(), "prelude.Crypto.JOSE.Error")  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.Crypto.JOSE.Error import *  # NOQA (re-exported)  #26 (line in Coconut source)
_coconut_star_import_1.finish()  # NOQA (re-exported)  #26 (line in Coconut source)
import prelude.Crypto.JOSE.Error as _Error  #27 (line in Coconut source)
_coconut_star_import_2 = _coconut_star_import(_coconut.globals(), "prelude.Crypto.JOSE.Header")  # NOQA (re-exported)  #28 (line in Coconut source)
from prelude.Crypto.JOSE.Header import *  # NOQA (re-exported)  #28 (line in Coconut source)
_coconut_star_import_2.finish()  # NOQA (re-exported)  #28 (line in Coconut source)
import prelude.Crypto.JOSE.Header as _Header  #29 (line in Coconut source)
_coconut_star_import_3 = _coconut_star_import(_coconut.globals(), "prelude.Crypto.JOSE.JWA.JWS")  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Crypto.JOSE.JWA.JWS import *  # NOQA (re-exported)  #30 (line in Coconut source)
_coconut_star_import_3.finish()  # NOQA (re-exported)  #30 (line in Coconut source)
import prelude.Crypto.JOSE.JWA.JWS as _Algs  #31 (line in Coconut source)
_coconut_star_import_4 = _coconut_star_import(_coconut.globals(), "prelude.Crypto.JOSE.JWK")  # NOQA (re-exported)  #32 (line in Coconut source)
from prelude.Crypto.JOSE.JWK import *  # NOQA (re-exported)  #32 (line in Coconut source)
_coconut_star_import_4.finish()  # NOQA (re-exported)  #32 (line in Coconut source)
import prelude.Crypto.JOSE.JWK as _JWK  #33 (line in Coconut source)
from prelude.Crypto.JOSE.JWK.Store import getVerificationKeys  #34 (line in Coconut source)
from prelude.Crypto.JOSE.Types import base64url  #35 (line in Coconut source)
from prelude.Crypto.JOSE.Types import certificates  #35 (line in Coconut source)
from prelude.Crypto.JOSE.Types import certificateText  #35 (line in Coconut source)
from prelude.Crypto.JOSE.Types import fromBase64url  #35 (line in Coconut source)
from prelude.Crypto.JOSE.Types import octets  #35 (line in Coconut source)
import prelude.Data.Aeson as _A  #42 (line in Coconut source)
from prelude.Data.ByteArray import ByteArrayAccess  #43 (line in Coconut source)
from prelude.Data.ByteArray import convert  #43 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #44 (line in Coconut source)
from prelude.Data.X509 import SignedCertificate  #45 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #48 (line in Coconut source)
if TYPE_CHECKING:  #48 (line in Coconut source)
    _Param = _coconut.TypeAliasType("_Param", 'Maybe[HeaderParam[_coconut_typevar_A_0]]', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #48 (line in Coconut source)
else:  #48 (line in Coconut source)
    _Param = _coconut_type_alias('_Param', 'Maybe[HeaderParam[_coconut_typevar_A_0]]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #48 (line in Coconut source)



class JWSHeader(_coconut.NamedTuple("JWSHeader", [("alg", 'HeaderParam[Alg]'), ("jku", '_Param[str]'), ("jwk", '_Param[JWK]'), ("kid", '_Param[str]'), ("x5u", '_Param[str]'), ("x5c", '_Param[_coconut.typing.Sequence[SignedCertificate]]'), ("x5t", '_Param[bytes]'), ("x5tS256", '_Param[bytes]'), ("typ", '_Param[str]'), ("cty", '_Param[str]'), ("crit", 'Maybe[_coconut.typing.Sequence[str]]')])):  #51 (line in Coconut source)
    """
    data JWSHeader p
    -- the algorithm; where the key is (jku, jwk, kid, x5u, x5c, x5t, x5tS256),
    --  which nobody should believe who doesn't know the key already; what kind
    --  of thing the JWS and its message are; and what has to be understood
    """  #69 (line in Coconut source)
    __slots__ = ()  #51 (line in Coconut source)
    _coconut_is_data = True  #51 (line in Coconut source)
    __match_args__ = ('alg', 'jku', 'jwk', 'kid', 'x5u', 'x5c', 'x5t', 'x5tS256', 'typ', 'cty', 'crit')  #51 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #51 (line in Coconut source)
    def __eq__(self, other):  #51 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #51 (line in Coconut source)
    def __hash__(self):  #51 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #51 (line in Coconut source)
    if not TYPE_CHECKING:  #51 (line in Coconut source)
        alg: HeaderParam[Alg]  #51 (line in Coconut source)
        jku: _Param[str]  #51 (line in Coconut source)
        jwk: _Param[JWK]  #51 (line in Coconut source)
        kid: _Param[str]  #51 (line in Coconut source)
        x5u: _Param[str]  #51 (line in Coconut source)
        x5c: _Param[_coconut.typing.Sequence[SignedCertificate]]  #51 (line in Coconut source)
        x5t: _Param[bytes]  #51 (line in Coconut source)
        x5tS256: _Param[bytes]  #51 (line in Coconut source)
        typ: _Param[str]  #51 (line in Coconut source)
        cty: _Param[str]  #51 (line in Coconut source)
        crit: Maybe[_coconut.typing.Sequence[str]]  #51 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #51 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #51 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #51 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #51 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #51 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (alg, jku, jwk, kid, x5u, x5c, x5t, x5tS256, typ, cty, crit,) = _coconut.data_field_getters(11)  #51 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #51 (line in Coconut source)
    def __new__(cls,  #51 (line in Coconut source)
        alg: HeaderParam[Alg],  #52 (line in Coconut source)
        jku: _Param[str]=nothing,  #53 (line in Coconut source)
        jwk: _Param[JWK]=nothing,  #54 (line in Coconut source)
        kid: _Param[str]=nothing,  #55 (line in Coconut source)
        x5u: _Param[str]=nothing,  #56 (line in Coconut source)
        x5c: _Param[_coconut.typing.Sequence[SignedCertificate]]=nothing,  #57 (line in Coconut source)
        x5t: _Param[bytes]=nothing,  #58 (line in Coconut source)
        x5tS256: _Param[bytes]=nothing,  #59 (line in Coconut source)
        typ: _Param[str]=nothing,  #60 (line in Coconut source)
        cty: _Param[str]=nothing,  #61 (line in Coconut source)
        crit: Maybe[_coconut.typing.Sequence[str]]=nothing):  #62 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (alg, jku, jwk, kid, x5u, x5c, x5t, x5tS256, typ, cty, crit))  #51 (line in Coconut source)
    if not TYPE_CHECKING:  #51 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0], 2: __new__.__defaults__[1], 3: __new__.__defaults__[2], 4: __new__.__defaults__[3], 5: __new__.__defaults__[4], 6: __new__.__defaults__[5], 7: __new__.__defaults__[6], 8: __new__.__defaults__[7], 9: __new__.__defaults__[8], 10: __new__.__defaults__[9]}  #51 (line in Coconut source)
        _field_defaults = {"jku": __new__.__defaults__[0], "jwk": __new__.__defaults__[1], "kid": __new__.__defaults__[2], "x5u": __new__.__defaults__[3], "x5c": __new__.__defaults__[4], "x5t": __new__.__defaults__[5], "x5tS256": __new__.__defaults__[6], "typ": __new__.__defaults__[7], "cty": __new__.__defaults__[8], "crit": __new__.__defaults__[9]}  #51 (line in Coconut source)
    __record_syntax__ = True  #70 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('alg', 'jku', 'jwk', 'kid', 'x5u', 'x5c', 'x5t', 'x5tS256', 'typ', 'cty', 'crit'))  #70 (line in Coconut source)

_RESERVED = (  #73 (line in Coconut source)
    "alg", "jku", "jwk", "x5u", "x5t", "x5t#S256", "x5c", "kid", "typ", "cty", "crit")  #74 (line in Coconut source)


def newJWSHeader(protection: Protection, alg: Alg) -> JWSHeader:  #78 (line in Coconut source)
    """newJWSHeader :: (p, Alg) -> JWSHeader p"""  #79 (line in Coconut source)
    return JWSHeader(HeaderParam(protection, alg))  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newJWSHeader)  #78 (line in Coconut source)


@_coconut_tco  #83 (line in Coconut source)
def newJWSHeaderProtected(alg: Alg) -> JWSHeader:  #83 (line in Coconut source)
    """
    newJWSHeaderProtected :: ProtectionSupport p => Alg -> JWSHeader p
    -- with RequiredProtection, as a CompactJWS needs
    """  #87 (line in Coconut source)
    return _coconut_tail_call_of(newJWSHeader)(RequiredProtection(), alg)  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newJWSHeaderProtected)  #83 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #91 (line in Coconut source)

@_coconut_tco  #92 (line in Coconut source)
def _all_in(protection: Protection, x: Maybe[_coconut_typevar_A_1]) -> _Param[_coconut_typevar_A_1]:  #91 (line in Coconut source)
    return _coconut_tail_call_of(x.__fmap__)(lambda y: HeaderParam(protection, y))  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all_in)  #91 (line in Coconut source)


@_coconut_tco  #95 (line in Coconut source)
def makeJWSHeader(  #95 (line in Coconut source)
    key: JWK,  #96 (line in Coconut source)
    protection: Protection=RequiredProtection()  #97 (line in Coconut source)
    ) -> JOSE[JWSHeader]:  #98 (line in Coconut source)
    """
    makeJWSHeader :: (MonadError e m, AsError e, ProtectionSupport p) => JWK -> m (JWSHeader p)
    -- with the best algorithm that the key can be used with, and what the key
    --  says about itself
    """  #103 (line in Coconut source)
    return _coconut_tail_call_of(hoistEither)(bestJWSAlg(key).__fmap__(lambda alg: JWSHeader(  #104 (line in Coconut source)
        HeaderParam(protection, alg),  #105 (line in Coconut source)
        kid=_all_in(protection, key.jwkKid),  #106 (line in Coconut source)
        x5u=_all_in(protection, key.jwkX5u),  #107 (line in Coconut source)
        x5c=_all_in(protection, key.jwkX5c),  #108 (line in Coconut source)
        x5t=_all_in(protection, key.jwkX5t),  #109 (line in Coconut source)
        x5tS256=_all_in(protection, key.jwkX5tS256))))  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeJWSHeader)  #95 (line in Coconut source)


def params(header: JWSHeader) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[bool, (_coconut.typing.Tuple[str, _A.Value])])]:  #114 (line in Coconut source)
    """
    params :: (HasParams a, ProtectionSupport p) => a p -> [(Bool, Pair)]
    -- and whether each is protected
    """  #118 (line in Coconut source)
    return [  #119 (line in Coconut source)
        (isProtected(header.alg), ("alg", header.alg.param.__toJSON__())), *[  #120 (line in Coconut source)
            (isProtected(x.x), (name, _A.toJSON(written(x.x.param))))  #122 (line in Coconut source)
            for name, x, written in _optional_params(header)  #123 (line in Coconut source)
            if (isinstance)(x, Just)],  #124 (line in Coconut source)
        *maybe([], lambda names: [(True, ("crit", _A.toJSON(list(names)))),], header.crit)]  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(params)  #114 (line in Coconut source)


def _optional_params(header: JWSHeader) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[str, _Param[T.Any], _coconut.typing.Callable[[T.Any], T.Any]])]:  #130 (line in Coconut source)
    return [("jku", header.jku, ident),  #131 (line in Coconut source)
        ("jwk", header.jwk, ident),  #132 (line in Coconut source)
        ("kid", header.kid, ident),  #133 (line in Coconut source)
        ("x5u", header.x5u, ident),  #134 (line in Coconut source)
        ("x5c", header.x5c, _coconut_base_compose(_coconut_builtin_partial(map, certificateText), (list, 0, False))),  #135 (line in Coconut source)
        ("x5t", header.x5t, base64url),  #136 (line in Coconut source)
        ("x5t#S256", header.x5tS256, base64url),  #137 (line in Coconut source)
        ("typ", header.typ, ident),  #138 (line in Coconut source)
        ("cty", header.cty, ident)]  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_optional_params)  #130 (line in Coconut source)


_text = _coconut_partial(_A.parseJSON, str)  #143 (line in Coconut source)


@do  #146 (line in Coconut source)
@_coconut_lazy_annotated  #147 (line in Coconut source)
async def parseParams(headers: Headers) -> Either[str, JWSHeader]:  #147 (line in Coconut source)
    """
    parseParams :: (HasParams a, ProtectionSupport p) => Maybe Object -> Maybe Object -> Parser (a p)
    """  #150 (line in Coconut source)
    alg = await headerRequired(_coconut_partial(_A.parseJSON, Alg), "alg", headers)  #151 (line in Coconut source)
    jku = await headerOptional(_text, "jku", headers)  #152 (line in Coconut source)
    jwk = await headerOptional(JWK.__parseJSON__, "jwk", headers)  #153 (line in Coconut source)
    kid = await headerOptional(_text, "kid", headers)  #154 (line in Coconut source)
    x5u = await headerOptional(_text, "x5u", headers)  #155 (line in Coconut source)
    x5c = await headerOptional(certificates, "x5c", headers)  #156 (line in Coconut source)
    x5t = await headerOptional(octets, "x5t", headers)  #157 (line in Coconut source)
    x5tS256 = await headerOptional(octets, "x5t#S256", headers)  #158 (line in Coconut source)
    typ = await headerOptional(_text, "typ", headers)  #159 (line in Coconut source)
    cty = await headerOptional(_text, "cty", headers)  #160 (line in Coconut source)
    _coconut_type_expr_0 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[str]  #161 (line in Coconut source)
    names = await headerOptionalProtected(_coconut_partial(_A.parseJSON, _coconut.Annotated['_coconut.typing.Sequence[str]', _coconut_type_expr_0]), "crit", headers)  #161 (line in Coconut source)
    crit = await parseCrit(_RESERVED, (), headers, names)  #162 (line in Coconut source)
    return Right(JWSHeader(alg, jku, jwk, kid, x5u, x5c, x5t, x5tS256, typ, cty, crit))  #163 (line in Coconut source)


# Signatures:



class Signature(_coconut.NamedTuple("Signature", [("raw", 'Maybe[str]'), ("header", 'JWSHeader'), ("signature", 'bytes')])):  #169 (line in Coconut source)
    """
    data Signature p a
    -- with its protected header as it was written, if it was parsed
    """  #173 (line in Coconut source)

    __slots__ = ()  #169 (line in Coconut source)
    _coconut_is_data = True  #169 (line in Coconut source)
    __match_args__ = ('raw', 'header', 'signature')  #169 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #169 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #169 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #169 (line in Coconut source)
    if not TYPE_CHECKING:  #169 (line in Coconut source)
        raw: Maybe[str]  #169 (line in Coconut source)
        header: JWSHeader  #169 (line in Coconut source)
        signature: bytes  #169 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #169 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #169 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #169 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #169 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #169 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (raw, header, signature,) = _coconut.data_field_getters(3)  #169 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #169 (line in Coconut source)

    def __eq__(self, other: object) -> bool:  #175 (line in Coconut source)
        return (isinstance)(other, Signature) and tuple(self)[1:] == tuple(  #176 (line in Coconut source)
            T.cast(Signature, other)  #177 (line in Coconut source)
            )[1:]  #178 (line in Coconut source)


    def __ne__(self, other: object) -> bool:  #180 (line in Coconut source)
        return not self == other  #180 (line in Coconut source)


    @_coconut_tco  #182 (line in Coconut source)
    def __hash__(self) -> int:  #182 (line in Coconut source)
        return _coconut_tail_call_of(hash)(self.signature)  #182 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('raw', 'header', 'signature'))  #182 (line in Coconut source)

@_coconut_tco  #185 (line in Coconut source)
def rawProtectedHeader(signature: Signature) -> str:  #185 (line in Coconut source)
    """
    rawProtectedHeader :: (HasParams a, ProtectionSupport p) => Signature p a -> ByteString
    -- in base 64, as it was written if it was parsed, since that's what was
    --  signed
    """  #190 (line in Coconut source)
    _coconut_case_match_to_0 = signature.raw  #191 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #192 (line in Coconut source)
    if TYPE_CHECKING:  #192 (line in Coconut source)
        _coconut_match_set_name_text = _coconut.unmatched  #192 (line in Coconut source)
        text = _coconut.unmatched  #192 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #192 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #192 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #192 (line in Coconut source)
            _coconut_match_set_name_text = _coconut_match_temp_0[0]  #192 (line in Coconut source)
            _coconut_case_match_check_0 = True  #192 (line in Coconut source)
    if _coconut_case_match_check_0:  #192 (line in Coconut source)
        text = _coconut_match_set_name_text  #192 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #192 (line in Coconut source)
        return text  #193 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #194 (line in Coconut source)
        protected = [pair for ok, pair in params(signature.header) if ok]  #195 (line in Coconut source)
        if protected:  #196 (line in Coconut source)
            return _coconut_tail_call_of(base64url)(_A.encode(_A.object(protected)))  #196 (line in Coconut source)
        return ""  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rawProtectedHeader)  #185 (line in Coconut source)


def _pairs(signature: Signature) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[str, T.Any])]:  #199 (line in Coconut source)
    _coconut_where_protected_0 = rawProtectedHeader(signature)  #204 (line in Coconut source)
    _coconut_where_unprotected_0 = [pair for ok, pair in params(signature.header) if not ok]  #205 (line in Coconut source)


    return [*([("protected", _coconut_where_protected_0),] if _coconut_where_protected_0 else []),  #200 (line in Coconut source)
        *([("header", _A.object(_coconut_where_unprotected_0)),] if _coconut_where_unprotected_0 else []),  #201 (line in Coconut source)
        ("signature", base64url(signature.signature))]  #202 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pairs)  #199 (line in Coconut source)


@do  #208 (line in Coconut source)
@_coconut_lazy_annotated  #209 (line in Coconut source)
async def _parse_signature(  #209 (line in Coconut source)
    support: Protection,  #210 (line in Coconut source)
    o: T.Mapping[str, _A.Value]  #211 (line in Coconut source)
    ) -> Either[str, Signature]:  #212 (line in Coconut source)
    raw = await _A.fieldMaybe(o, "protected", str)  #213 (line in Coconut source)
    protected = await maybe(Right(frozendict()), _decoded, raw)  #214 (line in Coconut source)
    unprotected = await _A.explicitParseFieldMaybe(  #215 (line in Coconut source)
        _coconut_partial(_A.withObject, "header", Right), o, "header")  #216 (line in Coconut source)
    header = await parseParams(  #218 (line in Coconut source)
        Headers(protected, maybe(frozendict(), ident, unprotected), support))  #219 (line in Coconut source)
    signature = await _A.explicitParseField(octets, o, "signature")  #221 (line in Coconut source)
    return Right(Signature(Just(maybe("", ident, raw)), header, signature))  #222 (line in Coconut source)



@_coconut_tco  #225 (line in Coconut source)
def _decoded(text: str) -> Either[str, T.Mapping[str, _A.Value]]:  #225 (line in Coconut source)
    _coconut_case_match_to_1 = fromBase64url(text)  #226 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #227 (line in Coconut source)
    if TYPE_CHECKING:  #227 (line in Coconut source)
        _coconut_match_set_name_b = _coconut.unmatched  #227 (line in Coconut source)
        b = _coconut.unmatched  #227 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #227 (line in Coconut source)
        _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #227 (line in Coconut source)
        if _coconut_match_temp_1 is not None:  #227 (line in Coconut source)
            _coconut_match_set_name_b = _coconut_match_temp_1[0]  #227 (line in Coconut source)
            _coconut_case_match_check_1 = True  #227 (line in Coconut source)
    if _coconut_case_match_check_1:  #227 (line in Coconut source)
        b = _coconut_match_set_name_b  #227 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #227 (line in Coconut source)
        return _coconut_tail_call_of(_A.eitherDecode(_A.Value, b).__bind__)(_coconut_partial(_A.withObject, "header", Right))  #228 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #229 (line in Coconut source)
        return _coconut_tail_call_of(Left)("base64url-encoded header params: not valid base64url")  #230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decoded)  #225 (line in Coconut source)


def signingInput(signature: Signature, payload: bytes) -> bytes:  #233 (line in Coconut source)
    """signingInput :: … => Signature p a -> Base64Octets -> ByteString"""  #234 (line in Coconut source)
    return f"{rawProtectedHeader(signature)}.{base64url(payload)}".encode()  #235 (line in Coconut source)


# Signed messages:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(signingInput)  #233 (line in Coconut source)


class GeneralJWS(_coconut.NamedTuple("GeneralJWS", [("payload", 'bytes'), ("signatures", '_coconut.typing.Sequence[Signature]')])):  #241 (line in Coconut source)
    """
    type GeneralJWS = JWS [] OptionalProtection
    -- with any number of signatures. The payload isn't to be believed until
    --  it's verified: verifyJWS gives it back
    """  #246 (line in Coconut source)

    __slots__ = ()  #241 (line in Coconut source)
    _coconut_is_data = True  #241 (line in Coconut source)
    __match_args__ = ('payload', 'signatures')  #241 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #241 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #241 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #241 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #241 (line in Coconut source)
    def __eq__(self, other):  #241 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #241 (line in Coconut source)
    def __hash__(self):  #241 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #241 (line in Coconut source)
    if not TYPE_CHECKING:  #241 (line in Coconut source)
        payload: bytes  #241 (line in Coconut source)
        signatures: _coconut.typing.Sequence[Signature]  #241 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #241 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #241 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #241 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #241 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #241 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (payload, signatures,) = _coconut.data_field_getters(2)  #241 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #241 (line in Coconut source)

    def __signatures__(self) -> _coconut.typing.Sequence[Signature]:  #248 (line in Coconut source)
        return self.signatures  #248 (line in Coconut source)


    @_coconut_tco  #250 (line in Coconut source)
    def __toJSON__(self) -> _A.Value:  #250 (line in Coconut source)
        return _coconut_tail_call_of(_A.object)([  #250 (line in Coconut source)
            ("payload", base64url(self.payload)), *(  #251 (line in Coconut source)
                _pairs(self.signatures[0])  #253 (line in Coconut source)
                if len(self.signatures) == 1  #254 (line in Coconut source)
                else [("signatures", [_A.object(_pairs(s)) for s in self.signatures]),])])  #255 (line in Coconut source)


    @staticmethod  #259 (line in Coconut source)
    @_coconut_tco  #260 (line in Coconut source)
    def __parseJSON__(v: _A.Value) -> Either[str, GeneralJWS]:  #260 (line in Coconut source)
        return _coconut_tail_call_of(_A.withObject)("JWS JSON serialization", _general, v)  #261 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('payload', 'signatures'))  #261 (line in Coconut source)

@do  #264 (line in Coconut source)
@_coconut_lazy_annotated  #265 (line in Coconut source)
async def _general(o: T.Mapping[str, _A.Value]) -> Either[str, GeneralJWS]:  #265 (line in Coconut source)
    payload = await _A.explicitParseField(octets, o, "payload")  #266 (line in Coconut source)
    signatures = await (  #267 (line in Coconut source)
        _A.field(o, "signatures", T.List[_A.Value]).__bind__(_coconut_partial(mapM,  #268 (line in Coconut source)
            _coconut_partial(_A.withObject, "signature", _coconut_partial(_parse_signature, Protected()))))  #269 (line in Coconut source)
        if "signatures" in o  #271 (line in Coconut source)
        else _parse_signature(Protected(), o).__fmap__(lambda s: [s,]))  #272 (line in Coconut source)
    return Right(GeneralJWS(payload, signatures))  #274 (line in Coconut source)



class FlattenedJWS(_coconut.NamedTuple("FlattenedJWS", [("payload", 'bytes'), ("signature", 'Signature')])):  #277 (line in Coconut source)
    """
    type FlattenedJWS = JWS Identity OptionalProtection
    """  #280 (line in Coconut source)

    __slots__ = ()  #277 (line in Coconut source)
    _coconut_is_data = True  #277 (line in Coconut source)
    __match_args__ = ('payload', 'signature')  #277 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #277 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #277 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #277 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #277 (line in Coconut source)
    def __eq__(self, other):  #277 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #277 (line in Coconut source)
    def __hash__(self):  #277 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #277 (line in Coconut source)
    if not TYPE_CHECKING:  #277 (line in Coconut source)
        payload: bytes  #277 (line in Coconut source)
        signature: Signature  #277 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #277 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #277 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #277 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #277 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #277 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (payload, signature,) = _coconut.data_field_getters(2)  #277 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #277 (line in Coconut source)

    def __signatures__(self) -> _coconut.typing.Sequence[Signature]:  #282 (line in Coconut source)
        return [self.signature,]  #282 (line in Coconut source)


    @_coconut_tco  #284 (line in Coconut source)
    def __toJSON__(self) -> _A.Value:  #284 (line in Coconut source)
        return _coconut_tail_call_of(_A.object)([  #284 (line in Coconut source)
            ("payload", base64url(self.payload)), *_pairs(self.signature)])  #285 (line in Coconut source)


    @staticmethod  #288 (line in Coconut source)
    @_coconut_tco  #289 (line in Coconut source)
    def __parseJSON__(v: _A.Value) -> Either[str, FlattenedJWS]:  #289 (line in Coconut source)
        return _coconut_tail_call_of(_A.withObject)(  #289 (line in Coconut source)
            "Flattened JWS JSON serialization",  #290 (line in Coconut source)
            _coconut_partial(_flattened, FlattenedJWS, Protected()),  #291 (line in Coconut source)
            v)  #292 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('payload', 'signature'))  #289 (line in Coconut source)

class CompactJWS(_coconut.NamedTuple("CompactJWS", [("payload", 'bytes'), ("signature", 'Signature')])):  #296 (line in Coconut source)
    """
    type CompactJWS = JWS Identity RequiredProtection
    """  #299 (line in Coconut source)

    __slots__ = ()  #296 (line in Coconut source)
    _coconut_is_data = True  #296 (line in Coconut source)
    __match_args__ = ('payload', 'signature')  #296 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #296 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #296 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #296 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #296 (line in Coconut source)
    def __eq__(self, other):  #296 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #296 (line in Coconut source)
    def __hash__(self):  #296 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #296 (line in Coconut source)
    if not TYPE_CHECKING:  #296 (line in Coconut source)
        payload: bytes  #296 (line in Coconut source)
        signature: Signature  #296 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #296 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #296 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #296 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #296 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #296 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (payload, signature,) = _coconut.data_field_getters(2)  #296 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #296 (line in Coconut source)

    def __signatures__(self) -> _coconut.typing.Sequence[Signature]:  #301 (line in Coconut source)
        return [self.signature,]  #301 (line in Coconut source)


    @_coconut_tco  #303 (line in Coconut source)
    def __toJSON__(self) -> _A.Value:  #303 (line in Coconut source)
        return _coconut_tail_call_of(_A.object)([  #303 (line in Coconut source)
            ("payload", base64url(self.payload)), *_pairs(self.signature)])  #304 (line in Coconut source)


    @staticmethod  #307 (line in Coconut source)
    @_coconut_tco  #308 (line in Coconut source)
    def __parseJSON__(v: _A.Value) -> Either[str, CompactJWS]:  #308 (line in Coconut source)
        return _coconut_tail_call_of(_A.withObject)(  #308 (line in Coconut source)
            "Flattened JWS JSON serialization",  #309 (line in Coconut source)
            _coconut_partial(_flattened, CompactJWS, RequiredProtection()),  #310 (line in Coconut source)
            v)  #311 (line in Coconut source)


    def __toCompact__(self) -> _coconut.typing.Sequence[str]:  #314 (line in Coconut source)
        return [rawProtectedHeader(self.signature),  #315 (line in Coconut source)
            base64url(self.payload),  #316 (line in Coconut source)
            base64url(self.signature.signature)]  #317 (line in Coconut source)


    @staticmethod  #320 (line in Coconut source)
    @_coconut_tco  #321 (line in Coconut source)
    def __fromCompact__(parts: _coconut.typing.Sequence[bytes]) -> JOSE[CompactJWS]:  #321 (line in Coconut source)
        return _coconut_tail_call_of(_from_compact)(parts)  #322 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('payload', 'signature'))  #322 (line in Coconut source)

_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #326 (line in Coconut source)

@do  #325 (line in Coconut source)
@_coconut_lazy_annotated  #326 (line in Coconut source)
async def _flattened(  #326 (line in Coconut source)
    constructor: _coconut.typing.Callable[[bytes, Signature], _coconut_typevar_A_2],  #327 (line in Coconut source)
    support: Protection,  #328 (line in Coconut source)
    o: T.Mapping[str, _A.Value]  #329 (line in Coconut source)
    ) -> Either[str, _coconut_typevar_A_2]:  #330 (line in Coconut source)
    if "signatures" in o:  #331 (line in Coconut source)
        return Left('"signatures" member MUST NOT be present')  #332 (line in Coconut source)
    payload = await _A.explicitParseField(octets, o, "payload")  #333 (line in Coconut source)
    signature = await _parse_signature(support, o)  #334 (line in Coconut source)
    return Right(constructor(payload, signature))  #335 (line in Coconut source)



if TYPE_CHECKING:  #338 (line in Coconut source)
    @_coconut_tco  #338 (line in Coconut source)
    def _from_compact(parts: _coconut.typing.Sequence[bytes]) -> JOSE[CompactJWS]:  #338 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((parts,)))  #340 (line in Coconut source)
        if _coconut.isinstance(parts, _coconut.abc.Sequence) and not _coconut.isinstance(parts, (_coconut.str, _coconut.bytes)) and _coconut.len(parts) == 3:  #340 (line in Coconut source)
            header = parts[0]  # pyright: ignore[reportGeneralTypeIssues]  #340 (line in Coconut source)
            payload = parts[1]  # pyright: ignore[reportGeneralTypeIssues]  #340 (line in Coconut source)
            signature = parts[2]  # pyright: ignore[reportGeneralTypeIssues]  #340 (line in Coconut source)
            try:  #341 (line in Coconut source)
                texts = [part.decode() for part in (header, payload, signature)]  #342 (line in Coconut source)
            except UnicodeDecodeError as err:  #343 (line in Coconut source)
                return failing(CompactDecodeFailure(CompactInvalidText(  #344 (line in Coconut source)
                    CompactTextError(0, str(err)))))  #345 (line in Coconut source)
            return either(  #347 (line in Coconut source)
                _coconut_base_compose(JSONDecodeError, (failing, 0, False)),  #348 (line in Coconut source)
                JOSE.__pure__,  #349 (line in Coconut source)
                CompactJWS.__parseJSON__(_A.object(  #350 (line in Coconut source)
                    zip(("protected", "payload", "signature"), texts))))  #351 (line in Coconut source)
        return failing(CompactDecodeFailure(CompactInvalidNumberOfParts(  #354 (line in Coconut source)
            InvalidNumberOfParts(3, len(parts)))))  #355 (line in Coconut source)


#: any of the three
else:  #338 (line in Coconut source)
    @_coconut_tco  #338 (line in Coconut source)
    @_coconut_match_params('0 parts', {"parts": '_coconut.typing.Sequence[bytes]', "return": 'JOSE[CompactJWS]'})  #338 (line in Coconut source)
    def _from_compact(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #338 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #338 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #338 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #338 (line in Coconut source)
        if not _coconut_match_check_0:  #340 (line in Coconut source)
            if _coconut_match_args_len == 1:  #340 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #340 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 3):  #340 (line in Coconut source)
                    _coconut_match_set_name_header = _coconut_match_temp_2[0]  #340 (line in Coconut source)
                    _coconut_match_set_name_payload = _coconut_match_temp_2[1]  #340 (line in Coconut source)
                    _coconut_match_set_name_signature = _coconut_match_temp_2[2]  #340 (line in Coconut source)
                    if not _coconut_match_kwargs:  #340 (line in Coconut source)
                        _coconut_match_check_0 = True  #340 (line in Coconut source)
            if _coconut_match_check_0:  #340 (line in Coconut source)
                header = _coconut_match_set_name_header  #340 (line in Coconut source)
                payload = _coconut_match_set_name_payload  #340 (line in Coconut source)
                signature = _coconut_match_set_name_signature  #340 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #340 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([header, payload, signature])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #340 (line in Coconut source)

                try:  #341 (line in Coconut source)
                    texts = [part.decode() for part in (header, payload, signature)]  #342 (line in Coconut source)
                except UnicodeDecodeError as err:  #343 (line in Coconut source)
                    return _coconut_tail_call_of(failing)(CompactDecodeFailure(CompactInvalidText(  #344 (line in Coconut source)
                        CompactTextError(0, str(err)))))  #345 (line in Coconut source)
                return _coconut_tail_call_of(either)(_coconut_base_compose(  #347 (line in Coconut source)
                    JSONDecodeError, (failing, 0, False)),  #348 (line in Coconut source)
                    JOSE.__pure__,  #349 (line in Coconut source)
                    CompactJWS.__parseJSON__(_A.object(  #350 (line in Coconut source)
                        zip(("protected", "payload", "signature"), texts))))  #351 (line in Coconut source)

        if not _coconut_match_check_0:  #354 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("parts" in _coconut_match_kwargs)):  #354 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("parts")  #354 (line in Coconut source)
                _coconut_match_set_name_parts = _coconut_match_temp_3  #354 (line in Coconut source)
                if not _coconut_match_kwargs:  #354 (line in Coconut source)
                    _coconut_match_check_0 = True  #354 (line in Coconut source)
            if _coconut_match_check_0:  #354 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #354 (line in Coconut source)

                return _coconut_tail_call_of(failing)(CompactDecodeFailure(CompactInvalidNumberOfParts(  #354 (line in Coconut source)
                    InvalidNumberOfParts(3, len(parts)))))  #355 (line in Coconut source)




        if _coconut_match_check_0 is False:  #338 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _from_compact', _coconut_match_args, _coconut_match_kwargs)  #338 (line in Coconut source)




if TYPE_CHECKING:  #360 (line in Coconut source)
    JWS = _coconut.TypeAliasType("JWS", '_coconut.typing.Union[GeneralJWS, FlattenedJWS, CompactJWS]')  # type: _coconut.typing.TypeAlias  #360 (line in Coconut source)
else:  #360 (line in Coconut source)
    JWS = _coconut_type_alias('JWS', '_coconut.typing.Union[GeneralJWS, FlattenedJWS, CompactJWS]', _coconut.globals())  #360 (line in Coconut source)



@_coconut_tco  #363 (line in Coconut source)
def signatures(jws: JWS) -> _coconut.typing.Sequence[Signature]:  #363 (line in Coconut source)
    """signatures :: Foldable t => Fold (JWS t p a) (Signature p a)"""  #364 (line in Coconut source)
    return _coconut_tail_call_of(jws.__signatures__)()  #365 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(signatures)  #363 (line in Coconut source)


if TYPE_CHECKING:  #368 (line in Coconut source)
    @_coconut.typing.overload  #368 (line in Coconut source)
    @_coconut_tco  #368 (line in Coconut source)
    def signJWS(payload: ByteArrayAccess, keys: Identity[(_coconut.typing.Tuple[JWSHeader, JWK])]) -> JOSE[T.Any]:  #368 (line in Coconut source)
        """
    signJWS :: (…) => s -> t (a p, JWK) -> m (JWS t p a)
    -- a GeneralJWS for a list of pairs of a header and a key, and for an
    --  Identity with one pair, a CompactJWS if the header's protection is
    --  RequiredProtection, or else a FlattenedJWS
    """  #368 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Identity, 'Identity', 1)  # type: _coconut_matched_fields  #377 (line in Coconut source)
        if _coconut.isinstance(keys, Identity) and _coconut.bool():  #377 (line in Coconut source)
            raise _coconut.NotImplementedError  #377 (line in Coconut source)
        raise _coconut.NotImplementedError  #383 (line in Coconut source)
    @_coconut.typing.overload  #368 (line in Coconut source)
    @_coconut_tco  #368 (line in Coconut source)
    def signJWS(payload: ByteArrayAccess, keys: _coconut.typing.Sequence[(_coconut.typing.Tuple[JWSHeader, JWK])]) -> JOSE[GeneralJWS]:  #368 (line in Coconut source)
        """
    signJWS :: (…) => s -> t (a p, JWK) -> m (JWS t p a)
    -- a GeneralJWS for a list of pairs of a header and a key, and for an
    --  Identity with one pair, a CompactJWS if the header's protection is
    --  RequiredProtection, or else a FlattenedJWS
    """  #368 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #368 (line in Coconut source)
    @_coconut_tco  #368 (line in Coconut source)
    def signJWS(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #368 (line in Coconut source)
        """
    signJWS :: (…) => s -> t (a p, JWK) -> m (JWS t p a)
    -- a GeneralJWS for a list of pairs of a header and a key, and for an
    --  Identity with one pair, a CompactJWS if the header's protection is
    --  RequiredProtection, or else a FlattenedJWS
    """  #368 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #368 (line in Coconut source)
else:  #368 (line in Coconut source)
    @_coconut_tco  #368 (line in Coconut source)
    @_coconut_match_params(('2 payload, _coconut_match_arg_1', '0 payload, keys'))  #368 (line in Coconut source)
    def signJWS(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #368 (line in Coconut source)
        """
    signJWS :: (…) => s -> t (a p, JWK) -> m (JWS t p a)
    -- a GeneralJWS for a list of pairs of a header and a key, and for an
    --  Identity with one pair, a CompactJWS if the header's protection is
    --  RequiredProtection, or else a FlattenedJWS
    """  #368 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #368 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #368 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #368 (line in Coconut source)
        if not _coconut_match_check_1:  #377 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("payload" not in _coconut_match_kwargs):  #377 (line in Coconut source)
                _coconut_match_set_name_payload = _coconut_match_args[0]  #377 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1]  #377 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Identity if TYPE_CHECKING or _coconut_type(Identity) is _coconut_type else _coconut_checkable(Identity)):  #377 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Identity, 'Identity', 1)  # type: _coconut_matched_fields  #377 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #377 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_temp_5[0]  #377 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_6, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_6) == 2):  #377 (line in Coconut source)
                            _coconut_match_set_name_header = _coconut_match_temp_6[0]  #377 (line in Coconut source)
                            _coconut_match_set_name_key = _coconut_match_temp_6[1]  #377 (line in Coconut source)
                            if not _coconut_match_kwargs:  #377 (line in Coconut source)
                                _coconut_match_check_1 = True  #377 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #377 (line in Coconut source)
                        _coconut_match_check_1 = None  #377 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_4, Identity, 'Identity', 1, ())  #377 (line in Coconut source)
            if _coconut_match_check_1:  #377 (line in Coconut source)
                payload = _coconut_match_set_name_payload  #377 (line in Coconut source)
                header = _coconut_match_set_name_header  #377 (line in Coconut source)
                key = _coconut_match_set_name_key  #377 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #377 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(payload, Identity((header, key)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #377 (line in Coconut source)

                return _coconut_tail_call_of(_signature(convert(payload), header, key).__fmap__)(_coconut_partial((  #378 (line in Coconut source)
                    CompactJWS  #379 (line in Coconut source)
                    if header.alg.protection == RequiredProtection()  #380 (line in Coconut source)
                    else FlattenedJWS),  #381 (line in Coconut source)
                    convert(payload)))  #382 (line in Coconut source)

        if not _coconut_match_check_1:  #383 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("payload" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("keys" in _coconut_match_kwargs)):  #383 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("payload")  #383 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("keys")  #383 (line in Coconut source)
                _coconut_match_set_name_payload = _coconut_match_temp_7  #383 (line in Coconut source)
                _coconut_match_set_name_keys = _coconut_match_temp_8  #383 (line in Coconut source)
                if not _coconut_match_kwargs:  #383 (line in Coconut source)
                    _coconut_match_check_1 = True  #383 (line in Coconut source)
            if _coconut_match_check_1:  #383 (line in Coconut source)
                payload = _coconut_match_set_name_payload  #383 (line in Coconut source)
                keys = _coconut_match_set_name_keys  #383 (line in Coconut source)

                return _coconut_tail_call_of(JOSE.resolve(  #384 (line in Coconut source)
                    mapM(lambda pair: _signature(convert(payload), *pair), list(keys))  #385 (line in Coconut source)
                    ).__fmap__)(_coconut_partial(GeneralJWS, convert(payload)))  #386 (line in Coconut source)



        if not _coconut_match_check_1:  #368 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def signJWS', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_0)  #368 (line in Coconut source)




@_coconut_tco  #389 (line in Coconut source)
def _signature(payload: bytes, header: JWSHeader, key: JWK) -> JOSE[Signature]:  #389 (line in Coconut source)
    return _coconut_tail_call_of(sign(  #390 (line in Coconut source)
        header.alg.param,  #391 (line in Coconut source)
        key.jwkMaterial,  #392 (line in Coconut source)
        signingInput(Signature(nothing, header, b""), payload)  #393 (line in Coconut source)
        ).__fmap__)(_coconut_partial(Signature, nothing, header))  #394 (line in Coconut source)


# Checking them:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_signature)  #389 (line in Coconut source)


class _coconut_union_ValidationPolicy(_coconut.union_base):  #400 (line in Coconut source)
    """
    data ValidationPolicy = AnyValidated | AllValidated
    -- how many of the signatures have to be right, of those with an algorithm
    --  that's allowed
    """  #405 (line in Coconut source)
    __slots__ = ()  #400 (line in Coconut source)
    if TYPE_CHECKING:  #400 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[AnyValidated], _coconut.typing.Type[AllValidated]], ...]]'  #400 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ValidationPolicy]]'  #400 (line in Coconut source)
    else:  #400 (line in Coconut source)
        _coconut_union_variants = ('AnyValidated', 'AllValidated')  #400 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_ValidationPolicy = _coconut.class_named(_coconut_py_str('ValidationPolicy'))(_coconut_union_ValidationPolicy)  #400 (line in Coconut source)
class AnyValidated(_coconut_union_ValidationPolicy, _coconut.collections.namedtuple("AnyValidated", ()), _coconut.union_variant):  #406 (line in Coconut source)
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

class AllValidated(_coconut_union_ValidationPolicy, _coconut.collections.namedtuple("AllValidated", ()), _coconut.union_variant):  #407 (line in Coconut source)
    __slots__ = ()  #407 (line in Coconut source)
    _coconut_is_data = True  #407 (line in Coconut source)
    __match_args__ = ()  #407 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #407 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #407 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #407 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #407 (line in Coconut source)
    def __eq__(self, other):  #407 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #407 (line in Coconut source)
    def __hash__(self):  #407 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #407 (line in Coconut source)
    if not TYPE_CHECKING:  #407 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #407 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #407 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #407 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #407 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #407 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #407 (line in Coconut source)



if TYPE_CHECKING:  #400 (line in Coconut source)
    ValidationPolicy: _coconut.typing.TypeAlias = AnyValidated | AllValidated  #400 (line in Coconut source)
else:  #400 (line in Coconut source)
    _coconut_union_ValidationPolicy.__union_variants__ = (AnyValidated, AllValidated)  #400 (line in Coconut source)
    _coconut_union_ValidationPolicy.__union__ = _coconut_union_ValidationPolicy  #400 (line in Coconut source)
    ValidationPolicy = _coconut_union_ValidationPolicy  #400 (line in Coconut source)

class ValidationSettings(_coconut.NamedTuple("ValidationSettings", [("algorithms", 'T.AbstractSet[Alg]'), ("validationPolicy", 'ValidationPolicy')])):  #410 (line in Coconut source)
    """
    data ValidationSettings
    """  #416 (line in Coconut source)


    #: defaultValidationSettings :: ValidationSettings
    #: -- every algorithm but Unsecured, and every signature has to be right
    __slots__ = ()  #410 (line in Coconut source)
    _coconut_is_data = True  #410 (line in Coconut source)
    __match_args__ = ('algorithms', 'validationPolicy')  #410 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #410 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #410 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #410 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #410 (line in Coconut source)
    def __eq__(self, other):  #410 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #410 (line in Coconut source)
    def __hash__(self):  #410 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #410 (line in Coconut source)
    if not TYPE_CHECKING:  #410 (line in Coconut source)
        algorithms: T.AbstractSet[Alg]  #410 (line in Coconut source)
        validationPolicy: ValidationPolicy  #410 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #410 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #410 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #410 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #410 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #410 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (algorithms, validationPolicy,) = _coconut.data_field_getters(2)  #410 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #410 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('algorithms', 'validationPolicy'))  #410 (line in Coconut source)

defaultValidationSettings: ValidationSettings = ValidationSettings(  #421 (line in Coconut source)
    frozenset([  #422 (line in Coconut source)
        HS256(), HS384(), HS512(), RS256(), RS384(), RS512(), ES256(), ES384(), ES512(),  #423 (line in Coconut source)
        PS256(), PS384(), PS512(), EdDSA(), ES256K()]),  #424 (line in Coconut source)
    AllValidated())  #426 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #421 (line in Coconut source)


@_coconut_tco  #430 (line in Coconut source)
def verifyJWS(settings: ValidationSettings, store: T.Any, jws: JWS) -> JOSE[bytes]:  #430 (line in Coconut source)
    """
    verifyJWS :: (…) => a -> k -> JWS t p h -> m s
    -- the message, if it's signed with the key, or one of the store's keys
    """  #434 (line in Coconut source)
    return _coconut_tail_call_of(verifyJWSWithPayload)(JOSE.__pure__, settings, store, jws)  #435 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(verifyJWS)  #430 (line in Coconut source)


@_coconut_tco  #438 (line in Coconut source)
def verifyJWS_(store: T.Any, jws: JWS) -> JOSE[bytes]:  #438 (line in Coconut source)
    """
    verifyJWS' :: (…) => k -> JWS t p h -> m s
    -- with the default settings
    """  #442 (line in Coconut source)
    return _coconut_tail_call_of(verifyJWS)(defaultValidationSettings, store, jws)  #443 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(verifyJWS_)  #438 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #447 (line in Coconut source)

@do  #446 (line in Coconut source)
@_coconut_lazy_annotated  #447 (line in Coconut source)
async def verifyJWSWithPayload(  #447 (line in Coconut source)
    read: _coconut.typing.Callable[[bytes], JOSE[_coconut_typevar_A_3]],  #448 (line in Coconut source)
    settings: ValidationSettings,  #449 (line in Coconut source)
    store: T.Any,  #450 (line in Coconut source)
    jws: JWS  #451 (line in Coconut source)
    ) -> JOSE[_coconut_typevar_A_3]:  #452 (line in Coconut source)
    """
    verifyJWSWithPayload :: (…) => (s -> m payload) -> a -> k -> JWS t p h -> m payload
    -- with the message read by a function first, for a store that finds keys
    --  by what it says
    """  #457 (line in Coconut source)
    payload = await read(jws.payload)  #458 (line in Coconut source)
    results = await JOSE.resolve(mapM(  #459 (line in Coconut source)
        _coconut_partial(_validated, store, payload, jws.payload),  #460 (line in Coconut source)
        [s for s in signatures(jws) if s.header.alg.param in settings.algorithms]))  #461 (line in Coconut source)
    _coconut_case_match_to_2 = (settings.validationPolicy, results)  #463 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #464 (line in Coconut source)
    if not TYPE_CHECKING:  #464 (line in Coconut source)
        _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_2) if (_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_2, "ndim", 1) != 0)) else -1  #464 (line in Coconut source)
    if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #464 (line in Coconut source)
        if TYPE_CHECKING:  #464 (line in Coconut source)
            _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #464 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_2,)))  #464 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_2) == 2):  #464 (line in Coconut source)
            _coconut_match_temp_9 = _coconut_case_match_to_2[0]  #464 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_9, AnyValidated if TYPE_CHECKING or _coconut_type(AnyValidated) is _coconut_type else _coconut_checkable(AnyValidated)):  #464 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is AnyValidated and _coconut.len(_coconut_match_temp_9) == 0 else _coconut_match_data_fields(_coconut_match_temp_9, AnyValidated, 'AnyValidated', 0)  #464 (line in Coconut source)
                if _coconut_match_temp_10 is not None:  #464 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #464 (line in Coconut source)
        if _coconut_case_match_check_2 and not (not any(results)):  #464 (line in Coconut source)
            _coconut_case_match_check_2 = False  #464 (line in Coconut source)
            if not TYPE_CHECKING:  #464 (line in Coconut source)
                _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_2) if (_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_2, "ndim", 1) != 0)) else -1  #464 (line in Coconut source)

        if _coconut_case_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_2, _coconut.str_like_types)):  #464 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (AnyValidated(), _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #464 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #464 (line in Coconut source)
        if TYPE_CHECKING:  #464 (line in Coconut source)
            assert not any(results)  #464 (line in Coconut source)
        return failing(JWSNoValidSignatures())  #465 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #466 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #466 (line in Coconut source)
            if TYPE_CHECKING:  #466 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #466 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_2,)))  #466 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_2) == 2):  #466 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_case_match_to_2[0]  #466 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, AllValidated if TYPE_CHECKING or _coconut_type(AllValidated) is _coconut_type else _coconut_checkable(AllValidated)):  #466 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_temp_11 if _coconut_type(_coconut_match_temp_11) is AllValidated and _coconut.len(_coconut_match_temp_11) == 0 else _coconut_match_data_fields(_coconut_match_temp_11, AllValidated, 'AllValidated', 0)  #466 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #466 (line in Coconut source)
                        _coconut_case_match_check_2 = True  #466 (line in Coconut source)
            if _coconut_case_match_check_2 and not (not results):  #466 (line in Coconut source)
                _coconut_case_match_check_2 = False  #466 (line in Coconut source)
                if not TYPE_CHECKING:  #466 (line in Coconut source)
                    _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_2) if (_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_2, "ndim", 1) != 0)) else -1  #466 (line in Coconut source)

            if _coconut_case_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_2, _coconut.str_like_types)):  #466 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (AllValidated(), _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #466 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #466 (line in Coconut source)
            if TYPE_CHECKING:  #466 (line in Coconut source)
                assert not results  #466 (line in Coconut source)
            return failing(JWSNoSignatures())  #467 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #468 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #468 (line in Coconut source)
            if TYPE_CHECKING:  #468 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #468 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_2,)))  #468 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_2) == 2):  #468 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_case_match_to_2[0]  #468 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, AllValidated if TYPE_CHECKING or _coconut_type(AllValidated) is _coconut_type else _coconut_checkable(AllValidated)):  #468 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_temp_13 if _coconut_type(_coconut_match_temp_13) is AllValidated and _coconut.len(_coconut_match_temp_13) == 0 else _coconut_match_data_fields(_coconut_match_temp_13, AllValidated, 'AllValidated', 0)  #468 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #468 (line in Coconut source)
                        _coconut_case_match_check_2 = True  #468 (line in Coconut source)
            if _coconut_case_match_check_2 and not (not all(results)):  #468 (line in Coconut source)
                _coconut_case_match_check_2 = False  #468 (line in Coconut source)

            if _coconut_case_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_2, _coconut.str_like_types)):  #468 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (AllValidated(), _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #468 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #468 (line in Coconut source)
            if TYPE_CHECKING:  #468 (line in Coconut source)
                assert not all(results)  #468 (line in Coconut source)
            return failing(JWSInvalidSignature())  #469 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #470 (line in Coconut source)
        return JOSE.__pure__(payload)  #471 (line in Coconut source)



@do  #474 (line in Coconut source)
@_coconut_lazy_annotated  #475 (line in Coconut source)
async def _validated(  #475 (line in Coconut source)
    store: T.Any,  #476 (line in Coconut source)
    payload: T.Any,  #477 (line in Coconut source)
    message: bytes,  #478 (line in Coconut source)
    signature: Signature  #479 (line in Coconut source)
    ) -> JOSE[bool]:  #480 (line in Coconut source)
    keys = await getVerificationKeys(signature.header, payload, store)  #481 (line in Coconut source)
    alg = signature.header.alg.param  #482 (line in Coconut source)

    def valid(material: KeyMaterial) -> bool:  #484 (line in Coconut source)
        return verify(  #484 (line in Coconut source)
            alg, material, signingInput(signature, message), signature.signature  #485 (line in Coconut source)
            ) == Right(True)  #486 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(valid, None, lambda: {"KeyMaterial": lambda: KeyMaterial, "bool": lambda: bool})  #484 (line in Coconut source)


    if alg == Unsecured():  #488 (line in Coconut source)
        return pure(signature.signature == b"")  #489 (line in Coconut source)
    return pure(any((valid(key.jwkMaterial) for key in keys))) if keys else failing(  #490 (line in Coconut source)
        NoUsableKeys())  #491 (line in Coconut source)



__all__ = [  #495 (line in Coconut source)
    "JWSHeader",  #496 (line in Coconut source)
    "newJWSHeader",  #497 (line in Coconut source)
    "newJWSHeaderProtected",  #498 (line in Coconut source)
    "makeJWSHeader",  #499 (line in Coconut source)
    "params",  #500 (line in Coconut source)
    "parseParams",  #501 (line in Coconut source)
    "Signature",  #502 (line in Coconut source)
    "rawProtectedHeader",  #503 (line in Coconut source)
    "signingInput",  #504 (line in Coconut source)
    "GeneralJWS",  #505 (line in Coconut source)
    "FlattenedJWS",  #506 (line in Coconut source)
    "CompactJWS",  #507 (line in Coconut source)
    "JWS",  #508 (line in Coconut source)
    "signatures",  #509 (line in Coconut source)
    "signJWS",  #510 (line in Coconut source)
    "ValidationPolicy",  #511 (line in Coconut source)
    "AnyValidated",  #512 (line in Coconut source)
    "AllValidated",  #513 (line in Coconut source)
    "ValidationSettings",  #514 (line in Coconut source)
    "defaultValidationSettings",  #515 (line in Coconut source)
    "verifyJWS",  #516 (line in Coconut source)
    "verifyJWS_",  #517 (line in Coconut source)
    "verifyJWSWithPayload"]  #518 (line in Coconut source)
__all__.extend(_Compact.__all__)  # NOQA (re-exported; pyright reads this form)  #520 (line in Coconut source)
__all__.extend(_Error.__all__)  # NOQA (re-exported; pyright reads this form)  #521 (line in Coconut source)
__all__.extend(_Header.__all__)  # NOQA (re-exported; pyright reads this form)  #522 (line in Coconut source)
__all__.extend(_Algs.__all__)  # NOQA (re-exported; pyright reads this form)  #523 (line in Coconut source)
__all__.extend(_JWK.__all__)  # NOQA (re-exported; pyright reads this form)  #524 (line in Coconut source)
