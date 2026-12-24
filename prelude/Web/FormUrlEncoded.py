#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1ae9d2f7

# Compiled with Coconut version 3.4.0-post_dev39
# This file was compiled from ../../prelude-source/Web/FormUrlEncoded.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Web.FormUrlEncoded (from the http-api-data package): values as the
application/x-www-form-urlencoded forms that browsers send.

    data User(name: str, age: int, email: Maybe[str], tags: str[])

    urlEncodeAsForm(User("Ann B", 3, nothing, ["x", "y"])) == b"name=Ann%20B&age=3&tags=x&tags=y"
    urlDecodeAsForm(User, b"age=3&name=Ann+B") == Right(User("Ann B", 3, nothing, []))
    urlDecodeAsForm(User, b"age=x&name=") == Left("could not parse: `x' (input does not start with a digit)")

What Haskell infers the type to be is given first. Data types are forms with
their fields' names; to do something else, define __toForm__ and __fromForm__,
a class or static method from a Form to an Either[str, ...].
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev39', '39', True)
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
            _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
            if _coconut_module_name and _coconut_module_name[0].isalpha() and all(c.isalpha() or c.isdigit() for c in _coconut_module_name) and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py")):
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #16 (line in Coconut source)
    import typing as T  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    try:  #16 (line in Coconut source)
        T = _coconut.typing  #16 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #16 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #16 (line in Coconut source)
from collections import abc as _abc  #17 (line in Coconut source)

from prelude.base.classes import asTypeOf  #19 (line in Coconut source)
from prelude.base.classes import bind  #19 (line in Coconut source)
from prelude.base.classes import fmap  #19 (line in Coconut source)
from prelude.base.foldable import traverse  #20 (line in Coconut source)
from prelude.base.instances import defines  #21 (line in Coconut source)
from prelude.base.instances import method  #21 (line in Coconut source)
from prelude.base.show import ShowS  #22 (line in Coconut source)
from prelude.base.show import show  #22 (line in Coconut source)
from prelude.base.show import showParen  #22 (line in Coconut source)
from prelude.base.show import showString  #22 (line in Coconut source)
from prelude.base.show import shows  #22 (line in Coconut source)
from prelude.base.types import Either  #23 (line in Coconut source)
from prelude.base.types import Just  #23 (line in Coconut source)
from prelude.base.types import Left  #23 (line in Coconut source)
from prelude.base.types import Maybe  #23 (line in Coconut source)
from prelude.base.types import Nothing  #23 (line in Coconut source)
from prelude.base.types import Right  #23 (line in Coconut source)
from prelude.base.types import maybe  #23 (line in Coconut source)
from prelude.base.types import nothing  #23 (line in Coconut source)
from prelude.Network.HTTP.Types.URI import urlDecode  #24 (line in Coconut source)
from prelude.Network.HTTP.Types.URI import urlEncode  #24 (line in Coconut source)
from prelude.typevars import TypeForm  #25 (line in Coconut source)
from prelude.util import field_types  #26 (line in Coconut source)
from prelude.util import type_parts  #26 (line in Coconut source)
from prelude.Web.HttpApiData import parseQueryParam  #27 (line in Coconut source)
from prelude.Web.HttpApiData import parseQueryParams  #27 (line in Coconut source)
from prelude.Web.HttpApiData import toQueryParam  #27 (line in Coconut source)


class Form(_coconut.typing.NamedTuple("Form", [("unForm", 'T.Mapping[str, _coconut.typing.Sequence[str]]')])):  #30 (line in Coconut source)
    """
    newtype Form = Form {unForm :: HashMap Text [Text]}
    -- the values of each key; Form.fromList makes one from pairs
    """  #34 (line in Coconut source)

    __slots__ = ()  #30 (line in Coconut source)
    _coconut_is_data = True  #30 (line in Coconut source)
    __match_args__ = ('unForm',)  #30 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #30 (line in Coconut source)
    def __eq__(self, other):  #30 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #30 (line in Coconut source)
    def __hash__(self):  #30 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #30 (line in Coconut source)
    if not TYPE_CHECKING:  #30 (line in Coconut source)
        unForm: T.Mapping[str, _coconut.typing.Sequence[str]]  #30 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #30 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #30 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #30 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #30 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #30 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unForm,) = _coconut.data_field_getters(1)  #30 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #30 (line in Coconut source)

    @staticmethod  #36 (line in Coconut source)
    def fromList(pairs: _coconut.typing.Iterable[(_coconut.typing.Tuple[str, str])]) -> Form:  #37 (line in Coconut source)
        return Form(frozendict(collectby(_coconut.operator.itemgetter((0)), pairs, value_func=_coconut.operator.itemgetter((1)))))  #37 (line in Coconut source)


    def __toList__(self) -> T.List[(_coconut.typing.Tuple[str, str])]:  #39 (line in Coconut source)
        return [(key, value) for key, values in self.unForm.items() for value in values]  #39 (line in Coconut source)


    @_coconut_tco  #41 (line in Coconut source)
    def __mappend__(self, other: Form) -> Form:  #41 (line in Coconut source)
        return _coconut_tail_call_of(Form.fromList)(  #41 (line in Coconut source)
            self.__toList__() + other.__toList__())  #42 (line in Coconut source)


    @staticmethod  #45 (line in Coconut source)
    def __mempty__() -> Form:  #46 (line in Coconut source)
        return Form(frozendict())  #46 (line in Coconut source)


    @_coconut_tco  #48 (line in Coconut source)
    def __showsPrec__(self, d: int) -> ShowS:  #48 (line in Coconut source)
        return _coconut_tail_call_of(showParen)(d > 10, _coconut_base_compose(shows(toListStable(self)), (showString("fromList "), 0, False)))  #49 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unForm',))  #49 (line in Coconut source)

def toListStable(form: Form) -> T.List[(_coconut.typing.Tuple[str, str])]:  #52 (line in Coconut source)
    """
    toListStable :: Form -> [(Text, Text)]
    -- in order of their keys
    """  #56 (line in Coconut source)
    return sorted(form.__toList__(), key=_coconut.operator.itemgetter((0)))  #57 (line in Coconut source)


