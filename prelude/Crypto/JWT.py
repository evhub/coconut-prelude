#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd6476fa5

# Compiled with Coconut version 3.4.0-post_dev135
# This file was compiled from ../../prelude-source/Crypto/JWT.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Crypto.JWT (the jose package): JSON web tokens, with any kind of key, and
everything that they claim checked.

    @do
    async def login(key: JWK, name: str) -> JOSE[str]:
        now = await liftIO(getCurrentTime)
        header = await makeJWSHeader(key)
        token = await signClaims(key, header, ClaimsSet(
            claimSub=stringOrUri(name),
            claimAud=Just(Audience([stringOrUri("https://example.com").x])),
            claimExp=Just(NumericDate(addUTCTime(nominalDay, now))),
        ))
        return pure(encodeCompact(token))

    settings = defaultJWTValidationSettings((. == stringOrUri("https://example.com").x))

    @do
    async def who(key: JWK, token: str) -> JOSE[ClaimsSet]:
        jwt = await decodeCompact(SignedJWT, token)
        return verifyClaims(settings, key, jwt)

    unIO(runJOSE(who(key, token)))    # Right(the claims), or Left(JWTExpired()), …

The key can also be a JWKSet, such as a server of identities publishes, or
anything else that Crypto.JOSE.JWK.Store describes. (Web.JWT, the jwt package,
is simpler, but only knows HS256 and RS256, and leaves the claims to you.)
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev135', '39', True)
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



if TYPE_CHECKING:  #30 (line in Coconut source)
    import typing as T  #30 (line in Coconut source)
else:  #30 (line in Coconut source)
    try:  #30 (line in Coconut source)
        T = _coconut.typing  #30 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #30 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #30 (line in Coconut source)
from fractions import Fraction  #31 (line in Coconut source)

from prelude.base.classes import liftIO  #33 (line in Coconut source)
from prelude.base.do_notation import do  #34 (line in Coconut source)
from prelude.base.types import Either  #35 (line in Coconut source)
from prelude.base.types import Just  #35 (line in Coconut source)
from prelude.base.types import Left  #35 (line in Coconut source)
from prelude.base.types import Maybe  #35 (line in Coconut source)
from prelude.base.types import maybe  #35 (line in Coconut source)
from prelude.base.types import nothing  #35 (line in Coconut source)
from prelude.base.types import Right  #35 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Crypto.JOSE")  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.Crypto.JOSE import *  # NOQA (re-exported)  #36 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (re-exported)  #36 (line in Coconut source)
import prelude.Crypto.JOSE as _JOSE  #37 (line in Coconut source)
import prelude.Data.Aeson as _A  #38 (line in Coconut source)
from prelude.Data.ByteArray import convert  #39 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #40 (line in Coconut source)
from prelude.Data.Scientific import Scientific  #41 (line in Coconut source)
from prelude.Data.Scientific import unsafeFromRational  #41 (line in Coconut source)
from prelude.Data.Time.Clock import addUTCTime  #42 (line in Coconut source)
from prelude.Data.Time.Clock import getCurrentTime  #42 (line in Coconut source)
from prelude.Data.Time.Clock import NominalDiffTime  #42 (line in Coconut source)
from prelude.Data.Time.Clock import posixSecondsToUTCTime  #42 (line in Coconut source)
from prelude.Data.Time.Clock import secondsToNominalDiffTime  #42 (line in Coconut source)
from prelude.Data.Time.Clock import UTCTime  #42 (line in Coconut source)
from prelude.Data.Time.Clock import utcTimeToPOSIXSeconds  #42 (line in Coconut source)
from prelude.Network.URI import parseURI  #51 (line in Coconut source)
from prelude.Network.URI import URI  #51 (line in Coconut source)
from prelude.Network.URI import uriToString  #51 (line in Coconut source)
from prelude.typevars import TypeForm  #52 (line in Coconut source)


# Claims:


class _coconut_union_StringOrURI(_coconut.union_base):  #58 (line in Coconut source)
    """
    data StringOrURI = Arbitrary Text | OrURI URI
    -- text with a colon in it has to be a URI: stringOrUri makes either
    """  #62 (line in Coconut source)
    __slots__ = ()  #58 (line in Coconut source)
    if TYPE_CHECKING:  #58 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Arbitrary], _coconut.typing.Type[OrURI]], ...]]'  #58 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_StringOrURI]]'  #58 (line in Coconut source)
    else:  #58 (line in Coconut source)
        _coconut_union_variants = ('Arbitrary', 'OrURI')  #58 (line in Coconut source)

    @_coconut_tco  #67 (line in Coconut source)
    def __toJSON__(self: StringOrURI) -> _A.Value:  # pyright: ignore[reportGeneralTypeIssues]  #67 (line in Coconut source)
        return _coconut_tail_call_of(_A.String)(stringOrUriText(self))  #67 (line in Coconut source)


    @staticmethod  #69 (line in Coconut source)
    @_coconut_tco  #70 (line in Coconut source)
    def __parseJSON__(v: _A.Value) -> Either[str, StringOrURI]:  #70 (line in Coconut source)
        return _coconut_tail_call_of(_A.withText)("StringOrURI", _string_or_uri, v)  #71 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #58 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_StringOrURI = _coconut.class_named(_coconut_py_str('StringOrURI'))(_coconut_union_StringOrURI)  #58 (line in Coconut source)
