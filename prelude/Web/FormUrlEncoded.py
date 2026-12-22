#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x901435e9

# Compiled with Coconut version 3.4.0-post_dev20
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
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev20', '39', True)
_coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
_coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.abspath(__file__))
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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
from prelude.util import field_types  #25 (line in Coconut source)
from prelude.util import type_parts  #25 (line in Coconut source)
from prelude.Web.HttpApiData import parseQueryParam  #26 (line in Coconut source)
from prelude.Web.HttpApiData import parseQueryParams  #26 (line in Coconut source)
from prelude.Web.HttpApiData import toQueryParam  #26 (line in Coconut source)


class Form(_coconut.typing.NamedTuple("Form", [("unForm", 'T.Mapping[str, _coconut.typing.Sequence[str]]')])):  #29 (line in Coconut source)
    """
    newtype Form = Form {unForm :: HashMap Text [Text]}
    -- the values of each key; Form.fromList makes one from pairs
    """  #33 (line in Coconut source)

    __slots__ = ()  #29 (line in Coconut source)
    _coconut_is_data = True  #29 (line in Coconut source)
    __match_args__ = ('unForm',)  #29 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #29 (line in Coconut source)
    def __eq__(self, other):  #29 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #29 (line in Coconut source)
    def __hash__(self):  #29 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #29 (line in Coconut source)
    if not TYPE_CHECKING:  #29 (line in Coconut source)
        unForm: T.Mapping[str, _coconut.typing.Sequence[str]]  #29 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #29 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #29 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #29 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #29 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #29 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unForm,) = _coconut.data_field_getters(1)  #29 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #29 (line in Coconut source)

    @staticmethod  #35 (line in Coconut source)
    def fromList(pairs: _coconut.typing.Iterable[(_coconut.typing.Tuple[str, str])]) -> Form:  #36 (line in Coconut source)
        return Form(frozendict(collectby(_coconut.operator.itemgetter((0)), pairs, value_func=_coconut.operator.itemgetter((1)))))  #36 (line in Coconut source)


    def __toList__(self) -> T.List[(_coconut.typing.Tuple[str, str])]:  #38 (line in Coconut source)
        return [(key, value) for key, values in self.unForm.items() for value in values]  #38 (line in Coconut source)


    @_coconut_tco  #40 (line in Coconut source)
    def __mappend__(self, other: Form) -> Form:  #40 (line in Coconut source)
        return _coconut_tail_call_of(Form.fromList)(self.__toList__() + other.__toList__())  #40 (line in Coconut source)


    @staticmethod  #42 (line in Coconut source)
    def __mempty__() -> Form:  #43 (line in Coconut source)
        return Form(frozendict())  #43 (line in Coconut source)


    @_coconut_tco  #45 (line in Coconut source)
    def __showsPrec__(self, d: int) -> ShowS:  #45 (line in Coconut source)
        return _coconut_tail_call_of(showParen)(d > 10, _coconut_base_compose(shows(toListStable(self)), (showString("fromList "), 0, False)))  #46 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unForm',))  #46 (line in Coconut source)

def toListStable(form: Form) -> T.List[(_coconut.typing.Tuple[str, str])]:  #49 (line in Coconut source)
    """
    toListStable :: Form -> [(Text, Text)]
    -- in order of their keys
    """  #53 (line in Coconut source)
    return sorted(form.__toList__(), key=_coconut.operator.itemgetter((0)))  #54 (line in Coconut source)


# Forms as text:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toListStable)  #49 (line in Coconut source)


def urlEncodeParams(pairs: _coconut.typing.Iterable[(_coconut.typing.Tuple[str, str])]) -> bytes:  #60 (line in Coconut source)
    """
    urlEncodeParams :: [(Text, Text)] -> ByteString
    """  #63 (line in Coconut source)
    _coconut_where_escape_0 = lambda s: urlEncode(True, s.encode())  #65 (line in Coconut source)


    return b"&".join((_coconut_where_escape_0(key) + b"=" + _coconut_where_escape_0(value) if value else _coconut_where_escape_0(key) for key, value in pairs))  #64 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(urlEncodeParams)  #60 (line in Coconut source)


@_coconut_tco  #68 (line in Coconut source)
def urlDecodeParams(s: bytes) -> Either[str, T.List[(_coconut.typing.Tuple[str, str])]]:  #68 (line in Coconut source)
    """
    urlDecodeParams :: ByteString -> Either Text [(Text, Text)]
    """  #71 (line in Coconut source)
    pairs = [  #72 (line in Coconut source)
        [urlDecode(True, part).decode("utf-8", "replace") for part in piece.split(b"=")] for piece in s.split(b"&")]  #73 (line in Coconut source)
    wrong = ["=".join(pair) for pair in pairs if len(pair) > 2]  #75 (line in Coconut source)
    if wrong:  #76 (line in Coconut source)
        return _coconut_tail_call_of(Left)("not a valid pair: {_coconut_format_0}".format(_coconut_format_0=(wrong[0])))  #76 (line in Coconut source)
    return _coconut_tail_call_of(Right)([(pair[0], "".join(pair[1:])) for pair in pairs])  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(urlDecodeParams)  #68 (line in Coconut source)


@_coconut_tco  #79 (line in Coconut source)
def urlEncodeForm(form: Form) -> bytes:  #79 (line in Coconut source)
    """
    urlEncodeForm :: Form -> ByteString
    """  #82 (line in Coconut source)
    return _coconut_tail_call_of(urlEncodeParams)(form.__toList__())  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(urlEncodeForm)  #79 (line in Coconut source)