# Forms as text:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toListStable)  #52 (line in Coconut source)


def urlEncodeParams(pairs: _coconut.typing.Iterable[(_coconut.typing.Tuple[str, str])]) -> bytes:  #63 (line in Coconut source)
    """
    urlEncodeParams :: [(Text, Text)] -> ByteString
    """  #66 (line in Coconut source)
    _coconut_where_escape_0 = lambda s: urlEncode(True, s.encode())  #68 (line in Coconut source)


    return b"&".join((_coconut_where_escape_0(key) + b"=" + _coconut_where_escape_0(value) if value else _coconut_where_escape_0(key) for key, value in pairs))  #67 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(urlEncodeParams)  #63 (line in Coconut source)


@_coconut_tco  #71 (line in Coconut source)
def urlDecodeParams(s: bytes) -> Either[str, T.List[(_coconut.typing.Tuple[str, str])]]:  #71 (line in Coconut source)
    """
    urlDecodeParams :: ByteString -> Either Text [(Text, Text)]
    """  #74 (line in Coconut source)
    pairs = [  #75 (line in Coconut source)
        [urlDecode(True, part).decode("utf-8", "replace") for part in piece.split(b"=")]  #76 (line in Coconut source)
        for piece in s.split(b"&")]  #77 (line in Coconut source)
    wrong = ["=".join(pair) for pair in pairs if len(pair) > 2]  #79 (line in Coconut source)
    if wrong:  #82 (line in Coconut source)
        return _coconut_tail_call_of(Left)(f"not a valid pair: {wrong[0]}")  #81 (line in Coconut source)
    return _coconut_tail_call_of(Right)([(pair[0], "".join(pair[1:])) for pair in pairs])  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(urlDecodeParams)  #71 (line in Coconut source)


@_coconut_tco  #87 (line in Coconut source)
def urlEncodeForm(form: Form) -> bytes:  #87 (line in Coconut source)
    """
    urlEncodeForm :: Form -> ByteString
    """  #90 (line in Coconut source)
    return _coconut_tail_call_of(urlEncodeParams)(form.__toList__())  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(urlEncodeForm)  #87 (line in Coconut source)


@_coconut_tco  #94 (line in Coconut source)
def urlEncodeFormStable(form: Form) -> bytes:  #94 (line in Coconut source)
    """
    urlEncodeFormStable :: Form -> ByteString
    -- in order of the keys
    """  #98 (line in Coconut source)
    return _coconut_tail_call_of(urlEncodeParams)(toListStable(form))  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(urlEncodeFormStable)  #94 (line in Coconut source)


@_coconut_tco  #102 (line in Coconut source)
def urlDecodeForm(s: bytes) -> Either[str, Form]:  #102 (line in Coconut source)
    """
    urlDecodeForm :: ByteString -> Either Text Form
    """  #105 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(Form.fromList, urlDecodeParams(s))  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(urlDecodeForm)  #102 (line in Coconut source)


@_coconut_tco  #109 (line in Coconut source)
def urlEncodeAsForm(x: T.Any) -> bytes:  #109 (line in Coconut source)
    """
    urlEncodeAsForm :: ToForm a => a -> ByteString
    """  #112 (line in Coconut source)
    return _coconut_tail_call_of(urlEncodeForm)(toForm(x))  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(urlEncodeAsForm)  #109 (line in Coconut source)


@_coconut_tco  #116 (line in Coconut source)
def urlEncodeAsFormStable(x: T.Any) -> bytes:  #116 (line in Coconut source)
    """
    urlEncodeAsFormStable :: ToForm a => a -> ByteString
    """  #119 (line in Coconut source)
    return _coconut_tail_call_of(urlEncodeFormStable)(toForm(x))  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(urlEncodeAsFormStable)  #116 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #123 (line in Coconut source)

@_coconut_tco  #123 (line in Coconut source)
def urlDecodeAsForm(tp: TypeForm[_coconut_typevar_A_0], s: bytes) -> Either[str, _coconut_typevar_A_0]:  #123 (line in Coconut source)
    """
    urlDecodeAsForm :: FromForm a => ByteString -> Either Text a
    """  #126 (line in Coconut source)
    return _coconut_tail_call_of((bind))(urlDecodeForm(s), _coconut_partial(fromForm, tp))  #127 (line in Coconut source)


# What's in a form:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(urlDecodeAsForm)  #123 (line in Coconut source)


@_coconut_tco  #133 (line in Coconut source)
def lookupAll(key: str, form: Form) -> _coconut.typing.Sequence[str]:  #133 (line in Coconut source)
    """
    lookupAll :: Text -> Form -> [Text]
    """  #136 (line in Coconut source)
    return _coconut_tail_call_of(form.unForm.get)(key, [])  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupAll)  #133 (line in Coconut source)


@_coconut_tco  #140 (line in Coconut source)
def lookupMaybe(key: str, form: Form) -> Either[str, Maybe[str]]:  #140 (line in Coconut source)
    """
    lookupMaybe :: Text -> Form -> Either Text (Maybe Text)
    """  #143 (line in Coconut source)
    _coconut_case_match_to_0 = list(lookupAll(key, form))  #144 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #145 (line in Coconut source)
    if TYPE_CHECKING:  #145 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #145 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 0):  #145 (line in Coconut source)
        _coconut_case_match_check_0 = True  #145 (line in Coconut source)
    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #145 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [] = Right(nothing)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #145 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #145 (line in Coconut source)
        return _coconut_tail_call_of(Right)(nothing)  #145 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #146 (line in Coconut source)
        if TYPE_CHECKING:  #146 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #146 (line in Coconut source)
            _coconut_match_set_name_value = _coconut_sentinel  #146 (line in Coconut source)
            value = _coconut_sentinel  #146 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 1):  #146 (line in Coconut source)
            _coconut_match_set_name_value = _coconut_case_match_to_0[0]  #146 (line in Coconut source)
            _coconut_case_match_check_0 = True  #146 (line in Coconut source)
        if _coconut_case_match_check_0:  #146 (line in Coconut source)
            value = _coconut_match_set_name_value  #146 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #146 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [value] = Right(Just(value))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #146 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #146 (line in Coconut source)
            return _coconut_tail_call_of(Right)(Just(value))  #146 (line in Coconut source)
    return _coconut_tail_call_of(Left)(f"Duplicate key {show(key)}")  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupMaybe)  #140 (line in Coconut source)