class Arbitrary(_coconut_union_StringOrURI, _coconut.NamedTuple("Arbitrary", [("text", 'str')]), _coconut.union_variant):  #63 (line in Coconut source)
    __slots__ = ()  #63 (line in Coconut source)
    _coconut_is_data = True  #63 (line in Coconut source)
    __match_args__ = ('text',)  #63 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #63 (line in Coconut source)
    def __eq__(self, other):  #63 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #63 (line in Coconut source)
    def __hash__(self):  #63 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #63 (line in Coconut source)
    if not TYPE_CHECKING:  #63 (line in Coconut source)
        text: str  #63 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #63 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #63 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #63 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #63 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #63 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #63 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #63 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #63 (line in Coconut source)
class OrURI(_coconut_union_StringOrURI, _coconut.NamedTuple("OrURI", [("uri", 'URI')]), _coconut.union_variant):  #64 (line in Coconut source)
    __slots__ = ()  #64 (line in Coconut source)
    _coconut_is_data = True  #64 (line in Coconut source)
    __match_args__ = ('uri',)  #64 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #64 (line in Coconut source)
    def __eq__(self, other):  #64 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #64 (line in Coconut source)
    def __hash__(self):  #64 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #64 (line in Coconut source)
    if not TYPE_CHECKING:  #64 (line in Coconut source)
        uri: URI  #64 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #64 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #64 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #64 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #64 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #64 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (uri,) = _coconut.data_field_getters(1)  #64 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #64 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('uri',))  #64 (line in Coconut source)

if TYPE_CHECKING:  #58 (line in Coconut source)
    StringOrURI: _coconut.typing.TypeAlias = Arbitrary | OrURI  #58 (line in Coconut source)
else:  #58 (line in Coconut source)
    _coconut_union_StringOrURI.__union_variants__ = (Arbitrary, OrURI)  #58 (line in Coconut source)
    _coconut_union_StringOrURI.__union__ = _coconut_union_StringOrURI  #58 (line in Coconut source)
    StringOrURI = _coconut_union_StringOrURI  #58 (line in Coconut source)

@_coconut_tco  #74 (line in Coconut source)
def _string_or_uri(s: str) -> Either[str, StringOrURI]:  #74 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(Left("failed to parse StringOrURI"), Right, stringOrUri(s))  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_string_or_uri)  #74 (line in Coconut source)


@_coconut_tco  #78 (line in Coconut source)
def stringOrUri(s: str) -> Maybe[StringOrURI]:  #78 (line in Coconut source)
    """
    stringOrUri :: (Cons s s Char Char, AsEmpty s) => Prism' s StringOrURI
    -- this way, and stringOrUriText the other way
    """  #82 (line in Coconut source)
    if ":" in s:  #83 (line in Coconut source)
        return _coconut_tail_call_of(parseURI(s).__fmap__)(OrURI)  #83 (line in Coconut source)
    return _coconut_tail_call_of(Just)(Arbitrary(s))  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stringOrUri)  #78 (line in Coconut source)


if TYPE_CHECKING:  #86 (line in Coconut source)
    @_coconut_tco  #86 (line in Coconut source)
    def stringOrUriText(s: StringOrURI) -> str:  #86 (line in Coconut source)
        """What stringOrUri makes it from."""  #86 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #86 (line in Coconut source)
            if _coconut.isinstance(s, Arbitrary) or _coconut.isinstance(s, OrURI):  #86 (line in Coconut source)
                pass  #86 (line in Coconut source)
            else:  #86 (line in Coconut source)
                _coconut.match_must_be_total(s)  #86 (line in Coconut source)
        if _coconut.isinstance(s, Arbitrary):  #89 (line in Coconut source)
            text = s.text  #89 (line in Coconut source)
            return text  #89 (line in Coconut source)
        if _coconut.isinstance(s, OrURI):  #90 (line in Coconut source)
            uri = s.uri  #90 (line in Coconut source)
            return uriToString(ident, uri)("")  #90 (line in Coconut source)


        raise _coconut.NotImplementedError  #86 (line in Coconut source)