@_coconut_tco  #86 (line in Coconut source)
def urlEncodeFormStable(form: Form) -> bytes:  #86 (line in Coconut source)
    """
    urlEncodeFormStable :: Form -> ByteString
    -- in order of the keys
    """  #90 (line in Coconut source)
    return _coconut_tail_call_of(urlEncodeParams)(toListStable(form))  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(urlEncodeFormStable)  #86 (line in Coconut source)


@_coconut_tco  #94 (line in Coconut source)
def urlDecodeForm(s: bytes) -> Either[str, Form]:  #94 (line in Coconut source)
    """
    urlDecodeForm :: ByteString -> Either Text Form
    """  #97 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(Form.fromList, urlDecodeParams(s))  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(urlDecodeForm)  #94 (line in Coconut source)


@_coconut_tco  #101 (line in Coconut source)
def urlEncodeAsForm(x: T.Any) -> bytes:  #101 (line in Coconut source)
    """
    urlEncodeAsForm :: ToForm a => a -> ByteString
    """  #104 (line in Coconut source)
    return _coconut_tail_call_of(urlEncodeForm)(toForm(x))  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(urlEncodeAsForm)  #101 (line in Coconut source)


@_coconut_tco  #108 (line in Coconut source)
def urlEncodeAsFormStable(x: T.Any) -> bytes:  #108 (line in Coconut source)
    """
    urlEncodeAsFormStable :: ToForm a => a -> ByteString
    """  #111 (line in Coconut source)
    return _coconut_tail_call_of(urlEncodeFormStable)(toForm(x))  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(urlEncodeAsFormStable)  #108 (line in Coconut source)


@_coconut_tco  #115 (line in Coconut source)
def urlDecodeAsForm(tp: T.Any, s: bytes) -> Either[str, T.Any]:  #115 (line in Coconut source)
    """
    urlDecodeAsForm :: FromForm a => ByteString -> Either Text a
    """  #118 (line in Coconut source)
    return _coconut_tail_call_of((bind))(urlDecodeForm(s), _coconut_partial(fromForm, tp))  #119 (line in Coconut source)


# What's in a form:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(urlDecodeAsForm)  #115 (line in Coconut source)


@_coconut_tco  #125 (line in Coconut source)
def lookupAll(key: str, form: Form) -> _coconut.typing.Sequence[str]:  #125 (line in Coconut source)
    """
    lookupAll :: Text -> Form -> [Text]
    """  #128 (line in Coconut source)
    return _coconut_tail_call_of(form.unForm.get)(key, [])  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupAll)  #125 (line in Coconut source)


@_coconut_tco  #132 (line in Coconut source)
def lookupMaybe(key: str, form: Form) -> Either[str, Maybe[str]]:  #132 (line in Coconut source)
    """
    lookupMaybe :: Text -> Form -> Either Text (Maybe Text)
    """  #135 (line in Coconut source)
    _coconut_case_match_to_0 = list(lookupAll(key, form))  #136 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #137 (line in Coconut source)
    if TYPE_CHECKING:  #137 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #137 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 0):  #137 (line in Coconut source)
        _coconut_case_match_check_0 = True  #137 (line in Coconut source)
    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #137 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [] = Right(nothing)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #137 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #137 (line in Coconut source)
        return _coconut_tail_call_of(Right)(nothing)  #137 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #138 (line in Coconut source)
        if TYPE_CHECKING:  #138 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #138 (line in Coconut source)
            _coconut_match_set_name_value = _coconut_sentinel  #138 (line in Coconut source)
            value = _coconut_sentinel  #138 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 1):  #138 (line in Coconut source)
            _coconut_match_set_name_value = _coconut_case_match_to_0[0]  #138 (line in Coconut source)
            _coconut_case_match_check_0 = True  #138 (line in Coconut source)
        if _coconut_case_match_check_0:  #138 (line in Coconut source)
            value = _coconut_match_set_name_value  #138 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #138 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [value] = Right(Just(value))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #138 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #138 (line in Coconut source)
            return _coconut_tail_call_of(Right)(Just(value))  #138 (line in Coconut source)
    return _coconut_tail_call_of(Left)("Duplicate key {_coconut_format_0}".format(_coconut_format_0=(show(key))))  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupMaybe)  #132 (line in Coconut source)


@_coconut_tco  #142 (line in Coconut source)
def lookupUnique(key: str, form: Form) -> Either[str, str]:  #142 (line in Coconut source)
    """
    lookupUnique :: Text -> Form -> Either Text Text
    """  #145 (line in Coconut source)
    return _coconut_tail_call_of((bind))(lookupMaybe(key, form), _coconut_partial(maybe, Left("Could not find key {_coconut_format_0}".format(_coconut_format_0=(show(key)))), Right))  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupUnique)  #142 (line in Coconut source)


@_coconut_tco  #149 (line in Coconut source)
def parseAll(tp: T.Any, key: str, form: Form) -> Either[str, _coconut.typing.Sequence[T.Any]]:  #149 (line in Coconut source)
    """
    parseAll :: FromHttpApiData v => Text -> Form -> Either Text [v]
    """  #152 (line in Coconut source)
    return _coconut_tail_call_of(parseQueryParams)(tp, lookupAll(key, form))  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseAll)  #149 (line in Coconut source)


@_coconut_tco  #156 (line in Coconut source)
def parseMaybe(tp: T.Any, key: str, form: Form) -> Either[str, Maybe[T.Any]]:  #156 (line in Coconut source)
    """
    parseMaybe :: FromHttpApiData v => Text -> Form -> Either Text (Maybe v)
    """  #159 (line in Coconut source)
    return _coconut_tail_call_of((bind))(lookupMaybe(key, form), _coconut_partial(parseQueryParams, tp))  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseMaybe)  #156 (line in Coconut source)