@_coconut_tco  #150 (line in Coconut source)
def lookupUnique(key: str, form: Form) -> Either[str, str]:  #150 (line in Coconut source)
    """
    lookupUnique :: Text -> Form -> Either Text Text
    """  #153 (line in Coconut source)
    return _coconut_tail_call_of((bind))(lookupMaybe(key, form), _coconut_partial(maybe, Left(f"Could not find key {show(key)}"), Right))  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupUnique)  #150 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #157 (line in Coconut source)

@_coconut_tco  #157 (line in Coconut source)
def parseAll(tp: TypeForm[_coconut_typevar_A_1], key: str, form: Form) -> Either[str, _coconut.typing.Sequence[_coconut_typevar_A_1]]:  #157 (line in Coconut source)
    """
    parseAll :: FromHttpApiData v => Text -> Form -> Either Text [v]
    """  #160 (line in Coconut source)
    return _coconut_tail_call_of(parseQueryParams)(tp, lookupAll(key, form))  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseAll)  #157 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #164 (line in Coconut source)

@_coconut_tco  #164 (line in Coconut source)
def parseMaybe(tp: TypeForm[_coconut_typevar_A_2], key: str, form: Form) -> Either[str, Maybe[_coconut_typevar_A_2]]:  #164 (line in Coconut source)
    """
    parseMaybe :: FromHttpApiData v => Text -> Form -> Either Text (Maybe v)
    """  #167 (line in Coconut source)
    return _coconut_tail_call_of((bind))(lookupMaybe(key, form), _coconut_partial(parseQueryParams, tp))  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseMaybe)  #164 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #171 (line in Coconut source)

@_coconut_tco  #171 (line in Coconut source)
def parseUnique(tp: TypeForm[_coconut_typevar_A_3], key: str, form: Form) -> Either[str, _coconut_typevar_A_3]:  #171 (line in Coconut source)
    """
    parseUnique :: FromHttpApiData v => Text -> Form -> Either Text v
    """  #174 (line in Coconut source)
    return _coconut_tail_call_of((bind))(lookupUnique(key, form), _coconut_partial(parseQueryParam, tp))  #175 (line in Coconut source)


# class ToForm and FromForm:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseUnique)  #171 (line in Coconut source)


class FormOptions(_coconut.typing.NamedTuple("FormOptions", [("fieldLabelModifier", '_coconut.typing.Callable[[str], str]')])):  #181 (line in Coconut source)
    """
    data FormOptions = FormOptions {fieldLabelModifier :: String -> String}
    """  #184 (line in Coconut source)


#: defaultFormOptions :: FormOptions
    __slots__ = ()  #181 (line in Coconut source)
    _coconut_is_data = True  #181 (line in Coconut source)
    __match_args__ = ('fieldLabelModifier',)  #181 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #181 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #181 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #181 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #181 (line in Coconut source)
    def __eq__(self, other):  #181 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #181 (line in Coconut source)
    def __hash__(self):  #181 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #181 (line in Coconut source)
    if not TYPE_CHECKING:  #181 (line in Coconut source)
        fieldLabelModifier: _coconut.typing.Callable[[str], str]  #181 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #181 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #181 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #181 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #181 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #181 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fieldLabelModifier,) = _coconut.data_field_getters(1)  #181 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #181 (line in Coconut source)
    def __new__(cls, fieldLabelModifier: _coconut.typing.Callable[[str], str]=ident):  #181 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (fieldLabelModifier,))  #181 (line in Coconut source)
    if not TYPE_CHECKING:  #181 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0]}  #181 (line in Coconut source)
        _field_defaults = {"fieldLabelModifier": __new__.__defaults__[0]}  #181 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fieldLabelModifier',))  #181 (line in Coconut source)

defaultFormOptions: FormOptions = FormOptions()  #188 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #188 (line in Coconut source)


if TYPE_CHECKING:  #191 (line in Coconut source)
    @_coconut_tco  #191 (line in Coconut source)
    def toForm(x: T.Any) -> Form:  #191 (line in Coconut source)
        """
    toForm :: ToForm a => a -> Form
    -- of a data type's fields, of a dict of lists, or of a list of pairs
    """  #191 (line in Coconut source)

        if _coconut.isinstance(x, Form):  #197 (line in Coconut source)
            _coconut_case_x_0 = x  #197 (line in Coconut source)
            return _coconut_case_x_0  #197 (line in Coconut source)
        _coconut_case_x_1 = x  #198 (line in Coconut source)
        if (defines)(_coconut_case_x_1, "__toForm__"):  #198 (line in Coconut source)
            return method(_coconut_case_x_1, "__toForm__")()  #198 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(_abc.Mapping, _coconut.typing.cast(_abc.Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #199 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #199 (line in Coconut source)
            _coconut_case_x_2 = _coconut_sentinel  #199 (line in Coconut source)
            return fromEntriesByKey(_coconut_case_x_2.items())  #199 (line in Coconut source)
        _coconut_case_x_3 = _coconut_sentinel  #200 (line in Coconut source)
        if (hasattr)(_coconut_case_x_3, "_fields"):  #200 (line in Coconut source)
            return genericToForm(defaultFormOptions, _coconut_case_x_3)  #200 (line in Coconut source)
        pairs = _coconut_sentinel  #201 (line in Coconut source)
        return Form.fromList(  #201 (line in Coconut source)
            ((toQueryParam(key), toQueryParam(value)) for key, value in pairs))  #202 (line in Coconut source)