else:  #86 (line in Coconut source)
    @_coconut_tco  #86 (line in Coconut source)
    @_coconut_match_params('1 s', {"s": 'StringOrURI', "return": 'str'})  #86 (line in Coconut source)
    def stringOrUriText(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #86 (line in Coconut source)
        """What stringOrUri makes it from."""  #86 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #86 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #86 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #86 (line in Coconut source)
        if not _coconut_match_check_0:  #89 (line in Coconut source)
            if _coconut_match_args_len == 1:  #89 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #89 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Arbitrary):  #89 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is Arbitrary and _coconut.len(_coconut_match_temp_0) == 1 else _coconut_match_data_fields(_coconut_match_temp_0, Arbitrary, 'Arbitrary', 1)  #89 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #89 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_1[0]  #89 (line in Coconut source)
                        if not _coconut_match_kwargs:  #89 (line in Coconut source)
                            _coconut_match_check_0 = True  #89 (line in Coconut source)
            if _coconut_match_check_0:  #89 (line in Coconut source)
                text = _coconut_match_set_name_text  #89 (line in Coconut source)

                return text  #89 (line in Coconut source)

        if not _coconut_match_check_0:  #90 (line in Coconut source)
            if _coconut_match_args_len == 1:  #90 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #90 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, OrURI):  #90 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is OrURI and _coconut.len(_coconut_match_temp_2) == 1 else _coconut_match_data_fields(_coconut_match_temp_2, OrURI, 'OrURI', 1)  #90 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #90 (line in Coconut source)
                        _coconut_match_set_name_uri = _coconut_match_temp_3[0]  #90 (line in Coconut source)
                        if not _coconut_match_kwargs:  #90 (line in Coconut source)
                            _coconut_match_check_0 = True  #90 (line in Coconut source)
            if _coconut_match_check_0:  #90 (line in Coconut source)
                uri = _coconut_match_set_name_uri  #90 (line in Coconut source)

                return _coconut_tail_call_of(uriToString(ident, uri))("")  #90 (line in Coconut source)



        if _coconut_match_check_0 is False:  #86 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def stringOrUriText', _coconut_match_args, _coconut_match_kwargs)  #86 (line in Coconut source)




class NumericDate(_coconut.NamedTuple("NumericDate", [("time", 'UTCTime')])):  #93 (line in Coconut source)
    """newtype NumericDate = NumericDate UTCTime"""  #94 (line in Coconut source)

    __slots__ = ()  #93 (line in Coconut source)
    _coconut_is_data = True  #93 (line in Coconut source)
    __match_args__ = ('time',)  #93 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #93 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #93 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #93 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #93 (line in Coconut source)
    def __eq__(self, other):  #93 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #93 (line in Coconut source)
    def __hash__(self):  #93 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #93 (line in Coconut source)
    if not TYPE_CHECKING:  #93 (line in Coconut source)
        time: UTCTime  #93 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #93 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #93 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #93 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #93 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #93 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (time,) = _coconut.data_field_getters(1)  #93 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #93 (line in Coconut source)

    @_coconut_tco  #96 (line in Coconut source)
    def __toJSON__(self) -> _A.Value:  #96 (line in Coconut source)
        _coconut_where_seconds_0 = Fraction(utcTimeToPOSIXSeconds(self.time).seconds())  #99 (line in Coconut source)

        return _coconut_tail_call_of(_A.Number)(  #96 (line in Coconut source)
            _coconut_where_seconds_0.numerator if _coconut_where_seconds_0.denominator == 1 else unsafeFromRational(_coconut_where_seconds_0))  #97 (line in Coconut source)


    @staticmethod  #101 (line in Coconut source)
    @_coconut_tco  #102 (line in Coconut source)
    def __parseJSON__(v: _A.Value) -> Either[str, NumericDate]:  #102 (line in Coconut source)
        return _coconut_tail_call_of(_A.withScientific)("NumericDate", _date, v)  #103 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('time',))  #103 (line in Coconut source)

@_coconut_tco  #106 (line in Coconut source)
def _date(n: _coconut.typing.Union[int, float, Scientific]) -> Either[str, NumericDate]:  #106 (line in Coconut source)
    # (a number such as 1e999999999 would take forever to write out)
    large = (  #108 (line in Coconut source)
        n.base10Exponent > 12 if (isinstance)(n, Scientific) else not abs(n) < 10**12)  #109 (line in Coconut source)
    if large:  #113 (line in Coconut source)
        return _coconut_tail_call_of(Left)("NumericDate too far from now")  #112 (line in Coconut source)
    return _coconut_tail_call_of(Right)(NumericDate(  #114 (line in Coconut source)
            posixSecondsToUTCTime(secondsToNominalDiffTime(Fraction(n)))))  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_date)  #106 (line in Coconut source)