@_coconut_tco  #163 (line in Coconut source)
def parseUnique(tp: T.Any, key: str, form: Form) -> Either[str, T.Any]:  #163 (line in Coconut source)
    """
    parseUnique :: FromHttpApiData v => Text -> Form -> Either Text v
    """  #166 (line in Coconut source)
    return _coconut_tail_call_of((bind))(lookupUnique(key, form), _coconut_partial(parseQueryParam, tp))  #167 (line in Coconut source)


# class ToForm and FromForm:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseUnique)  #163 (line in Coconut source)


class FormOptions(_coconut.typing.NamedTuple("FormOptions", [("fieldLabelModifier", '_coconut.typing.Callable[[str], str]')])):  #173 (line in Coconut source)
    """
    data FormOptions = FormOptions {fieldLabelModifier :: String -> String}
    """  #176 (line in Coconut source)


#: defaultFormOptions :: FormOptions
    __slots__ = ()  #173 (line in Coconut source)
    _coconut_is_data = True  #173 (line in Coconut source)
    __match_args__ = ('fieldLabelModifier',)  #173 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #173 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #173 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #173 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #173 (line in Coconut source)
    def __eq__(self, other):  #173 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #173 (line in Coconut source)
    def __hash__(self):  #173 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #173 (line in Coconut source)
    if not TYPE_CHECKING:  #173 (line in Coconut source)
        fieldLabelModifier: _coconut.typing.Callable[[str], str]  #173 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #173 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #173 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #173 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #173 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #173 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fieldLabelModifier,) = _coconut.data_field_getters(1)  #173 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #173 (line in Coconut source)
    def __new__(cls, fieldLabelModifier: _coconut.typing.Callable[[str], str]=ident):  #173 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (fieldLabelModifier,))  #173 (line in Coconut source)
    if not TYPE_CHECKING:  #173 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0]}  #173 (line in Coconut source)
        _field_defaults = {"fieldLabelModifier": __new__.__defaults__[0]}  #173 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fieldLabelModifier',))  #173 (line in Coconut source)

defaultFormOptions: FormOptions = FormOptions()  #180 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #180 (line in Coconut source)


if TYPE_CHECKING:  #183 (line in Coconut source)
    @_coconut_tco  #183 (line in Coconut source)
    def toForm(x: T.Any) -> Form:  #183 (line in Coconut source)
        """
    toForm :: ToForm a => a -> Form
    -- of a data type's fields, of a dict of lists, or of a list of pairs
    """  #183 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #183 (line in Coconut source)
else:  #183 (line in Coconut source)
    @_coconut_tco  #183 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'Form'})  #187 (line in Coconut source)
    def toForm(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #183 (line in Coconut source)
        """
    toForm :: ToForm a => a -> Form
    -- of a data type's fields, of a dict of lists, or of a list of pairs
    """  #183 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #183 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #183 (line in Coconut source)

        if TYPE_CHECKING:  #183 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #183 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #183 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #183 (line in Coconut source)
        if not _coconut_match_check_0:  #189 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #189 (line in Coconut source)
            if TYPE_CHECKING:  #189 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #189 (line in Coconut source)
                x = _coconut_sentinel  #189 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #189 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #189 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_0, Form):  #189 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_0  #189 (line in Coconut source)
                    if not _coconut_match_kwargs:  #189 (line in Coconut source)
                        _coconut_match_check_0 = True  #189 (line in Coconut source)
            if _coconut_match_check_0:  #189 (line in Coconut source)
                x = _coconut_match_set_name_x  #189 (line in Coconut source)

                return x  #189 (line in Coconut source)

        if not _coconut_match_check_0:  #190 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #190 (line in Coconut source)
            if TYPE_CHECKING:  #190 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #190 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #190 (line in Coconut source)
                x = _coconut_sentinel  #190 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #190 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #190 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_1  #190 (line in Coconut source)
                if not _coconut_match_kwargs:  #190 (line in Coconut source)
                    _coconut_match_check_0 = True  #190 (line in Coconut source)
            if _coconut_match_check_0:  #190 (line in Coconut source)
                x = _coconut_match_set_name_x  #190 (line in Coconut source)
                if (defines)(x, "__toForm__"):  #190 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__toForm__"))()  #190 (line in Coconut source)
                else:  #190 (line in Coconut source)
                    _coconut_match_check_0 = False  #190 (line in Coconut source)

        if not _coconut_match_check_0:  #191 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #191 (line in Coconut source)
            if TYPE_CHECKING:  #191 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #191 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #191 (line in Coconut source)
                x = _coconut_sentinel  #191 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #191 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #191 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_2, _abc.Mapping):  #191 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_2  #191 (line in Coconut source)
                    if not _coconut_match_kwargs:  #191 (line in Coconut source)
                        _coconut_match_check_0 = True  #191 (line in Coconut source)
            if _coconut_match_check_0:  #191 (line in Coconut source)
                x = _coconut_match_set_name_x  #191 (line in Coconut source)

                return _coconut_tail_call_of(fromEntriesByKey)(x.items())  #191 (line in Coconut source)

        if not _coconut_match_check_0:  #192 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #192 (line in Coconut source)
            if TYPE_CHECKING:  #192 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #192 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #192 (line in Coconut source)
                x = _coconut_sentinel  #192 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #192 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #192 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_3  #192 (line in Coconut source)
                if not _coconut_match_kwargs:  #192 (line in Coconut source)
                    _coconut_match_check_0 = True  #192 (line in Coconut source)
            if _coconut_match_check_0:  #192 (line in Coconut source)
                x = _coconut_match_set_name_x  #192 (line in Coconut source)
                if (hasattr)(x, "_fields"):  #192 (line in Coconut source)

                    return _coconut_tail_call_of(genericToForm)(defaultFormOptions, x)  #192 (line in Coconut source)
                else:  #192 (line in Coconut source)
                    _coconut_match_check_0 = False  #192 (line in Coconut source)

        if not _coconut_match_check_0:  #193 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #193 (line in Coconut source)
            if TYPE_CHECKING:  #193 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #193 (line in Coconut source)
                _coconut_match_set_name_pairs = _coconut_sentinel  #193 (line in Coconut source)
                pairs = _coconut_sentinel  #193 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("pairs" in _coconut_match_kwargs)):  #193 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("pairs")  #193 (line in Coconut source)
                _coconut_match_set_name_pairs = _coconut_match_temp_4  #193 (line in Coconut source)
                if not _coconut_match_kwargs:  #193 (line in Coconut source)
                    _coconut_match_check_0 = True  #193 (line in Coconut source)
            if _coconut_match_check_0:  #193 (line in Coconut source)
                pairs = _coconut_match_set_name_pairs  #193 (line in Coconut source)

                return _coconut_tail_call_of(Form.fromList)(((toQueryParam(key), toQueryParam(value)) for key, value in pairs))  #193 (line in Coconut source)



        if _coconut_match_check_0 is False:  #183 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def toForm:', _coconut_match_args)  #183 (line in Coconut source)




@_coconut_tco  #196 (line in Coconut source)
def fromEntriesByKey(entries: _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, _coconut.typing.Iterable[T.Any]])]) -> Form:  #196 (line in Coconut source)
    """
    fromEntriesByKey :: (ToFormKey k, ToHttpApiData v) => [(k, [v])] -> Form
    """  #199 (line in Coconut source)
    return _coconut_tail_call_of(Form.fromList)(((toQueryParam(key), toQueryParam(value)) for key, values in entries for value in values))  #200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromEntriesByKey)  #196 (line in Coconut source)