else:  #191 (line in Coconut source)
    @_coconut_tco  #191 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'Form'})  #195 (line in Coconut source)
    def toForm(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #191 (line in Coconut source)
        """
    toForm :: ToForm a => a -> Form
    -- of a data type's fields, of a dict of lists, or of a list of pairs
    """  #191 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #191 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #191 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #191 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #191 (line in Coconut source)
        if not _coconut_match_check_0:  #197 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #197 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #197 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #197 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_0, Form):  #197 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_0  #197 (line in Coconut source)
                    if not _coconut_match_kwargs:  #197 (line in Coconut source)
                        _coconut_match_check_0 = True  #197 (line in Coconut source)
            if _coconut_match_check_0:  #197 (line in Coconut source)
                x = _coconut_match_set_name_x  #197 (line in Coconut source)

                return x  #197 (line in Coconut source)

        if not _coconut_match_check_0:  #198 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #198 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #198 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #198 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_1  #198 (line in Coconut source)
                if not _coconut_match_kwargs:  #198 (line in Coconut source)
                    _coconut_match_check_0 = True  #198 (line in Coconut source)
            if _coconut_match_check_0:  #198 (line in Coconut source)
                x = _coconut_match_set_name_x  #198 (line in Coconut source)
                if (defines)(x, "__toForm__"):  #198 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__toForm__"))()  #198 (line in Coconut source)
                else:  #198 (line in Coconut source)
                    _coconut_match_check_0 = False  #198 (line in Coconut source)

        if not _coconut_match_check_0:  #199 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #199 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #199 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #199 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_2, _abc.Mapping):  #199 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_2  #199 (line in Coconut source)
                    if not _coconut_match_kwargs:  #199 (line in Coconut source)
                        _coconut_match_check_0 = True  #199 (line in Coconut source)
            if _coconut_match_check_0:  #199 (line in Coconut source)
                x = _coconut_match_set_name_x  #199 (line in Coconut source)

                return _coconut_tail_call_of(fromEntriesByKey)(x.items())  #199 (line in Coconut source)

        if not _coconut_match_check_0:  #200 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #200 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #200 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #200 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_3  #200 (line in Coconut source)
                if not _coconut_match_kwargs:  #200 (line in Coconut source)
                    _coconut_match_check_0 = True  #200 (line in Coconut source)
            if _coconut_match_check_0:  #200 (line in Coconut source)
                x = _coconut_match_set_name_x  #200 (line in Coconut source)
                if (hasattr)(x, "_fields"):  #200 (line in Coconut source)

                    return _coconut_tail_call_of(genericToForm)(defaultFormOptions, x)  #200 (line in Coconut source)
                else:  #200 (line in Coconut source)
                    _coconut_match_check_0 = False  #200 (line in Coconut source)

        if not _coconut_match_check_0:  #201 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #201 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("pairs" in _coconut_match_kwargs)):  #201 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("pairs")  #201 (line in Coconut source)
                _coconut_match_set_name_pairs = _coconut_match_temp_4  #201 (line in Coconut source)
                if not _coconut_match_kwargs:  #201 (line in Coconut source)
                    _coconut_match_check_0 = True  #201 (line in Coconut source)
            if _coconut_match_check_0:  #201 (line in Coconut source)
                pairs = _coconut_match_set_name_pairs  #201 (line in Coconut source)

                return _coconut_tail_call_of(Form.fromList)(  #201 (line in Coconut source)
                    ((toQueryParam(key), toQueryParam(value)) for key, value in pairs))  #202 (line in Coconut source)



        if _coconut_match_check_0 is False:  #191 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def toForm:', _coconut_match_args, _coconut_match_kwargs)  #191 (line in Coconut source)




@_coconut_tco  #206 (line in Coconut source)
def fromEntriesByKey(entries: _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, _coconut.typing.Iterable[T.Any]])]) -> Form:  #206 (line in Coconut source)
    """
    fromEntriesByKey :: (ToFormKey k, ToHttpApiData v) => [(k, [v])] -> Form
    """  #209 (line in Coconut source)
    return _coconut_tail_call_of(Form.fromList)(  #210 (line in Coconut source)
        ((toQueryParam(key), toQueryParam(value))  #211 (line in Coconut source)
        for key, values in entries  #212 (line in Coconut source)
        for value in values))  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromEntriesByKey)  #206 (line in Coconut source)


@_coconut_tco  #217 (line in Coconut source)
def genericToForm(opts: FormOptions, x: T.Any) -> Form:  #217 (line in Coconut source)
    """
    genericToForm :: (Generic a, GToForm a (Rep a)) => FormOptions -> a -> Form
    -- fields that are Nothing (or None) aren't there, and those that are lists
    --  are there several times
    """  #222 (line in Coconut source)
    return _coconut_tail_call_of(fromEntriesByKey)(  #223 (line in Coconut source)
        ((opts.fieldLabelModifier(name), _values(getattr(x, name))) for name in x._fields))  #224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(genericToForm)  #217 (line in Coconut source)


if TYPE_CHECKING:  #228 (line in Coconut source)
    def _values(x: T.Any) -> _coconut.typing.Iterable[T.Any]:  #228 (line in Coconut source)
        """What a field has to have in a form."""  #228 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #232 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #233 (line in Coconut source)
        if _coconut.isinstance(x, str):  #231 (line in Coconut source)
            _coconut_case_x_4 = x  #231 (line in Coconut source)
            return [_coconut_case_x_4,]  #231 (line in Coconut source)
        if _coconut.isinstance(x, Just):  #232 (line in Coconut source)
            _coconut_case_x_5 = _coconut.fields_of(Just)(x)[0]  #232 (line in Coconut source)
            return [_coconut_case_x_5,]  #232 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #233 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_1):  #233 (line in Coconut source)
            return []  #233 (line in Coconut source)
        if x is None:  #234 (line in Coconut source)
            return []  #234 (line in Coconut source)
        _coconut_case_x_6 = x  #235 (line in Coconut source)
        if type(_coconut_case_x_6) in (list, tuple):  #235 (line in Coconut source)
            return _coconut_case_x_6  #235 (line in Coconut source)
        _coconut_case_x_7 = _coconut_sentinel  #236 (line in Coconut source)
        return [_coconut_case_x_7,]  #236 (line in Coconut source)