class Audience(_coconut.NamedTuple("Audience", [("audience", '_coconut.typing.Sequence[StringOrURI]')])):  #120 (line in Coconut source)
    """newtype Audience = Audience [StringOrURI]"""  #121 (line in Coconut source)

    __slots__ = ()  #120 (line in Coconut source)
    _coconut_is_data = True  #120 (line in Coconut source)
    __match_args__ = ('audience',)  #120 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #120 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #120 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #120 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #120 (line in Coconut source)
    def __eq__(self, other):  #120 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #120 (line in Coconut source)
    def __hash__(self):  #120 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #120 (line in Coconut source)
    if not TYPE_CHECKING:  #120 (line in Coconut source)
        audience: _coconut.typing.Sequence[StringOrURI]  #120 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #120 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #120 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #120 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #120 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #120 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (audience,) = _coconut.data_field_getters(1)  #120 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #120 (line in Coconut source)

    @_coconut_tco  #123 (line in Coconut source)
    def __toJSON__(self) -> _A.Value:  #123 (line in Coconut source)
        return _coconut_tail_call_of(_A.toJSON)(self.audience[0] if len(self.audience) == 1 else list(self.audience))  #124 (line in Coconut source)


    if TYPE_CHECKING:  #126 (line in Coconut source)
        @staticmethod  #126 (line in Coconut source)
        @_coconut_tco  #126 (line in Coconut source)
        def __parseJSON__(v: _A.Value) -> Either[str, Audience]:  #126 (line in Coconut source)

            _coconut_case_fields_0 = _coconut_match_fields(None, _A.Array, '_A.Array', 1)  # type: _coconut_matched_fields  #129 (line in Coconut source)
            if _coconut.isinstance(v, _A.Array):  #129 (line in Coconut source)
                _coconut_case_v_0 = v  #129 (line in Coconut source)
                _coconut_type_expr_0 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[StringOrURI]  #130 (line in Coconut source)
                return _A.parseJSON(_coconut.Annotated['_coconut.typing.Sequence[StringOrURI]', _coconut_type_expr_0], _coconut_case_v_0).__fmap__(Audience)  #130 (line in Coconut source)
            return _A.parseJSON(StringOrURI, v).__fmap__(lambda s: Audience([s,]))  #131 (line in Coconut source)


    else:  #126 (line in Coconut source)
        @staticmethod  #126 (line in Coconut source)
        @_coconut_tco  #127 (line in Coconut source)
        @_coconut_match_params('0 v', {"v": '_A.Value', "return": 'Either[str, Audience]'}, classdict=_coconut.locals())  #127 (line in Coconut source)
        def __parseJSON__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #127 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #127 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #127 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #127 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #127 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #127 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #127 (line in Coconut source)
            if not _coconut_match_check_1:  #129 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #129 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("v" in _coconut_match_kwargs)):  #129 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("v")  #129 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, _A.Array):  #129 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_4  #129 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, _A.Array, '_A.Array', 1)  # type: _coconut_matched_fields  #129 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #129 (line in Coconut source)
                            if not _coconut_match_kwargs:  #129 (line in Coconut source)
                                _coconut_match_check_1 = True  #129 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #129 (line in Coconut source)
                            _coconut_match_check_1 = None  #129 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_4, _A.Array, '_A.Array', 1, ())  #129 (line in Coconut source)
                if _coconut_match_check_1:  #129 (line in Coconut source)
                    v = _coconut_match_set_name_v  #129 (line in Coconut source)

                    _coconut_type_expr_0 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[StringOrURI]  #130 (line in Coconut source)
                    return _coconut_tail_call_of(_A.parseJSON(_coconut.Annotated['_coconut.typing.Sequence[StringOrURI]', _coconut_type_expr_0], v).__fmap__)(Audience)  #130 (line in Coconut source)

            if not _coconut_match_check_1:  #131 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #131 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("v" in _coconut_match_kwargs)):  #131 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("v")  #131 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_6  #131 (line in Coconut source)
                    if not _coconut_match_kwargs:  #131 (line in Coconut source)
                        _coconut_match_check_1 = True  #131 (line in Coconut source)
                if _coconut_match_check_1:  #131 (line in Coconut source)
                    v = _coconut_match_set_name_v  #131 (line in Coconut source)

                    return _coconut_tail_call_of(_A.parseJSON(StringOrURI, v).__fmap__)(lambda s: Audience([s,]))  #131 (line in Coconut source)



            if not _coconut_match_check_1:  #127 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __parseJSON__', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_0)  #127 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('audience',))  #131 (line in Coconut source)

class ClaimsSet(_coconut.NamedTuple("ClaimsSet", [("claimIss", 'Maybe[StringOrURI]'), ("claimSub", 'Maybe[StringOrURI]'), ("claimAud", 'Maybe[Audience]'), ("claimExp", 'Maybe[NumericDate]'), ("claimNbf", 'Maybe[NumericDate]'), ("claimIat", 'Maybe[NumericDate]'), ("claimJti", 'Maybe[str]'), ("unregisteredClaims", 'T.Mapping[str, _A.Value]')])):  #134 (line in Coconut source)
    """
    data ClaimsSet
    -- who made it, who it's about, who it's for, when it expires, when it
    --  starts to be valid, when it was made, which one it is, and any others

    A type of your own can be what a token claims, if its JSON has the claims
    that are checked, which its method __claimsSet__ gives:
        data Member(claims: ClaimsSet, admin: bool):
            def __claimsSet__(self) -> ClaimsSet = self.claims
    """  #153 (line in Coconut source)
    __slots__ = ()  #134 (line in Coconut source)
    _coconut_is_data = True  #134 (line in Coconut source)
    __match_args__ = ('claimIss', 'claimSub', 'claimAud', 'claimExp', 'claimNbf', 'claimIat', 'claimJti', 'unregisteredClaims')  #134 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #134 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #134 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #134 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #134 (line in Coconut source)
    def __eq__(self, other):  #134 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #134 (line in Coconut source)
    def __hash__(self):  #134 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #134 (line in Coconut source)
    if not TYPE_CHECKING:  #134 (line in Coconut source)
        claimIss: Maybe[StringOrURI]  #134 (line in Coconut source)
        claimSub: Maybe[StringOrURI]  #134 (line in Coconut source)
        claimAud: Maybe[Audience]  #134 (line in Coconut source)
        claimExp: Maybe[NumericDate]  #134 (line in Coconut source)
        claimNbf: Maybe[NumericDate]  #134 (line in Coconut source)
        claimIat: Maybe[NumericDate]  #134 (line in Coconut source)
        claimJti: Maybe[str]  #134 (line in Coconut source)
        unregisteredClaims: T.Mapping[str, _A.Value]  #134 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #134 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #134 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #134 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #134 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #134 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (claimIss, claimSub, claimAud, claimExp, claimNbf, claimIat, claimJti, unregisteredClaims,) = _coconut.data_field_getters(8)  #134 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #134 (line in Coconut source)
    def __new__(cls,  #134 (line in Coconut source)
        claimIss: Maybe[StringOrURI]=nothing,  #135 (line in Coconut source)
        claimSub: Maybe[StringOrURI]=nothing,  #136 (line in Coconut source)
        claimAud: Maybe[Audience]=nothing,  #137 (line in Coconut source)
        claimExp: Maybe[NumericDate]=nothing,  #138 (line in Coconut source)
        claimNbf: Maybe[NumericDate]=nothing,  #139 (line in Coconut source)
        claimIat: Maybe[NumericDate]=nothing,  #140 (line in Coconut source)
        claimJti: Maybe[str]=nothing,  #141 (line in Coconut source)
        unregisteredClaims: T.Mapping[str, _A.Value]=frozendict()):  #142 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (claimIss, claimSub, claimAud, claimExp, claimNbf, claimIat, claimJti, unregisteredClaims))  #134 (line in Coconut source)
    if not TYPE_CHECKING:  #134 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7]}  #134 (line in Coconut source)
        _field_defaults = {"claimIss": __new__.__defaults__[0], "claimSub": __new__.__defaults__[1], "claimAud": __new__.__defaults__[2], "claimExp": __new__.__defaults__[3], "claimNbf": __new__.__defaults__[4], "claimIat": __new__.__defaults__[5], "claimJti": __new__.__defaults__[6], "unregisteredClaims": __new__.__defaults__[7]}  #134 (line in Coconut source)
    __record_syntax__ = True  #154 (line in Coconut source)

    def __claimsSet__(self) -> ClaimsSet:  #156 (line in Coconut source)
        return self  #156 (line in Coconut source)


    @_coconut_tco  #158 (line in Coconut source)
    def __toJSON__(self) -> _A.Value:  #158 (line in Coconut source)
        return _coconut_tail_call_of(_A.Object)(frozendict({**{  #158 (line in Coconut source)
                name: _A.toJSON(x.x)  #160 (line in Coconut source)
                for name, x in _registered(self)  #161 (line in Coconut source)
                if (isinstance)(x, Just)},  #162 (line in Coconut source)
            **{k: v for k, v in self.unregisteredClaims.items() if k not in _REGISTERED}}))  #164 (line in Coconut source)


    @staticmethod  #167 (line in Coconut source)
    @_coconut_tco  #168 (line in Coconut source)
    def __parseJSON__(v: _A.Value) -> Either[str, ClaimsSet]:  #168 (line in Coconut source)
        return _coconut_tail_call_of(_A.withObject)("JWT Claims Set", _claims, v)  #169 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('claimIss', 'claimSub', 'claimAud', 'claimExp', 'claimNbf', 'claimIat', 'claimJti', 'unregisteredClaims'))  #169 (line in Coconut source)