@_coconut_tco  #203 (line in Coconut source)
def genericToForm(opts: FormOptions, x: T.Any) -> Form:  #203 (line in Coconut source)
    """
    genericToForm :: (Generic a, GToForm a (Rep a)) => FormOptions -> a -> Form
    -- fields that are Nothing (or None) aren't there, and those that are lists
    --  are there several times
    """  #208 (line in Coconut source)
    return _coconut_tail_call_of(fromEntriesByKey)(((opts.fieldLabelModifier(name), _values(getattr(x, name))) for name in x._fields))  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(genericToForm)  #203 (line in Coconut source)


if TYPE_CHECKING:  #212 (line in Coconut source)
    def _values(x: T.Any) -> _coconut.typing.Iterable[T.Any]:  #212 (line in Coconut source)
        """What a field has to have in a form."""  #212 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #212 (line in Coconut source)
else:  #212 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": '_coconut.typing.Iterable[T.Any]'})  #212 (line in Coconut source)
    def _values(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #212 (line in Coconut source)
        """What a field has to have in a form."""  #212 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #212 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #212 (line in Coconut source)

        if TYPE_CHECKING:  #212 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #212 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #212 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #212 (line in Coconut source)
        if not _coconut_match_check_1:  #215 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #215 (line in Coconut source)
            if TYPE_CHECKING:  #215 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #215 (line in Coconut source)
                x = _coconut_sentinel  #215 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #215 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #215 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_5, str):  #215 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_5  #215 (line in Coconut source)
                    if not _coconut_match_kwargs:  #215 (line in Coconut source)
                        _coconut_match_check_1 = True  #215 (line in Coconut source)
            if _coconut_match_check_1:  #215 (line in Coconut source)
                x = _coconut_match_set_name_x  #215 (line in Coconut source)

                return [x,]  #215 (line in Coconut source)

        if not _coconut_match_check_1:  #216 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #216 (line in Coconut source)
            if TYPE_CHECKING:  #216 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #216 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #216 (line in Coconut source)
                x = _coconut_sentinel  #216 (line in Coconut source)
            if _coconut_match_args_len == 1:  #216 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #216 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Just):  #216 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Just, 'Just', 1)  #216 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #216 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_7[0]  #216 (line in Coconut source)
                        if not _coconut_match_kwargs:  #216 (line in Coconut source)
                            _coconut_match_check_1 = True  #216 (line in Coconut source)
            if _coconut_match_check_1:  #216 (line in Coconut source)
                x = _coconut_match_set_name_x  #216 (line in Coconut source)

                return [x,]  #216 (line in Coconut source)

        if not _coconut_match_check_1:  #217 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #217 (line in Coconut source)
            if TYPE_CHECKING:  #217 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #217 (line in Coconut source)
            if _coconut_match_args_len == 1:  #217 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #217 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, Nothing):  #217 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, Nothing, 'Nothing', 0)  #217 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #217 (line in Coconut source)
                        if not _coconut_match_kwargs:  #217 (line in Coconut source)
                            _coconut_match_check_1 = True  #217 (line in Coconut source)
            if _coconut_match_check_1:  #217 (line in Coconut source)

                return []  #217 (line in Coconut source)

        if not _coconut_match_check_1:  #218 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #218 (line in Coconut source)
            if TYPE_CHECKING:  #218 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #218 (line in Coconut source)
            if _coconut_match_args_len == 1:  #218 (line in Coconut source)
                if _coconut_match_args[0] is None:  #218 (line in Coconut source)
                    if not _coconut_match_kwargs:  #218 (line in Coconut source)
                        _coconut_match_check_1 = True  #218 (line in Coconut source)
            if _coconut_match_check_1:  #218 (line in Coconut source)

                return []  #218 (line in Coconut source)

        if not _coconut_match_check_1:  #219 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #219 (line in Coconut source)
            if TYPE_CHECKING:  #219 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #219 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #219 (line in Coconut source)
                x = _coconut_sentinel  #219 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #219 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #219 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_10  #219 (line in Coconut source)
                if not _coconut_match_kwargs:  #219 (line in Coconut source)
                    _coconut_match_check_1 = True  #219 (line in Coconut source)
            if _coconut_match_check_1:  #219 (line in Coconut source)
                x = _coconut_match_set_name_x  #219 (line in Coconut source)
                if type(x) in (list, tuple):  #219 (line in Coconut source)

                    return x  #219 (line in Coconut source)
                else:  #219 (line in Coconut source)
                    _coconut_match_check_1 = False  #219 (line in Coconut source)

        if not _coconut_match_check_1:  #220 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #220 (line in Coconut source)
            if TYPE_CHECKING:  #220 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #220 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #220 (line in Coconut source)
                x = _coconut_sentinel  #220 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #220 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #220 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_11  #220 (line in Coconut source)
                if not _coconut_match_kwargs:  #220 (line in Coconut source)
                    _coconut_match_check_1 = True  #220 (line in Coconut source)
            if _coconut_match_check_1:  #220 (line in Coconut source)
                x = _coconut_match_set_name_x  #220 (line in Coconut source)

                return [x,]  #220 (line in Coconut source)



        if _coconut_match_check_1 is False:  #212 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _values:', _coconut_match_args)  #212 (line in Coconut source)




@_coconut_tco  #223 (line in Coconut source)
def fromForm(tp: T.Any, form: Form) -> Either[str, T.Any]:  #223 (line in Coconut source)
    """
    fromForm :: FromForm a => Form -> Either Text a
    -- tp can be a data type, a dict of lists (T.Dict[str, T.List[int]]), or a
    --  list of pairs (T.List[(str; int)])
    """  #228 (line in Coconut source)
    _coconut_where_origin_0, _coconut_where_args_0 = type_parts(tp)  #230 (line in Coconut source)


    return _coconut_tail_call_of(_from_form)(_coconut_where_origin_0, _coconut_where_args_0, form)  #229 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromForm)  #223 (line in Coconut source)


if TYPE_CHECKING:  #233 (line in Coconut source)
    @_coconut_tco  #233 (line in Coconut source)
    def _from_form(origin: T.Any, args: T.Tuple[T.Any, ...], form: Form) -> Either[str, T.Any]:  #233 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #233 (line in Coconut source)
else:  #233 (line in Coconut source)
    @_coconut_tco  #233 (line in Coconut source)
    @_coconut_match_params('0 origin, args, form', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "form": 'Form', "return": 'Either[str, T.Any]'})  #234 (line in Coconut source)
    def _from_form(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #233 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #233 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #233 (line in Coconut source)

        if TYPE_CHECKING:  #233 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #233 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #233 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #233 (line in Coconut source)
        if not _coconut_match_check_2:  #235 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #235 (line in Coconut source)
            if TYPE_CHECKING:  #235 (line in Coconut source)
                _coconut_match_set_name_form = _coconut_sentinel  #235 (line in Coconut source)
                form = _coconut_sentinel  #235 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("form" in _coconut_match_kwargs)):  #235 (line in Coconut source)
                if _coconut_match_args[0] == Form:  #235 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("form")  #235 (line in Coconut source)
                    _coconut_match_set_name_form = _coconut_match_temp_12  #235 (line in Coconut source)
                    if not _coconut_match_kwargs:  #235 (line in Coconut source)
                        _coconut_match_check_2 = True  #235 (line in Coconut source)
            if _coconut_match_check_2:  #235 (line in Coconut source)
                form = _coconut_match_set_name_form  #235 (line in Coconut source)

                return _coconut_tail_call_of(Right)(form)  #235 (line in Coconut source)

        if not _coconut_match_check_2:  #236 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #236 (line in Coconut source)
            if TYPE_CHECKING:  #236 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #236 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #236 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #236 (line in Coconut source)
                _coconut_match_set_name_form = _coconut_sentinel  #236 (line in Coconut source)
                origin = _coconut_sentinel  #236 (line in Coconut source)
                args = _coconut_sentinel  #236 (line in Coconut source)
                form = _coconut_sentinel  #236 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("form" in _coconut_match_kwargs)):  #236 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #236 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #236 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("form")  #236 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_13  #236 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_14  #236 (line in Coconut source)
                _coconut_match_set_name_form = _coconut_match_temp_15  #236 (line in Coconut source)
                if not _coconut_match_kwargs:  #236 (line in Coconut source)
                    _coconut_match_check_2 = True  #236 (line in Coconut source)
            if _coconut_match_check_2:  #236 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #236 (line in Coconut source)
                args = _coconut_match_set_name_args  #236 (line in Coconut source)
                form = _coconut_match_set_name_form  #236 (line in Coconut source)
                if (defines)(origin, "__fromForm__"):  #236 (line in Coconut source)

                    return _coconut_tail_call_of(method(origin, "__fromForm__"))(form, *args)  #236 (line in Coconut source)
                else:  #236 (line in Coconut source)
                    _coconut_match_check_2 = False  #236 (line in Coconut source)

        if not _coconut_match_check_2:  #237 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #237 (line in Coconut source)
            if TYPE_CHECKING:  #237 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #237 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #237 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #237 (line in Coconut source)
                _coconut_match_set_name_form = _coconut_sentinel  #237 (line in Coconut source)
                origin = _coconut_sentinel  #237 (line in Coconut source)
                args = _coconut_sentinel  #237 (line in Coconut source)
                form = _coconut_sentinel  #237 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("form" in _coconut_match_kwargs)):  #237 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #237 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #237 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("form")  #237 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_16  #237 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_17  #237 (line in Coconut source)
                _coconut_match_set_name_form = _coconut_match_temp_18  #237 (line in Coconut source)
                if not _coconut_match_kwargs:  #237 (line in Coconut source)
                    _coconut_match_check_2 = True  #237 (line in Coconut source)
            if _coconut_match_check_2:  #237 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #237 (line in Coconut source)
                args = _coconut_match_set_name_args  #237 (line in Coconut source)
                form = _coconut_match_set_name_form  #237 (line in Coconut source)
                if origin in (dict, _abc.Mapping):  #237 (line in Coconut source)

                    return _coconut_tail_call_of(fmap)(dict, toEntriesByKey(args[0], type_parts(args[1])[1][0], form))  #238 (line in Coconut source)
                else:  #237 (line in Coconut source)
                    _coconut_match_check_2 = False  #237 (line in Coconut source)

        if not _coconut_match_check_2:  #239 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #239 (line in Coconut source)
            if TYPE_CHECKING:  #239 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #239 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #239 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #239 (line in Coconut source)
                _coconut_match_set_name_form = _coconut_sentinel  #239 (line in Coconut source)
                origin = _coconut_sentinel  #239 (line in Coconut source)
                args = _coconut_sentinel  #239 (line in Coconut source)
                form = _coconut_sentinel  #239 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("form" in _coconut_match_kwargs)):  #239 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #239 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #239 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("form")  #239 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_19  #239 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_20  #239 (line in Coconut source)
                _coconut_match_set_name_form = _coconut_match_temp_21  #239 (line in Coconut source)
                if not _coconut_match_kwargs:  #239 (line in Coconut source)
                    _coconut_match_check_2 = True  #239 (line in Coconut source)
            if _coconut_match_check_2:  #239 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #239 (line in Coconut source)
                args = _coconut_match_set_name_args  #239 (line in Coconut source)
                form = _coconut_match_set_name_form  #239 (line in Coconut source)
                if origin in (list, _abc.Sequence, _abc.Iterable):  #239 (line in Coconut source)

                    return _coconut_tail_call_of(fmap)(  #240 (line in Coconut source)
                        lambda entries: [(key, value) for key, values in entries for value in values],  #241 (line in Coconut source)
                        toEntriesByKey(*type_parts(args[0])[1], form))  #242 (line in Coconut source)
                else:  #239 (line in Coconut source)
                    _coconut_match_check_2 = False  #239 (line in Coconut source)

        if not _coconut_match_check_2:  #244 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #244 (line in Coconut source)
            if TYPE_CHECKING:  #244 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #244 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #244 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #244 (line in Coconut source)
                _coconut_match_set_name_form = _coconut_sentinel  #244 (line in Coconut source)
                origin = _coconut_sentinel  #244 (line in Coconut source)
                args = _coconut_sentinel  #244 (line in Coconut source)
                form = _coconut_sentinel  #244 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("form" in _coconut_match_kwargs)):  #244 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #244 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #244 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("form")  #244 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_22  #244 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_23  #244 (line in Coconut source)
                _coconut_match_set_name_form = _coconut_match_temp_24  #244 (line in Coconut source)
                if not _coconut_match_kwargs:  #244 (line in Coconut source)
                    _coconut_match_check_2 = True  #244 (line in Coconut source)
            if _coconut_match_check_2:  #244 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #244 (line in Coconut source)
                args = _coconut_match_set_name_args  #244 (line in Coconut source)
                form = _coconut_match_set_name_form  #244 (line in Coconut source)
                if (hasattr)(origin, "_fields"):  #244 (line in Coconut source)

                    return _coconut_tail_call_of(genericFromForm)(defaultFormOptions, origin[args] if args else origin, form)  #245 (line in Coconut source)
                else:  #244 (line in Coconut source)
                    _coconut_match_check_2 = False  #244 (line in Coconut source)

        if not _coconut_match_check_2:  #246 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #246 (line in Coconut source)
            if TYPE_CHECKING:  #246 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #246 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #246 (line in Coconut source)
                origin = _coconut_sentinel  #246 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #246 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #246 (line in Coconut source)
                if not _coconut_match_kwargs:  #246 (line in Coconut source)
                    _coconut_match_check_2 = True  #246 (line in Coconut source)
            if _coconut_match_check_2:  #246 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #246 (line in Coconut source)

                raise TypeError("no FromForm instance for {_coconut_format_0}".format(_coconut_format_0=(getattr(origin, '__name__', origin))))  #247 (line in Coconut source)



        if _coconut_match_check_2 is False:  #233 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _from_form:', _coconut_match_args)  #233 (line in Coconut source)




@_coconut_tco  #250 (line in Coconut source)
def toEntriesByKey(key_type: T.Any, value_type: T.Any, form: Form) -> Either[str, T.List[(_coconut.typing.Tuple[T.Any, _coconut.typing.Sequence[T.Any]])]]:  #250 (line in Coconut source)
    """
    toEntriesByKey :: (FromFormKey k, FromHttpApiData v) => Form -> Either Text [(k, [v])]
    """  #253 (line in Coconut source)
    return _coconut_tail_call_of(_all_right)(  #254 (line in Coconut source)
        [(bind)(parseQueryParam(key_type, key), (lambda k: fmap(lambda vs: (k, vs), parseQueryParams(value_type, values))))  #255 (line in Coconut source)
        for key, values in form.unForm.items()])  #256 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toEntriesByKey)  #250 (line in Coconut source)


@_coconut_tco  #260 (line in Coconut source)
def toEntriesByKeyStable(key_type: T.Any, value_type: T.Any, form: Form) -> Either[str, T.List[(_coconut.typing.Tuple[T.Any, _coconut.typing.Sequence[T.Any]])]]:  #260 (line in Coconut source)
    """
    toEntriesByKeyStable :: (Ord k, FromFormKey k, FromHttpApiData v) => Form -> Either Text [(k, [v])]
    -- in order of the keys
    """  #264 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(lambda entries: sorted(entries, key=_coconut.operator.itemgetter((0))), toEntriesByKey(key_type, value_type, form))  #265 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toEntriesByKeyStable)  #260 (line in Coconut source)


@_coconut_tco  #268 (line in Coconut source)
def genericFromForm(opts: FormOptions, tp: T.Any, form: Form) -> Either[str, T.Any]:  #268 (line in Coconut source)
    """
    genericFromForm :: (Generic a, GFromForm a (Rep a)) => FormOptions -> Form -> Either Text a
    -- a field that has a default needn't be there, unlike in Haskell
    """  #272 (line in Coconut source)
    _coconut_where_origin_1, _coconut_where_args_1 = type_parts(tp)  #278 (line in Coconut source)


    return _coconut_tail_call_of(fmap)(lambda fields: _coconut_where_origin_1(*fields), _all_right([  #273 (line in Coconut source)
        Right(_coconut_where_origin_1._field_defaults[name]) if name in _coconut_where_origin_1._field_defaults and not lookupAll(opts.fieldLabelModifier(name), form)  #274 (line in Coconut source)
        else _from_values(*type_parts(field_type), field_type, opts.fieldLabelModifier(name), form)  #275 (line in Coconut source)
        for name, field_type in field_types(_coconut_where_origin_1, _coconut_where_args_1).items()]))  #276 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(genericFromForm)  #268 (line in Coconut source)


@_coconut_tco  #281 (line in Coconut source)
def _all_right(results: _coconut.typing.Sequence[Either[str, T.Any]]) -> Either[str, T.Any]:  #281 (line in Coconut source)
    return _coconut_tail_call_of(asTypeOf)(traverse(ident, results), Right([]))  #281 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all_right)  #281 (line in Coconut source)


if TYPE_CHECKING:  #284 (line in Coconut source)
    @_coconut_tco  #284 (line in Coconut source)
    def _from_values(origin: T.Any, args: T.Tuple[T.Any, ...], tp: T.Any, key: str, form: Form) -> Either[str, T.Any]:  #284 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #284 (line in Coconut source)
else:  #284 (line in Coconut source)
    @_coconut_tco  #284 (line in Coconut source)
    @_coconut_match_params('0 origin, args, tp, key, form', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "tp": 'T.Any', "key": 'str', "form": 'Form', "return": 'Either[str, T.Any]'})  #285 (line in Coconut source)
    def _from_values(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #284 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #284 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #284 (line in Coconut source)

        if TYPE_CHECKING:  #284 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #284 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #284 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #284 (line in Coconut source)
        if not _coconut_match_check_3:  #286 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #286 (line in Coconut source)
            if TYPE_CHECKING:  #286 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #286 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #286 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_sentinel  #286 (line in Coconut source)
                _coconut_match_set_name_form = _coconut_sentinel  #286 (line in Coconut source)
                origin = _coconut_sentinel  #286 (line in Coconut source)
                args = _coconut_sentinel  #286 (line in Coconut source)
                key = _coconut_sentinel  #286 (line in Coconut source)
                form = _coconut_sentinel  #286 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 5) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("key" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("form" in _coconut_match_kwargs)):  #286 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #286 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #286 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("key")  #286 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("form")  #286 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_25  #286 (line in Coconut source)
                _coconut_match_set_name_form = _coconut_match_temp_26  #286 (line in Coconut source)
                if not _coconut_match_kwargs:  #286 (line in Coconut source)
                    _coconut_match_check_3 = True  #286 (line in Coconut source)
            if _coconut_match_check_3:  #286 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #286 (line in Coconut source)
                args = _coconut_match_set_name_args  #286 (line in Coconut source)
                key = _coconut_match_set_name_key  #286 (line in Coconut source)
                form = _coconut_match_set_name_form  #286 (line in Coconut source)
                if origin is Maybe or origin is Just:  #286 (line in Coconut source)

                    return _coconut_tail_call_of(parseMaybe)(args[0], key, form)  #286 (line in Coconut source)
                else:  #286 (line in Coconut source)
                    _coconut_match_check_3 = False  #286 (line in Coconut source)

        if not _coconut_match_check_3:  #287 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #287 (line in Coconut source)
            if TYPE_CHECKING:  #287 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #287 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #287 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_sentinel  #287 (line in Coconut source)
                _coconut_match_set_name_form = _coconut_sentinel  #287 (line in Coconut source)
                args = _coconut_sentinel  #287 (line in Coconut source)
                key = _coconut_sentinel  #287 (line in Coconut source)
                form = _coconut_sentinel  #287 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 5) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("key" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("form" in _coconut_match_kwargs)):  #287 (line in Coconut source)
                if _coconut_match_args[0] == T.Union:  #287 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #287 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("key")  #287 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("form")  #287 (line in Coconut source)
                    _coconut_match_set_name_key = _coconut_match_temp_27  #287 (line in Coconut source)
                    _coconut_match_set_name_form = _coconut_match_temp_28  #287 (line in Coconut source)
                    if not _coconut_match_kwargs:  #287 (line in Coconut source)
                        _coconut_match_check_3 = True  #287 (line in Coconut source)
            if _coconut_match_check_3:  #287 (line in Coconut source)
                args = _coconut_match_set_name_args  #287 (line in Coconut source)
                key = _coconut_match_set_name_key  #287 (line in Coconut source)
                form = _coconut_match_set_name_form  #287 (line in Coconut source)
                if type(None) in args:  #287 (line in Coconut source)

                    return _coconut_tail_call_of(fmap)(_coconut_partial(maybe, None, ident), parseMaybe(T.Union[tuple((tp for tp in args if tp is not type(None)))], key, form))  #288 (line in Coconut source)
                else:  #287 (line in Coconut source)
                    _coconut_match_check_3 = False  #287 (line in Coconut source)

        if not _coconut_match_check_3:  #289 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #289 (line in Coconut source)
            if TYPE_CHECKING:  #289 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #289 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #289 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #289 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_sentinel  #289 (line in Coconut source)
                _coconut_match_set_name_form = _coconut_sentinel  #289 (line in Coconut source)
                origin = _coconut_sentinel  #289 (line in Coconut source)
                args = _coconut_sentinel  #289 (line in Coconut source)
                key = _coconut_sentinel  #289 (line in Coconut source)
                form = _coconut_sentinel  #289 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 5) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("key" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("form" in _coconut_match_kwargs)):  #289 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #289 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #289 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("key")  #289 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("form")  #289 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_29  #289 (line in Coconut source)
                _coconut_match_set_name_form = _coconut_match_temp_30  #289 (line in Coconut source)
                if not _coconut_match_kwargs:  #289 (line in Coconut source)
                    _coconut_match_check_3 = True  #289 (line in Coconut source)
            if _coconut_match_check_3:  #289 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #289 (line in Coconut source)
                args = _coconut_match_set_name_args  #289 (line in Coconut source)
                key = _coconut_match_set_name_key  #289 (line in Coconut source)
                form = _coconut_match_set_name_form  #289 (line in Coconut source)
                if origin in (list, _abc.Sequence, _abc.Iterable):  #289 (line in Coconut source)

                    return _coconut_tail_call_of(parseAll)(args[0], key, form)  #289 (line in Coconut source)
                else:  #289 (line in Coconut source)
                    _coconut_match_check_3 = False  #289 (line in Coconut source)

        if not _coconut_match_check_3:  #290 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #290 (line in Coconut source)
            if TYPE_CHECKING:  #290 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #290 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #290 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_sentinel  #290 (line in Coconut source)
                _coconut_match_set_name_form = _coconut_sentinel  #290 (line in Coconut source)
                tp = _coconut_sentinel  #290 (line in Coconut source)
                key = _coconut_sentinel  #290 (line in Coconut source)
                form = _coconut_sentinel  #290 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 5) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("key" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("form" in _coconut_match_kwargs)):  #290 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #290 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("key")  #290 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("form")  #290 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_31  #290 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_32  #290 (line in Coconut source)
                _coconut_match_set_name_form = _coconut_match_temp_33  #290 (line in Coconut source)
                if not _coconut_match_kwargs:  #290 (line in Coconut source)
                    _coconut_match_check_3 = True  #290 (line in Coconut source)
            if _coconut_match_check_3:  #290 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #290 (line in Coconut source)
                key = _coconut_match_set_name_key  #290 (line in Coconut source)
                form = _coconut_match_set_name_form  #290 (line in Coconut source)

                return _coconut_tail_call_of(parseUnique)(tp, key, form)  #290 (line in Coconut source)



        if _coconut_match_check_3 is False:  #284 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _from_values:', _coconut_match_args)  #284 (line in Coconut source)




__all__ = [  #293 (line in Coconut source)
    "Form",  #294 (line in Coconut source)
    "toListStable",  #295 (line in Coconut source)
    "urlEncodeParams",  #296 (line in Coconut source)
    "urlDecodeParams",  #297 (line in Coconut source)
    "urlEncodeForm",  #298 (line in Coconut source)
    "urlEncodeFormStable",  #299 (line in Coconut source)
    "urlDecodeForm",  #300 (line in Coconut source)
    "urlEncodeAsForm",  #301 (line in Coconut source)
    "urlEncodeAsFormStable",  #302 (line in Coconut source)
    "urlDecodeAsForm",  #303 (line in Coconut source)
    "lookupAll",  #304 (line in Coconut source)
    "lookupMaybe",  #305 (line in Coconut source)
    "lookupUnique",  #306 (line in Coconut source)
    "parseAll",  #307 (line in Coconut source)
    "parseMaybe",  #308 (line in Coconut source)
    "parseUnique",  #309 (line in Coconut source)
    "FormOptions",  #310 (line in Coconut source)
    "defaultFormOptions",  #311 (line in Coconut source)
    "toForm",  #312 (line in Coconut source)
    "fromEntriesByKey",  #313 (line in Coconut source)
    "genericToForm",  #314 (line in Coconut source)
    "fromForm",  #315 (line in Coconut source)
    "toEntriesByKey",  #316 (line in Coconut source)
    "toEntriesByKeyStable",  #317 (line in Coconut source)
    "genericFromForm"]  #318 (line in Coconut source)