else:  #228 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": '_coconut.typing.Iterable[T.Any]'})  #228 (line in Coconut source)
    def _values(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #228 (line in Coconut source)
        """What a field has to have in a form."""  #228 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #228 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #228 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #228 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #228 (line in Coconut source)
        if not _coconut_match_check_1:  #231 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #231 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #231 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #231 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_5, str):  #231 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_5  #231 (line in Coconut source)
                    if not _coconut_match_kwargs:  #231 (line in Coconut source)
                        _coconut_match_check_1 = True  #231 (line in Coconut source)
            if _coconut_match_check_1:  #231 (line in Coconut source)
                x = _coconut_match_set_name_x  #231 (line in Coconut source)

                return [x,]  #231 (line in Coconut source)

        if not _coconut_match_check_1:  #232 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #232 (line in Coconut source)
            if _coconut_match_args_len == 1:  #232 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #232 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Just):  #232 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Just, 'Just', 1)  # type: _coconut_matched_fields  #232 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #232 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_7[0]  #232 (line in Coconut source)
                        if not _coconut_match_kwargs:  #232 (line in Coconut source)
                            _coconut_match_check_1 = True  #232 (line in Coconut source)
            if _coconut_match_check_1:  #232 (line in Coconut source)
                x = _coconut_match_set_name_x  #232 (line in Coconut source)

                return [x,]  #232 (line in Coconut source)

        if not _coconut_match_check_1:  #233 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #233 (line in Coconut source)
            if _coconut_match_args_len == 1:  #233 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #233 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, Nothing):  #233 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #233 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #233 (line in Coconut source)
                        if not _coconut_match_kwargs:  #233 (line in Coconut source)
                            _coconut_match_check_1 = True  #233 (line in Coconut source)
            if _coconut_match_check_1:  #233 (line in Coconut source)

                return []  #233 (line in Coconut source)

        if not _coconut_match_check_1:  #234 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #234 (line in Coconut source)
            if _coconut_match_args_len == 1:  #234 (line in Coconut source)
                if _coconut_match_args[0] is None:  #234 (line in Coconut source)
                    if not _coconut_match_kwargs:  #234 (line in Coconut source)
                        _coconut_match_check_1 = True  #234 (line in Coconut source)
            if _coconut_match_check_1:  #234 (line in Coconut source)

                return []  #234 (line in Coconut source)

        if not _coconut_match_check_1:  #235 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #235 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #235 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #235 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_10  #235 (line in Coconut source)
                if not _coconut_match_kwargs:  #235 (line in Coconut source)
                    _coconut_match_check_1 = True  #235 (line in Coconut source)
            if _coconut_match_check_1:  #235 (line in Coconut source)
                x = _coconut_match_set_name_x  #235 (line in Coconut source)
                if type(x) in (list, tuple):  #235 (line in Coconut source)

                    return x  #235 (line in Coconut source)
                else:  #235 (line in Coconut source)
                    _coconut_match_check_1 = False  #235 (line in Coconut source)

        if not _coconut_match_check_1:  #236 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #236 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #236 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #236 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_11  #236 (line in Coconut source)
                if not _coconut_match_kwargs:  #236 (line in Coconut source)
                    _coconut_match_check_1 = True  #236 (line in Coconut source)
            if _coconut_match_check_1:  #236 (line in Coconut source)
                x = _coconut_match_set_name_x  #236 (line in Coconut source)

                return [x,]  #236 (line in Coconut source)



        if _coconut_match_check_1 is False:  #228 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _values:', _coconut_match_args, _coconut_match_kwargs)  #228 (line in Coconut source)




_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #239 (line in Coconut source)

@_coconut_tco  #239 (line in Coconut source)
def fromForm(tp: TypeForm[_coconut_typevar_A_4], form: Form) -> Either[str, _coconut_typevar_A_4]:  #239 (line in Coconut source)
    """
    fromForm :: FromForm a => Form -> Either Text a
    -- tp can be a data type, a dict of lists (T.Dict[str, T.List[int]]), or a
    --  list of pairs (T.List[(str; int)])
    """  #244 (line in Coconut source)
    _coconut_where_origin_0, _coconut_where_args_0 = type_parts(tp)  #246 (line in Coconut source)


    return _coconut_tail_call_of(_from_form)(_coconut_where_origin_0, _coconut_where_args_0, form)  #245 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromForm)  #239 (line in Coconut source)


if TYPE_CHECKING:  #249 (line in Coconut source)
    @_coconut_tco  #249 (line in Coconut source)
    def _from_form(origin: T.Any, args: T.Tuple[T.Any, ...], form: Form) -> Either[str, T.Any]:  #249 (line in Coconut source)

        _coconut_case_item_0 = origin  #251 (line in Coconut source)
        if _coconut.bool():  #251 (line in Coconut source)
            return Right(form)  #251 (line in Coconut source)
        _coconut_case_origin_0 = origin  #252 (line in Coconut source)
        if (defines)(_coconut_case_origin_0, "__fromForm__"):  #255 (line in Coconut source)
            return method(_coconut_case_origin_0, "__fromForm__")(form, *args)  #256 (line in Coconut source)
        _coconut_case_origin_1 = _coconut_sentinel  #257 (line in Coconut source)
        if _coconut_case_origin_1 in (dict, _abc.Mapping):  #257 (line in Coconut source)
            return fmap(dict, toEntriesByKey(args[0], type_parts(args[1])[1][0], form))  #258 (line in Coconut source)
        _coconut_case_origin_2 = _coconut_sentinel  #259 (line in Coconut source)
        if _coconut_case_origin_2 in (list, _abc.Sequence, _abc.Iterable):  #259 (line in Coconut source)
            return fmap(lambda entries: [(key, value) for key, values in entries for value in values], toEntriesByKey(*type_parts(args[0])[1], form))  # type: ignore  #260 (line in Coconut source)
        _coconut_case_origin_3 = _coconut_sentinel  #264 (line in Coconut source)
        if (hasattr)(_coconut_case_origin_3, "_fields"):  #264 (line in Coconut source)
            return genericFromForm(defaultFormOptions, _coconut_case_origin_3[args] if args else _coconut_case_origin_3, form)  #265 (line in Coconut source)
        _coconut_case_origin_4 = _coconut_sentinel  #266 (line in Coconut source)
        raise TypeError(  #267 (line in Coconut source)
            f"no FromForm instance for {getattr(_coconut_case_origin_4, '__name__', _coconut_case_origin_4)}")  #268 (line in Coconut source)


else:  #249 (line in Coconut source)
    @_coconut_tco  #249 (line in Coconut source)
    @_coconut_match_params('0 origin, args, form', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "form": 'Form', "return": 'Either[str, T.Any]'})  #250 (line in Coconut source)
    def _from_form(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #249 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #249 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #249 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #249 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #249 (line in Coconut source)
        if not _coconut_match_check_2:  #251 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #251 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("form" in _coconut_match_kwargs)):  #251 (line in Coconut source)
                if _coconut_match_args[0] == Form:  #251 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("form")  #251 (line in Coconut source)
                    _coconut_match_set_name_form = _coconut_match_temp_12  #251 (line in Coconut source)
                    if not _coconut_match_kwargs:  #251 (line in Coconut source)
                        _coconut_match_check_2 = True  #251 (line in Coconut source)
            if _coconut_match_check_2:  #251 (line in Coconut source)
                form = _coconut_match_set_name_form  #251 (line in Coconut source)

                return _coconut_tail_call_of(Right)(form)  #251 (line in Coconut source)

        if not _coconut_match_check_2:  #252 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #252 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("form" in _coconut_match_kwargs)):  #252 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #252 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #252 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("form")  #252 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_13  #252 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_14  #252 (line in Coconut source)
                _coconut_match_set_name_form = _coconut_match_temp_15  #252 (line in Coconut source)
                if not _coconut_match_kwargs:  #252 (line in Coconut source)
                    _coconut_match_check_2 = True  #252 (line in Coconut source)
            if _coconut_match_check_2:  #252 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #252 (line in Coconut source)
                args = _coconut_match_set_name_args  #252 (line in Coconut source)
                form = _coconut_match_set_name_form  #252 (line in Coconut source)
                if (defines)(origin, "__fromForm__"):  #255 (line in Coconut source)

                    return _coconut_tail_call_of(method(origin, "__fromForm__"))(form, *args)  #256 (line in Coconut source)
                else:  #255 (line in Coconut source)
                    _coconut_match_check_2 = False  #252 (line in Coconut source)

        if not _coconut_match_check_2:  #257 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #257 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("form" in _coconut_match_kwargs)):  #257 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #257 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #257 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("form")  #257 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_16  #257 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_17  #257 (line in Coconut source)
                _coconut_match_set_name_form = _coconut_match_temp_18  #257 (line in Coconut source)
                if not _coconut_match_kwargs:  #257 (line in Coconut source)
                    _coconut_match_check_2 = True  #257 (line in Coconut source)
            if _coconut_match_check_2:  #257 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #257 (line in Coconut source)
                args = _coconut_match_set_name_args  #257 (line in Coconut source)
                form = _coconut_match_set_name_form  #257 (line in Coconut source)
                if origin in (dict, _abc.Mapping):  #257 (line in Coconut source)

                    return _coconut_tail_call_of(fmap)(dict, toEntriesByKey(args[0], type_parts(args[1])[1][0], form))  #258 (line in Coconut source)
                else:  #257 (line in Coconut source)
                    _coconut_match_check_2 = False  #257 (line in Coconut source)

        if not _coconut_match_check_2:  #259 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #259 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("form" in _coconut_match_kwargs)):  #259 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #259 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #259 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("form")  #259 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_19  #259 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_20  #259 (line in Coconut source)
                _coconut_match_set_name_form = _coconut_match_temp_21  #259 (line in Coconut source)
                if not _coconut_match_kwargs:  #259 (line in Coconut source)
                    _coconut_match_check_2 = True  #259 (line in Coconut source)
            if _coconut_match_check_2:  #259 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #259 (line in Coconut source)
                args = _coconut_match_set_name_args  #259 (line in Coconut source)
                form = _coconut_match_set_name_form  #259 (line in Coconut source)
                if origin in (list, _abc.Sequence, _abc.Iterable):  #259 (line in Coconut source)

                    return _coconut_tail_call_of(fmap)(lambda entries: [(key, value) for key, values in entries for value in values], toEntriesByKey(*type_parts(args[0])[1], form))  # type: ignore  #260 (line in Coconut source)
                else:  #259 (line in Coconut source)
                    _coconut_match_check_2 = False  #259 (line in Coconut source)

        if not _coconut_match_check_2:  #264 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #264 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("form" in _coconut_match_kwargs)):  #264 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #264 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #264 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("form")  #264 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_22  #264 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_23  #264 (line in Coconut source)
                _coconut_match_set_name_form = _coconut_match_temp_24  #264 (line in Coconut source)
                if not _coconut_match_kwargs:  #264 (line in Coconut source)
                    _coconut_match_check_2 = True  #264 (line in Coconut source)
            if _coconut_match_check_2:  #264 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #264 (line in Coconut source)
                args = _coconut_match_set_name_args  #264 (line in Coconut source)
                form = _coconut_match_set_name_form  #264 (line in Coconut source)
                if (hasattr)(origin, "_fields"):  #264 (line in Coconut source)

                    return _coconut_tail_call_of(genericFromForm)(defaultFormOptions, origin[args] if args else origin, form)  #265 (line in Coconut source)
                else:  #264 (line in Coconut source)
                    _coconut_match_check_2 = False  #264 (line in Coconut source)

        if not _coconut_match_check_2:  #266 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #266 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #266 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #266 (line in Coconut source)
                if not _coconut_match_kwargs:  #266 (line in Coconut source)
                    _coconut_match_check_2 = True  #266 (line in Coconut source)
            if _coconut_match_check_2:  #266 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #266 (line in Coconut source)

                raise TypeError(  #267 (line in Coconut source)
                    f"no FromForm instance for {getattr(origin, '__name__', origin)}")  #268 (line in Coconut source)



        if _coconut_match_check_2 is False:  #249 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _from_form:', _coconut_match_args, _coconut_match_kwargs)  #249 (line in Coconut source)




@_coconut_tco  #272 (line in Coconut source)
def toEntriesByKey(key_type: T.Any, value_type: T.Any, form: Form) -> Either[str, T.List[(_coconut.typing.Tuple[T.Any, _coconut.typing.Sequence[T.Any]])]]:  #272 (line in Coconut source)
    """
    toEntriesByKey :: (FromFormKey k, FromHttpApiData v) => Form -> Either Text [(k, [v])]
    """  #275 (line in Coconut source)
    return _coconut_tail_call_of(_all_right)(  #276 (line in Coconut source)
        [(bind)(parseQueryParam(key_type, key),  #277 (line in Coconut source)
            (lambda k: fmap(lambda vs: (k, vs), parseQueryParams(value_type, values))))  #278 (line in Coconut source)
        for key, values in form.unForm.items()])  #280 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toEntriesByKey)  #272 (line in Coconut source)


@_coconut_tco  #284 (line in Coconut source)
def toEntriesByKeyStable(key_type: T.Any, value_type: T.Any, form: Form) -> Either[str, T.List[(_coconut.typing.Tuple[T.Any, _coconut.typing.Sequence[T.Any]])]]:  #284 (line in Coconut source)
    """
    toEntriesByKeyStable :: (Ord k, FromFormKey k, FromHttpApiData v) => Form -> Either Text [(k, [v])]
    -- in order of the keys
    """  #288 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(  #289 (line in Coconut source)
        lambda entries: sorted(entries, key=_coconut.operator.itemgetter((0))), toEntriesByKey(key_type, value_type, form))  #290 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toEntriesByKeyStable)  #284 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #294 (line in Coconut source)