_REGISTERED = ("aud", "exp", "iat", "iss", "jti", "nbf", "sub")  #172 (line in Coconut source)


def _registered(claims: ClaimsSet) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[str, Maybe[T.Any]])]:  #175 (line in Coconut source)
    return [("aud", claims.claimAud),  #176 (line in Coconut source)
        ("exp", claims.claimExp),  #177 (line in Coconut source)
        ("iat", claims.claimIat),  #178 (line in Coconut source)
        ("iss", claims.claimIss),  #179 (line in Coconut source)
        ("jti", claims.claimJti),  #180 (line in Coconut source)
        ("nbf", claims.claimNbf),  #181 (line in Coconut source)
        ("sub", claims.claimSub)]  #182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_registered)  #175 (line in Coconut source)


@do  #186 (line in Coconut source)
@_coconut_lazy_annotated  #187 (line in Coconut source)
async def _claims(o: T.Mapping[str, _A.Value]) -> Either[str, ClaimsSet]:  #187 (line in Coconut source)
    iss = await _A.fieldMaybe(o, "iss", StringOrURI)  #188 (line in Coconut source)
    sub = await _A.fieldMaybe(o, "sub", StringOrURI)  #189 (line in Coconut source)
    aud = await _A.fieldMaybe(o, "aud", Audience)  #190 (line in Coconut source)
    exp = await _A.fieldMaybe(o, "exp", NumericDate)  #191 (line in Coconut source)
    nbf = await _A.fieldMaybe(o, "nbf", NumericDate)  #192 (line in Coconut source)
    iat = await _A.fieldMaybe(o, "iat", NumericDate)  #193 (line in Coconut source)
    jti = await _A.fieldMaybe(o, "jti", str)  #194 (line in Coconut source)
    return Right(ClaimsSet(iss, sub, aud, exp, nbf, iat, jti, frozendict({  #195 (line in Coconut source)
        k: v for k, v in o.items() if k not in _REGISTERED})))  #196 (line in Coconut source)


#: emptyClaimsSet :: ClaimsSet

emptyClaimsSet: ClaimsSet = ClaimsSet()  #201 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #201 (line in Coconut source)


@_coconut_tco  #204 (line in Coconut source)
def addClaim(name: str, value: T.Any, claims: ClaimsSet) -> ClaimsSet:  #204 (line in Coconut source)
    """addClaim :: Text -> Value -> ClaimsSet -> ClaimsSet"""  #205 (line in Coconut source)
    return _coconut_tail_call_of(claims._replace)(unregisteredClaims=frozendict({  #206 (line in Coconut source)
        **claims.unregisteredClaims, name: _A.toJSON(value)}))  #207 (line in Coconut source)


# Checking them:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addClaim)  #204 (line in Coconut source)


class JWTValidationSettings(_coconut.NamedTuple("JWTValidationSettings", [("audiencePredicate", '_coconut.typing.Callable[[StringOrURI], bool]'), ("issuerPredicate", '_coconut.typing.Callable[[StringOrURI], bool]'), ("allowedSkew", 'NominalDiffTime'), ("checkIssuedAt", 'bool'), ("validationSettings", 'ValidationSettings')])):  #214 (line in Coconut source)
    """
    data JWTValidationSettings
    -- who the token may be for, and from; how wrong clocks may be; whether one
    --  can be from the future; and which algorithms it may be signed with
    """  #225 (line in Coconut source)


    __slots__ = ()  #214 (line in Coconut source)
    _coconut_is_data = True  #214 (line in Coconut source)
    __match_args__ = ('audiencePredicate', 'issuerPredicate', 'allowedSkew', 'checkIssuedAt', 'validationSettings')  #214 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #214 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #214 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #214 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #214 (line in Coconut source)
    def __eq__(self, other):  #214 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #214 (line in Coconut source)
    def __hash__(self):  #214 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #214 (line in Coconut source)
    if not TYPE_CHECKING:  #214 (line in Coconut source)
        audiencePredicate: _coconut.typing.Callable[[StringOrURI], bool]  #214 (line in Coconut source)
        issuerPredicate: _coconut.typing.Callable[[StringOrURI], bool]  #214 (line in Coconut source)
        allowedSkew: NominalDiffTime  #214 (line in Coconut source)
        checkIssuedAt: bool  #214 (line in Coconut source)
        validationSettings: ValidationSettings  #214 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #214 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #214 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #214 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #214 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #214 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (audiencePredicate, issuerPredicate, allowedSkew, checkIssuedAt, validationSettings,) = _coconut.data_field_getters(5)  #214 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #214 (line in Coconut source)
    def __new__(cls,  #214 (line in Coconut source)
        audiencePredicate: _coconut.typing.Callable[[StringOrURI], bool],  #215 (line in Coconut source)
        issuerPredicate: _coconut.typing.Callable[[StringOrURI], bool]=const(True),  #216 (line in Coconut source)
        allowedSkew: NominalDiffTime=secondsToNominalDiffTime(0),  #217 (line in Coconut source)
        checkIssuedAt: bool=True,  #218 (line in Coconut source)
        validationSettings: ValidationSettings=defaultValidationSettings):  #219 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (audiencePredicate, issuerPredicate, allowedSkew, checkIssuedAt, validationSettings))  #214 (line in Coconut source)
    if not TYPE_CHECKING:  #214 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0], 2: __new__.__defaults__[1], 3: __new__.__defaults__[2], 4: __new__.__defaults__[3]}  #214 (line in Coconut source)
        _field_defaults = {"issuerPredicate": __new__.__defaults__[0], "allowedSkew": __new__.__defaults__[1], "checkIssuedAt": __new__.__defaults__[2], "validationSettings": __new__.__defaults__[3]}  #214 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('audiencePredicate', 'issuerPredicate', 'allowedSkew', 'checkIssuedAt', 'validationSettings'))  #214 (line in Coconut source)

def defaultJWTValidationSettings(  #228 (line in Coconut source)
    audience: _coconut.typing.Callable[[StringOrURI], bool]  #229 (line in Coconut source)
    ) -> JWTValidationSettings:  #230 (line in Coconut source)
    """
    defaultJWTValidationSettings :: (StringOrURI -> Bool) -> JWTValidationSettings
    -- with a function that says whether an audience is you
    """  #234 (line in Coconut source)
    return JWTValidationSettings(audience)  #235 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(defaultJWTValidationSettings)  #228 (line in Coconut source)


@_coconut_tco  #238 (line in Coconut source)
def validateClaimsSetAt(  #238 (line in Coconut source)
    settings: JWTValidationSettings,  #239 (line in Coconut source)
    now: UTCTime,  #240 (line in Coconut source)
    claims: ClaimsSet  #241 (line in Coconut source)
    ) -> Either[JWTError, ClaimsSet]:  #242 (line in Coconut source)
    """
    validateClaimsSet, at a time of your choice
    """  #245 (line in Coconut source)
    skew = abs(settings.allowedSkew)  #246 (line in Coconut source)
    # (claims that aren't there aren't wrong)
    wrong = [  #248 (line in Coconut source)
        err  #249 (line in Coconut source)
        for ok, err in ((  #250 (line in Coconut source)
                _all(claims.claimExp, lambda d: now < addUTCTime(skew, d.time)),  #252 (line in Coconut source)
                JWTExpired()), (  #253 (line in Coconut source)
                not settings.checkIssuedAt  #256 (line in Coconut source)
                or _all(claims.claimIat, lambda d: d.time <= addUTCTime(skew, now)),  #257 (line in Coconut source)
                JWTIssuedAtFuture()), (  #258 (line in Coconut source)
                _all(claims.claimNbf, lambda d: now >= addUTCTime(-skew, d.time)),  #261 (line in Coconut source)
                JWTNotYetValid()),  #262 (line in Coconut source)
            (_all(claims.claimIss, settings.issuerPredicate), JWTNotInIssuer()), (  #264 (line in Coconut source)
                _all(  #266 (line in Coconut source)
                    claims.claimAud,  #267 (line in Coconut source)
                    lambda aud: any(map(settings.audiencePredicate, aud.audience))),  #268 (line in Coconut source)
                JWTNotInAudience()))  #270 (line in Coconut source)
        if not ok]  #273 (line in Coconut source)
    if wrong:  #275 (line in Coconut source)
        return _coconut_tail_call_of(Left)(wrong[0])  #275 (line in Coconut source)
    return _coconut_tail_call_of(Right)(claims)  #275 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(validateClaimsSetAt)  #238 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #278 (line in Coconut source)