@_coconut_tco  #294 (line in Coconut source)
def genericFromForm(  #294 (line in Coconut source)
    opts: FormOptions,  #295 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_5],  #296 (line in Coconut source)
    form: Form  #297 (line in Coconut source)
    ) -> Either[str, _coconut_typevar_A_5]:  #298 (line in Coconut source)
    """
    genericFromForm :: (Generic a, GFromForm a (Rep a)) => FormOptions -> Form -> Either Text a
    -- a field that has a default needn't be there, unlike in Haskell
    """  #302 (line in Coconut source)
    _coconut_where_origin_1, _coconut_where_args_1 = type_parts(tp)  #308 (line in Coconut source)


    return _coconut_tail_call_of(fmap)(lambda fields: _coconut_where_origin_1(*fields), _all_right([  #303 (line in Coconut source)
        Right(_coconut_where_origin_1._field_defaults[name]) if name in _coconut_where_origin_1._field_defaults and not lookupAll(opts.fieldLabelModifier(name), form)  #304 (line in Coconut source)
        else _from_values(*type_parts(field_type), field_type, opts.fieldLabelModifier(name), form)  #305 (line in Coconut source)
        for name, field_type in field_types(_coconut_where_origin_1, _coconut_where_args_1).items()]))  #306 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(genericFromForm)  #294 (line in Coconut source)


@_coconut_tco  #311 (line in Coconut source)
def _all_right(results: _coconut.typing.Sequence[Either[str, T.Any]]) -> Either[str, T.Any]:  #311 (line in Coconut source)
    return _coconut_tail_call_of(asTypeOf)(  #311 (line in Coconut source)
        traverse(ident, results), Right([]))  #312 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all_right)  #311 (line in Coconut source)


if TYPE_CHECKING:  #316 (line in Coconut source)
    @_coconut_tco  #316 (line in Coconut source)
    def _from_values(origin: T.Any, args: T.Tuple[T.Any, ...], tp: T.Any, key: str, form: Form) -> Either[str, T.Any]:  #316 (line in Coconut source)

        _coconut_case_origin_5 = origin  #324 (line in Coconut source)
        if _coconut_case_origin_5 is Maybe or _coconut_case_origin_5 is Just:  #329 (line in Coconut source)
            return parseMaybe(args[0], key, form)  #330 (line in Coconut source)
        _coconut_case_item_1 = origin  #331 (line in Coconut source)
        if _coconut.bool():  #331 (line in Coconut source)
            if type(None) in args:  #331 (line in Coconut source)
                return fmap(_coconut_partial(maybe, None, ident), parseMaybe(T.Union[tuple((tp for tp in args if tp is not type(None)))], key, form))  # type: ignore  #332 (line in Coconut source)
        _coconut_case_args_0 = _coconut_sentinel  #333 (line in Coconut source)
        _coconut_case_origin_6 = origin  #333 (line in Coconut source)
        if _coconut_case_origin_6 in (list, _abc.Sequence, _abc.Iterable):  #338 (line in Coconut source)
            return parseAll(_coconut_case_args_0[0], key, form)  #339 (line in Coconut source)
        return parseUnique(tp, key, form)  #340 (line in Coconut source)