@_coconut_tco  #278 (line in Coconut source)
def _all(x: Maybe[_coconut_typevar_A_0], pred: _coconut.typing.Callable[[_coconut_typevar_A_0], bool]) -> bool:  #278 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(True, pred, x)  #278 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all)  #278 (line in Coconut source)


@do  #281 (line in Coconut source)
@_coconut_lazy_annotated  #282 (line in Coconut source)
async def validateClaimsSet(  #282 (line in Coconut source)
    settings: JWTValidationSettings,  #283 (line in Coconut source)
    claims: ClaimsSet  #284 (line in Coconut source)
    ) -> JOSE[ClaimsSet]:  #285 (line in Coconut source)
    """
    validateClaimsSet :: (MonadTime m, …) => a -> ClaimsSet -> m ClaimsSet
    -- the claims, if they're right for now
    """  #289 (line in Coconut source)
    now = await liftIO(getCurrentTime)  #290 (line in Coconut source)
    return hoistEither(validateClaimsSetAt(settings, now, claims))  #291 (line in Coconut source)


# Tokens:


#: type SignedJWT = SignedJWTWithHeader JWSHeader

SignedJWT = CompactJWS  #298 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #301 (line in Coconut source)

@_coconut_tco  #302 (line in Coconut source)
def _read(tp: TypeForm[_coconut_typevar_A_1], b: bytes) -> JOSE[_coconut_typevar_A_1]:  #301 (line in Coconut source)
    _coconut_case_match_to_0 = _A.eitherDecode(tp, b)  #302 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #303 (line in Coconut source)
    if TYPE_CHECKING:  #303 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #303 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #303 (line in Coconut source)
        x = _coconut_sentinel  #303 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Right):  #303 (line in Coconut source)
        _coconut_match_temp_7 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #303 (line in Coconut source)
        if _coconut_match_temp_7 is not None:  #303 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_7[0]  #303 (line in Coconut source)
            _coconut_case_match_check_0 = True  #303 (line in Coconut source)
    if _coconut_case_match_check_0:  #303 (line in Coconut source)
        x = _coconut_match_set_name_x  #303 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #303 (line in Coconut source)
        return _coconut_tail_call_of(JOSE.__pure__)(x)  #304 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #305 (line in Coconut source)
        if TYPE_CHECKING:  #305 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #305 (line in Coconut source)
            _coconut_match_set_name_message = _coconut_sentinel  #305 (line in Coconut source)
            message = _coconut_sentinel  #305 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Left):  #305 (line in Coconut source)
            _coconut_match_temp_8 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #305 (line in Coconut source)
            if _coconut_match_temp_8 is not None:  #305 (line in Coconut source)
                _coconut_match_set_name_message = _coconut_match_temp_8[0]  #305 (line in Coconut source)
                _coconut_case_match_check_0 = True  #305 (line in Coconut source)
        if _coconut_case_match_check_0:  #305 (line in Coconut source)
            message = _coconut_match_set_name_message  #305 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #305 (line in Coconut source)
            return _coconut_tail_call_of(failing)(JWTClaimsSetDecodeError(message))  #306 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #302 (line in Coconut source)
        if TYPE_CHECKING:  #302 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #302 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #302 (line in Coconut source)
                _coconut.match_already_handled()  #302 (line in Coconut source)
            else:  #302 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #302 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #302 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read)  #301 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #309 (line in Coconut source)

@_coconut_tco  #313 (line in Coconut source)
def unsafeGetJWTPayload(tp: TypeForm[_coconut_typevar_A_2], jwt: CompactJWS) -> JOSE[_coconut_typevar_A_2]:  #309 (line in Coconut source)
    """
    unsafeGetJWTPayload :: (FromJSON payload, AsJWTError e, MonadError e m) => SignedJWT -> m payload
    -- without checking anything, so anyone can have made it up
    """  #313 (line in Coconut source)
    return _coconut_tail_call_of(_read)(tp, jwt.payload)  #314 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsafeGetJWTPayload)  #309 (line in Coconut source)


@_coconut_tco  #317 (line in Coconut source)
def unsafeGetJWTClaimsSet(jwt: CompactJWS) -> JOSE[ClaimsSet]:  #317 (line in Coconut source)
    """
    unsafeGetJWTClaimsSet :: (AsJWTError e, MonadError e m) => SignedJWT -> m ClaimsSet
    """  #320 (line in Coconut source)
    return _coconut_tail_call_of(unsafeGetJWTPayload)(ClaimsSet, jwt)  #321 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsafeGetJWTClaimsSet)  #317 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #325 (line in Coconut source)

@do  #324 (line in Coconut source)
@_coconut_lazy_annotated  #325 (line in Coconut source)
async def verifyJWTAt(  #325 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_3],  #326 (line in Coconut source)
    settings: JWTValidationSettings,  #327 (line in Coconut source)
    store: T.Any,  #328 (line in Coconut source)
    now: UTCTime,  #329 (line in Coconut source)
    jwt: CompactJWS  #330 (line in Coconut source)
    ) -> JOSE[_coconut_typevar_A_3]:  #331 (line in Coconut source)
    """
    verifyJWTAt :: (…) => a -> k -> UTCTime -> SignedJWTWithHeader h -> m payload
    """  #334 (line in Coconut source)
    payload = await verifyJWSWithPayload(  #335 (line in Coconut source)
        _coconut_partial(_read, tp), settings.validationSettings, store, jwt)  #336 (line in Coconut source)
    await hoistEither(  #338 (line in Coconut source)
        validateClaimsSetAt(settings, now, T.cast(T.Any, payload).__claimsSet__()))  #339 (line in Coconut source)
    return JOSE.__pure__(payload)  #341 (line in Coconut source)