else:  #316 (line in Coconut source)
    @_coconut_tco  #316 (line in Coconut source)
    @_coconut_match_params('0 origin, args, tp, key, form', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "tp": 'T.Any', "key": 'str', "form": 'Form', "return": 'Either[str, T.Any]'})  #317 (line in Coconut source)
    def _from_values(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #316 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #316 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #316 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #316 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #316 (line in Coconut source)
        if not _coconut_match_check_3:  #324 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #324 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 5) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("key" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("form" in _coconut_match_kwargs)):  #324 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #324 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #324 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("key")  #324 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("form")  #324 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_25  #324 (line in Coconut source)
                _coconut_match_set_name_form = _coconut_match_temp_26  #324 (line in Coconut source)
                if not _coconut_match_kwargs:  #324 (line in Coconut source)
                    _coconut_match_check_3 = True  #324 (line in Coconut source)
            if _coconut_match_check_3:  #324 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #324 (line in Coconut source)
                args = _coconut_match_set_name_args  #324 (line in Coconut source)
                key = _coconut_match_set_name_key  #324 (line in Coconut source)
                form = _coconut_match_set_name_form  #324 (line in Coconut source)
                if origin is Maybe or origin is Just:  #329 (line in Coconut source)

                    return _coconut_tail_call_of(parseMaybe)(args[0], key, form)  #330 (line in Coconut source)
                else:  #329 (line in Coconut source)
                    _coconut_match_check_3 = False  #324 (line in Coconut source)

        if not _coconut_match_check_3:  #331 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #331 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 5) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("key" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("form" in _coconut_match_kwargs)):  #331 (line in Coconut source)
                if _coconut_match_args[0] == T.Union:  #331 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #331 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("key")  #331 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("form")  #331 (line in Coconut source)
                    _coconut_match_set_name_key = _coconut_match_temp_27  #331 (line in Coconut source)
                    _coconut_match_set_name_form = _coconut_match_temp_28  #331 (line in Coconut source)
                    if not _coconut_match_kwargs:  #331 (line in Coconut source)
                        _coconut_match_check_3 = True  #331 (line in Coconut source)
            if _coconut_match_check_3:  #331 (line in Coconut source)
                args = _coconut_match_set_name_args  #331 (line in Coconut source)
                key = _coconut_match_set_name_key  #331 (line in Coconut source)
                form = _coconut_match_set_name_form  #331 (line in Coconut source)
                if type(None) in args:  #331 (line in Coconut source)

                    return _coconut_tail_call_of(fmap)(_coconut_partial(maybe, None, ident), parseMaybe(T.Union[tuple((tp for tp in args if tp is not type(None)))], key, form))  # type: ignore  #332 (line in Coconut source)
                else:  #331 (line in Coconut source)
                    _coconut_match_check_3 = False  #331 (line in Coconut source)

        if not _coconut_match_check_3:  #333 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #333 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 5) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("key" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("form" in _coconut_match_kwargs)):  #333 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #333 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #333 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("key")  #333 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("form")  #333 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_29  #333 (line in Coconut source)
                _coconut_match_set_name_form = _coconut_match_temp_30  #333 (line in Coconut source)
                if not _coconut_match_kwargs:  #333 (line in Coconut source)
                    _coconut_match_check_3 = True  #333 (line in Coconut source)
            if _coconut_match_check_3:  #333 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #333 (line in Coconut source)
                args = _coconut_match_set_name_args  #333 (line in Coconut source)
                key = _coconut_match_set_name_key  #333 (line in Coconut source)
                form = _coconut_match_set_name_form  #333 (line in Coconut source)
                if origin in (list, _abc.Sequence, _abc.Iterable):  #338 (line in Coconut source)

                    return _coconut_tail_call_of(parseAll)(args[0], key, form)  #339 (line in Coconut source)
                else:  #338 (line in Coconut source)
                    _coconut_match_check_3 = False  #333 (line in Coconut source)

        if not _coconut_match_check_3:  #340 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #340 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 5) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("key" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("form" in _coconut_match_kwargs)):  #340 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #340 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("key")  #340 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("form")  #340 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_31  #340 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_32  #340 (line in Coconut source)
                _coconut_match_set_name_form = _coconut_match_temp_33  #340 (line in Coconut source)
                if not _coconut_match_kwargs:  #340 (line in Coconut source)
                    _coconut_match_check_3 = True  #340 (line in Coconut source)
            if _coconut_match_check_3:  #340 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #340 (line in Coconut source)
                key = _coconut_match_set_name_key  #340 (line in Coconut source)
                form = _coconut_match_set_name_form  #340 (line in Coconut source)

                return _coconut_tail_call_of(parseUnique)(tp, key, form)  #340 (line in Coconut source)



        if _coconut_match_check_3 is False:  #316 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _from_values:', _coconut_match_args, _coconut_match_kwargs)  #316 (line in Coconut source)




__all__ = [  #343 (line in Coconut source)
    "Form",  #344 (line in Coconut source)
    "toListStable",  #345 (line in Coconut source)
    "urlEncodeParams",  #346 (line in Coconut source)
    "urlDecodeParams",  #347 (line in Coconut source)
    "urlEncodeForm",  #348 (line in Coconut source)
    "urlEncodeFormStable",  #349 (line in Coconut source)
    "urlDecodeForm",  #350 (line in Coconut source)
    "urlEncodeAsForm",  #351 (line in Coconut source)
    "urlEncodeAsFormStable",  #352 (line in Coconut source)
    "urlDecodeAsForm",  #353 (line in Coconut source)
    "lookupAll",  #354 (line in Coconut source)
    "lookupMaybe",  #355 (line in Coconut source)
    "lookupUnique",  #356 (line in Coconut source)
    "parseAll",  #357 (line in Coconut source)
    "parseMaybe",  #358 (line in Coconut source)
    "parseUnique",  #359 (line in Coconut source)
    "FormOptions",  #360 (line in Coconut source)
    "defaultFormOptions",  #361 (line in Coconut source)
    "toForm",  #362 (line in Coconut source)
    "fromEntriesByKey",  #363 (line in Coconut source)
    "genericToForm",  #364 (line in Coconut source)
    "fromForm",  #365 (line in Coconut source)
    "toEntriesByKey",  #366 (line in Coconut source)
    "toEntriesByKeyStable",  #367 (line in Coconut source)
    "genericFromForm"]  #368 (line in Coconut source)