_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #345 (line in Coconut source)

@do  #344 (line in Coconut source)
@_coconut_lazy_annotated  #345 (line in Coconut source)
async def verifyJWT(  #345 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_4],  #346 (line in Coconut source)
    settings: JWTValidationSettings,  #347 (line in Coconut source)
    store: T.Any,  #348 (line in Coconut source)
    jwt: CompactJWS  #349 (line in Coconut source)
    ) -> JOSE[_coconut_typevar_A_4]:  #350 (line in Coconut source)
    """
    verifyJWT :: (…) => a -> k -> SignedJWTWithHeader h -> m payload
    -- what it says, as a tp, if it's signed and its claims are right
    """  #354 (line in Coconut source)
    now = await liftIO(getCurrentTime)  #355 (line in Coconut source)
    return verifyJWTAt(tp, settings, store, now, jwt)  #356 (line in Coconut source)



@_coconut_tco  #359 (line in Coconut source)
def verifyClaims(  #359 (line in Coconut source)
    settings: JWTValidationSettings,  #360 (line in Coconut source)
    store: T.Any,  #361 (line in Coconut source)
    jwt: CompactJWS  #362 (line in Coconut source)
    ) -> JOSE[ClaimsSet]:  #363 (line in Coconut source)
    """
    verifyClaims :: (…) => a -> k -> SignedJWTWithHeader h -> m ClaimsSet
    """  #366 (line in Coconut source)
    return _coconut_tail_call_of(verifyJWT)(ClaimsSet, settings, store, jwt)  #367 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(verifyClaims)  #359 (line in Coconut source)


@_coconut_tco  #370 (line in Coconut source)
def verifyClaimsAt(  #370 (line in Coconut source)
    settings: JWTValidationSettings,  #371 (line in Coconut source)
    store: T.Any,  #372 (line in Coconut source)
    now: UTCTime,  #373 (line in Coconut source)
    jwt: CompactJWS  #374 (line in Coconut source)
    ) -> JOSE[ClaimsSet]:  #375 (line in Coconut source)
    """
    verifyClaimsAt :: (…) => a -> k -> UTCTime -> SignedJWTWithHeader h -> m ClaimsSet
    """  #378 (line in Coconut source)
    return _coconut_tail_call_of(verifyJWTAt)(ClaimsSet, settings, store, now, jwt)  #379 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(verifyClaimsAt)  #370 (line in Coconut source)


@_coconut_tco  #382 (line in Coconut source)
def signJWT(key: JWK, header: JWSHeader, payload: T.Any) -> JOSE[CompactJWS]:  #382 (line in Coconut source)
    """
    signJWT :: (…, ToJSON payload) => JWK -> h RequiredProtection -> payload -> m (SignedJWTWithHeader h)
    """  #385 (line in Coconut source)
    return _coconut_tail_call_of(signJWS)(convert(_A.encode(payload)), Identity((header, key)))  #386 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(signJWT)  #382 (line in Coconut source)


@_coconut_tco  #389 (line in Coconut source)
def signClaims(key: JWK, header: JWSHeader, claims: ClaimsSet) -> JOSE[CompactJWS]:  #389 (line in Coconut source)
    """
    signClaims :: (…) => JWK -> h RequiredProtection -> ClaimsSet -> m (SignedJWTWithHeader h)
    """  #392 (line in Coconut source)
    return _coconut_tail_call_of(signJWT)(key, header, claims)  #393 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(signClaims)  #389 (line in Coconut source)


__all__ = [  #396 (line in Coconut source)
    *_JOSE.__all__,  #397 (line in Coconut source)
    "StringOrURI",  #398 (line in Coconut source)
    "Arbitrary",  #399 (line in Coconut source)
    "OrURI",  #400 (line in Coconut source)
    "stringOrUri",  #401 (line in Coconut source)
    "stringOrUriText",  #402 (line in Coconut source)
    "NumericDate",  #403 (line in Coconut source)
    "Audience",  #404 (line in Coconut source)
    "ClaimsSet",  #405 (line in Coconut source)
    "emptyClaimsSet",  #406 (line in Coconut source)
    "addClaim",  #407 (line in Coconut source)
    "JWTValidationSettings",  #408 (line in Coconut source)
    "defaultJWTValidationSettings",  #409 (line in Coconut source)
    "validateClaimsSetAt",  #410 (line in Coconut source)
    "validateClaimsSet",  #411 (line in Coconut source)
    "SignedJWT",  #412 (line in Coconut source)
    "unsafeGetJWTPayload",  #413 (line in Coconut source)
    "unsafeGetJWTClaimsSet",  #414 (line in Coconut source)
    "verifyJWTAt",  #415 (line in Coconut source)
    "verifyJWT",  #416 (line in Coconut source)
    "verifyClaims",  #417 (line in Coconut source)
    "verifyClaimsAt",  #418 (line in Coconut source)
    "signJWT",  #419 (line in Coconut source)
    "signClaims"]  #420 (line in Coconut source)
