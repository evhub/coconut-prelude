#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf1f867c6

# Compiled with Coconut version 3.4.0-post_dev141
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



if TYPE_CHECKING:  #16 (line in Coconut source)
    import typing as T  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    try:  #16 (line in Coconut source)
        T = _coconut.typing  #16 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #16 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #16 (line in Coconut source)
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
from prelude.util import field_defaults  #26 (line in Coconut source)
from prelude.util import field_types  #26 (line in Coconut source)
from prelude.util import type_parts  #26 (line in Coconut source)
from prelude.Web.HttpApiData import parseQueryParam  #27 (line in Coconut source)
from prelude.Web.HttpApiData import parseQueryParams  #27 (line in Coconut source)
from prelude.Web.HttpApiData import toQueryParam  #27 (line in Coconut source)


class Form(_coconut.NamedTuple("Form", [("unForm", 'T.Mapping[str, _coconut.typing.Sequence[str]]')])):  #30 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #30 (line in Coconut source)
    def __hash__(self):  #30 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #30 (line in Coconut source)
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
        return Form(  #37 (line in Coconut source)
            frozendict(collectby(_coconut.operator.itemgetter((0)), pairs, value_func=_coconut.operator.itemgetter((1)))))  #38 (line in Coconut source)


    def __toList__(self) -> T.List[(_coconut.typing.Tuple[str, str])]:  #41 (line in Coconut source)
        return [(key, value) for key, values in self.unForm.items() for value in values]  #42 (line in Coconut source)


    @_coconut_tco  #45 (line in Coconut source)
    def __mappend__(self, other: Form) -> Form:  #45 (line in Coconut source)
        return _coconut_tail_call_of(Form.fromList)(  #45 (line in Coconut source)
            self.__toList__() + other.__toList__())  #46 (line in Coconut source)


    @staticmethod  #49 (line in Coconut source)
    def __mempty__() -> Form:  #50 (line in Coconut source)
        return Form(frozendict())  #50 (line in Coconut source)


    @_coconut_tco  #52 (line in Coconut source)
    def __showsPrec__(self, d: int) -> ShowS:  #52 (line in Coconut source)
        return _coconut_tail_call_of(showParen)(d > 10, _coconut_base_compose(shows(toListStable(self)), (showString("fromList "), 0, False)))  #53 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unForm',))  #53 (line in Coconut source)

def toListStable(form: Form) -> T.List[(_coconut.typing.Tuple[str, str])]:  #56 (line in Coconut source)
    """
    toListStable :: Form -> [(Text, Text)]
    -- in order of their keys
    """  #60 (line in Coconut source)
    return sorted(form.__toList__(), key=_coconut.operator.itemgetter((0)))  #61 (line in Coconut source)


# Forms as text:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toListStable)  #56 (line in Coconut source)


def urlEncodeParams(pairs: _coconut.typing.Iterable[(_coconut.typing.Tuple[str, str])]) -> bytes:  #67 (line in Coconut source)
    """
    urlEncodeParams :: [(Text, Text)] -> ByteString
    """  #70 (line in Coconut source)
    _coconut_where_escape_0 = lambda s: urlEncode(True, s.encode())  #75 (line in Coconut source)


    return b"&".join(  #71 (line in Coconut source)
        (_coconut_where_escape_0(key) + b"=" + _coconut_where_escape_0(value) if value else _coconut_where_escape_0(key)  #72 (line in Coconut source)
        for key, value in pairs))  #73 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(urlEncodeParams)  #67 (line in Coconut source)


@_coconut_tco  #78 (line in Coconut source)
def urlDecodeParams(s: bytes) -> Either[str, T.List[(_coconut.typing.Tuple[str, str])]]:  #78 (line in Coconut source)
    """
    urlDecodeParams :: ByteString -> Either Text [(Text, Text)]
    """  #81 (line in Coconut source)
    pairs = [  #82 (line in Coconut source)
        [urlDecode(True, part).decode("utf-8", "replace") for part in piece.split(b"=")]  #83 (line in Coconut source)
        for piece in s.split(b"&")]  #84 (line in Coconut source)
    wrong = ["=".join(pair) for pair in pairs if len(pair) > 2]  #86 (line in Coconut source)
    if wrong:  #89 (line in Coconut source)
        return _coconut_tail_call_of(Left)(f"not a valid pair: {wrong[0]}")  #88 (line in Coconut source)
    return _coconut_tail_call_of(Right)([(pair[0], "".join(pair[1:])) for pair in pairs])  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(urlDecodeParams)  #78 (line in Coconut source)


@_coconut_tco  #94 (line in Coconut source)
def urlEncodeForm(form: Form) -> bytes:  #94 (line in Coconut source)
    """
    urlEncodeForm :: Form -> ByteString
    """  #97 (line in Coconut source)
    return _coconut_tail_call_of(urlEncodeParams)(form.__toList__())  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(urlEncodeForm)  #94 (line in Coconut source)


@_coconut_tco  #101 (line in Coconut source)
def urlEncodeFormStable(form: Form) -> bytes:  #101 (line in Coconut source)
    """
    urlEncodeFormStable :: Form -> ByteString
    -- in order of the keys
    """  #105 (line in Coconut source)
    return _coconut_tail_call_of(urlEncodeParams)(toListStable(form))  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(urlEncodeFormStable)  #101 (line in Coconut source)


@_coconut_tco  #109 (line in Coconut source)
def urlDecodeForm(s: bytes) -> Either[str, Form]:  #109 (line in Coconut source)
    """
    urlDecodeForm :: ByteString -> Either Text Form
    """  #112 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(Form.fromList, urlDecodeParams(s))  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(urlDecodeForm)  #109 (line in Coconut source)


@_coconut_tco  #116 (line in Coconut source)
def urlEncodeAsForm(x: T.Any) -> bytes:  #116 (line in Coconut source)
    """
    urlEncodeAsForm :: ToForm a => a -> ByteString
    """  #119 (line in Coconut source)
    return _coconut_tail_call_of(urlEncodeForm)(toForm(x))  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(urlEncodeAsForm)  #116 (line in Coconut source)


@_coconut_tco  #123 (line in Coconut source)
def urlEncodeAsFormStable(x: T.Any) -> bytes:  #123 (line in Coconut source)
    """
    urlEncodeAsFormStable :: ToForm a => a -> ByteString
    """  #126 (line in Coconut source)
    return _coconut_tail_call_of(urlEncodeFormStable)(toForm(x))  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(urlEncodeAsFormStable)  #123 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #130 (line in Coconut source)

@_coconut_tco  #133 (line in Coconut source)
def urlDecodeAsForm(tp: TypeForm[_coconut_typevar_A_0], s: bytes) -> Either[str, _coconut_typevar_A_0]:  #130 (line in Coconut source)
    """
    urlDecodeAsForm :: FromForm a => ByteString -> Either Text a
    """  #133 (line in Coconut source)
    return _coconut_tail_call_of((bind))(urlDecodeForm(s), _coconut_partial(fromForm, tp))  #134 (line in Coconut source)


# What's in a form:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(urlDecodeAsForm)  #130 (line in Coconut source)


@_coconut_tco  #140 (line in Coconut source)
def lookupAll(key: str, form: Form) -> _coconut.typing.Sequence[str]:  #140 (line in Coconut source)
    """
    lookupAll :: Text -> Form -> [Text]
    """  #143 (line in Coconut source)
    return _coconut_tail_call_of(form.unForm.get)(key, [])  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupAll)  #140 (line in Coconut source)


@_coconut_tco  #147 (line in Coconut source)
def lookupMaybe(key: str, form: Form) -> Either[str, Maybe[str]]:  #147 (line in Coconut source)
    """
    lookupMaybe :: Text -> Form -> Either Text (Maybe Text)
    """  #150 (line in Coconut source)
    _coconut_case_match_to_0 = list(lookupAll(key, form))  #151 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #152 (line in Coconut source)
    if not TYPE_CHECKING:  #152 (line in Coconut source)
        _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_0) if (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0)) else -1  #152 (line in Coconut source)
    if TYPE_CHECKING or _coconut_case_fact_0 == 0:  #152 (line in Coconut source)
        if TYPE_CHECKING:  #152 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #152 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #152 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 0):  #152 (line in Coconut source)
            _coconut_case_match_check_0 = True  #152 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #152 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case []\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #152 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #152 (line in Coconut source)
        return _coconut_tail_call_of(Right)(nothing)  #152 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #153 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #153 (line in Coconut source)
            if TYPE_CHECKING:  #153 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #153 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #153 (line in Coconut source)
                _coconut_match_set_name_value = _coconut.unmatched  #153 (line in Coconut source)
                value = _coconut.unmatched  #153 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 1):  #153 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_case_match_to_0[0]  #153 (line in Coconut source)
                _coconut_case_match_check_0 = True  #153 (line in Coconut source)
            if _coconut_case_match_check_0:  #153 (line in Coconut source)
                value = _coconut_match_set_name_value  #153 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #153 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [value]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #153 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #153 (line in Coconut source)
            return _coconut_tail_call_of(Right)(Just(value))  #153 (line in Coconut source)
    return _coconut_tail_call_of(Left)(f"Duplicate key {show(key)}")  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupMaybe)  #147 (line in Coconut source)


@_coconut_tco  #157 (line in Coconut source)
def lookupUnique(key: str, form: Form) -> Either[str, str]:  #157 (line in Coconut source)
    """
    lookupUnique :: Text -> Form -> Either Text Text
    """  #160 (line in Coconut source)
    return _coconut_tail_call_of((bind))(lookupMaybe(key, form), _coconut_partial(maybe, Left(f"Could not find key {show(key)}"), Right))  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupUnique)  #157 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #164 (line in Coconut source)

@_coconut_tco  #167 (line in Coconut source)
def parseAll(tp: TypeForm[_coconut_typevar_A_1], key: str, form: Form) -> Either[str, _coconut.typing.Sequence[_coconut_typevar_A_1]]:  #164 (line in Coconut source)
    """
    parseAll :: FromHttpApiData v => Text -> Form -> Either Text [v]
    """  #167 (line in Coconut source)
    return _coconut_tail_call_of(parseQueryParams)(tp, lookupAll(key, form))  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseAll)  #164 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #171 (line in Coconut source)

@_coconut_tco  #174 (line in Coconut source)
def parseMaybe(tp: TypeForm[_coconut_typevar_A_2], key: str, form: Form) -> Either[str, Maybe[_coconut_typevar_A_2]]:  #171 (line in Coconut source)
    """
    parseMaybe :: FromHttpApiData v => Text -> Form -> Either Text (Maybe v)
    """  #174 (line in Coconut source)
    return _coconut_tail_call_of((bind))(lookupMaybe(key, form), _coconut_partial(parseQueryParams, tp))  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseMaybe)  #171 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #178 (line in Coconut source)

@_coconut_tco  #181 (line in Coconut source)
def parseUnique(tp: TypeForm[_coconut_typevar_A_3], key: str, form: Form) -> Either[str, _coconut_typevar_A_3]:  #178 (line in Coconut source)
    """
    parseUnique :: FromHttpApiData v => Text -> Form -> Either Text v
    """  #181 (line in Coconut source)
    return _coconut_tail_call_of((bind))(lookupUnique(key, form), _coconut_partial(parseQueryParam, tp))  #182 (line in Coconut source)


# class ToForm and FromForm:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseUnique)  #178 (line in Coconut source)


class FormOptions(_coconut.NamedTuple("FormOptions", [("fieldLabelModifier", '_coconut.typing.Callable[[str], str]')])):  #188 (line in Coconut source)
    """
    data FormOptions = FormOptions {fieldLabelModifier :: String -> String}
    """  #191 (line in Coconut source)


    #: defaultFormOptions :: FormOptions
    __slots__ = ()  #188 (line in Coconut source)
    _coconut_is_data = True  #188 (line in Coconut source)
    __match_args__ = ('fieldLabelModifier',)  #188 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #188 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #188 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #188 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #188 (line in Coconut source)
    def __eq__(self, other):  #188 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #188 (line in Coconut source)
    def __hash__(self):  #188 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #188 (line in Coconut source)
    if not TYPE_CHECKING:  #188 (line in Coconut source)
        fieldLabelModifier: _coconut.typing.Callable[[str], str]  #188 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #188 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #188 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #188 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #188 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #188 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fieldLabelModifier,) = _coconut.data_field_getters(1)  #188 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #188 (line in Coconut source)
    def __new__(cls, fieldLabelModifier: _coconut.typing.Callable[[str], str]=ident):  #188 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (fieldLabelModifier,))  #188 (line in Coconut source)
    if not TYPE_CHECKING:  #188 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0]}  #188 (line in Coconut source)
        _field_defaults = {"fieldLabelModifier": __new__.__defaults__[0]}  #188 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fieldLabelModifier',))  #188 (line in Coconut source)

defaultFormOptions: FormOptions = FormOptions()  #195 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #195 (line in Coconut source)


if TYPE_CHECKING:  #198 (line in Coconut source)
    @_coconut_tco  #198 (line in Coconut source)
    def toForm(x: T.Any) -> Form:  #198 (line in Coconut source)
        """
    toForm :: ToForm a => a -> Form
    -- of a data type's fields, of a dict of lists, or of a list of pairs
    """  #198 (line in Coconut source)

        if _coconut.isinstance(x, Form):  #204 (line in Coconut source)
            _coconut_case_x_0 = x  #204 (line in Coconut source)
            return _coconut_case_x_0  #204 (line in Coconut source)
        _coconut_case_x_1 = x  #205 (line in Coconut source)
        if (defines)(_coconut_case_x_1, "__toForm__"):  #205 (line in Coconut source)
            return method(_coconut_case_x_1, "__toForm__")()  #205 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(_abc.Mapping, _coconut.typing.cast(_abc.Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #206 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #206 (line in Coconut source)
            _coconut_case_x_2 = _coconut_sentinel  #206 (line in Coconut source)
            return fromEntriesByKey(_coconut_case_x_2.items())  #206 (line in Coconut source)
        _coconut_case_x_3 = _coconut_sentinel  #207 (line in Coconut source)
        if (hasattr)(_coconut_case_x_3, "_fields"):  #207 (line in Coconut source)
            return genericToForm(defaultFormOptions, _coconut_case_x_3)  #207 (line in Coconut source)
        pairs = _coconut_sentinel  #208 (line in Coconut source)
        return Form.fromList(  #208 (line in Coconut source)
            ((toQueryParam(key), toQueryParam(value)) for key, value in pairs))  #209 (line in Coconut source)


else:  #198 (line in Coconut source)
    @_coconut_tco  #198 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'Form'})  #198 (line in Coconut source)
    def toForm(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #198 (line in Coconut source)
        """
    toForm :: ToForm a => a -> Form
    -- of a data type's fields, of a dict of lists, or of a list of pairs
    """  #198 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #198 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #198 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #198 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #198 (line in Coconut source)
        if not _coconut_match_check_0:  #204 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #204 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #204 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #204 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_0, Form):  #204 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_0  #204 (line in Coconut source)
                    if not _coconut_match_kwargs:  #204 (line in Coconut source)
                        _coconut_match_check_0 = True  #204 (line in Coconut source)
            if _coconut_match_check_0:  #204 (line in Coconut source)
                x = _coconut_match_set_name_x  #204 (line in Coconut source)

                return x  #204 (line in Coconut source)

        if not _coconut_match_check_0:  #205 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #205 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #205 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #205 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_1  #205 (line in Coconut source)
                if not _coconut_match_kwargs:  #205 (line in Coconut source)
                    _coconut_match_check_0 = True  #205 (line in Coconut source)
            if _coconut_match_check_0:  #205 (line in Coconut source)
                x = _coconut_match_set_name_x  #205 (line in Coconut source)
                if (defines)(x, "__toForm__"):  #205 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__toForm__"))()  #205 (line in Coconut source)
                else:  #205 (line in Coconut source)
                    _coconut_match_check_0 = False  #205 (line in Coconut source)

        if not _coconut_match_check_0:  #206 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #206 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #206 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #206 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_2, _abc.Mapping):  #206 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_2  #206 (line in Coconut source)
                    if not _coconut_match_kwargs:  #206 (line in Coconut source)
                        _coconut_match_check_0 = True  #206 (line in Coconut source)
            if _coconut_match_check_0:  #206 (line in Coconut source)
                x = _coconut_match_set_name_x  #206 (line in Coconut source)

                return _coconut_tail_call_of(fromEntriesByKey)(x.items())  #206 (line in Coconut source)

        if not _coconut_match_check_0:  #207 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #207 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #207 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #207 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_3  #207 (line in Coconut source)
                if not _coconut_match_kwargs:  #207 (line in Coconut source)
                    _coconut_match_check_0 = True  #207 (line in Coconut source)
            if _coconut_match_check_0:  #207 (line in Coconut source)
                x = _coconut_match_set_name_x  #207 (line in Coconut source)
                if (hasattr)(x, "_fields"):  #207 (line in Coconut source)

                    return _coconut_tail_call_of(genericToForm)(defaultFormOptions, x)  #207 (line in Coconut source)
                else:  #207 (line in Coconut source)
                    _coconut_match_check_0 = False  #207 (line in Coconut source)

        if not _coconut_match_check_0:  #208 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #208 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("pairs" in _coconut_match_kwargs)):  #208 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("pairs")  #208 (line in Coconut source)
                _coconut_match_set_name_pairs = _coconut_match_temp_4  #208 (line in Coconut source)
                if not _coconut_match_kwargs:  #208 (line in Coconut source)
                    _coconut_match_check_0 = True  #208 (line in Coconut source)
            if _coconut_match_check_0:  #208 (line in Coconut source)
                pairs = _coconut_match_set_name_pairs  #208 (line in Coconut source)

                return _coconut_tail_call_of(Form.fromList)(  #208 (line in Coconut source)
                    ((toQueryParam(key), toQueryParam(value)) for key, value in pairs))  #209 (line in Coconut source)



        if _coconut_match_check_0 is False:  #198 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def toForm', _coconut_match_args, _coconut_match_kwargs)  #198 (line in Coconut source)




@_coconut_tco  #213 (line in Coconut source)
def fromEntriesByKey(entries: _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, _coconut.typing.Iterable[T.Any]])]) -> Form:  #213 (line in Coconut source)
    """
    fromEntriesByKey :: (ToFormKey k, ToHttpApiData v) => [(k, [v])] -> Form
    """  #216 (line in Coconut source)
    return _coconut_tail_call_of(Form.fromList)(  #217 (line in Coconut source)
        ((toQueryParam(key), toQueryParam(value))  #218 (line in Coconut source)
        for key, values in entries  #219 (line in Coconut source)
        for value in values))  #220 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromEntriesByKey)  #213 (line in Coconut source)


@_coconut_tco  #224 (line in Coconut source)
def genericToForm(opts: FormOptions, x: T.Any) -> Form:  #224 (line in Coconut source)
    """
    genericToForm :: (Generic a, GToForm a (Rep a)) => FormOptions -> a -> Form
    -- fields that are Nothing (or None) aren't there, and those that are lists
    --  are there several times
    """  #229 (line in Coconut source)
    return _coconut_tail_call_of(fromEntriesByKey)(  #230 (line in Coconut source)
        ((opts.fieldLabelModifier(name), _values(getattr(x, name))) for name in x._fields))  #231 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(genericToForm)  #224 (line in Coconut source)


if TYPE_CHECKING:  #235 (line in Coconut source)
    def _values(x: T.Any) -> _coconut.typing.Iterable[T.Any]:  #235 (line in Coconut source)
        """What a field has to have in a form."""  #235 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #239 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #240 (line in Coconut source)
        if _coconut.isinstance(x, str):  #238 (line in Coconut source)
            _coconut_case_x_4 = x  #238 (line in Coconut source)
            return [_coconut_case_x_4,]  #238 (line in Coconut source)
        if _coconut.isinstance(x, Just):  #239 (line in Coconut source)
            _coconut_case_x_5 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(x))[0]  #239 (line in Coconut source)
            return [_coconut_case_x_5,]  #239 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #240 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_1):  #240 (line in Coconut source)
            return []  #240 (line in Coconut source)
        if x is None:  #241 (line in Coconut source)
            return []  #241 (line in Coconut source)
        _coconut_case_x_6 = x  #242 (line in Coconut source)
        if type(_coconut_case_x_6) in (list, tuple):  #242 (line in Coconut source)
            return _coconut_case_x_6  #242 (line in Coconut source)
        _coconut_case_x_7 = _coconut_sentinel  #243 (line in Coconut source)
        return [_coconut_case_x_7,]  #243 (line in Coconut source)


else:  #235 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": '_coconut.typing.Iterable[T.Any]'})  #235 (line in Coconut source)
    def _values(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #235 (line in Coconut source)
        """What a field has to have in a form."""  #235 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #235 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #235 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #235 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #235 (line in Coconut source)
        if not _coconut_match_check_1:  #238 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #238 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #238 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #238 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_5, str):  #238 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_5  #238 (line in Coconut source)
                    if not _coconut_match_kwargs:  #238 (line in Coconut source)
                        _coconut_match_check_1 = True  #238 (line in Coconut source)
            if _coconut_match_check_1:  #238 (line in Coconut source)
                x = _coconut_match_set_name_x  #238 (line in Coconut source)

                return [x,]  #238 (line in Coconut source)

        if not _coconut_match_check_1:  #239 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #239 (line in Coconut source)
            if _coconut_match_args_len == 1:  #239 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #239 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #239 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Just, 'Just', 1)  # type: _coconut_matched_fields  #239 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #239 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_7[0]  #239 (line in Coconut source)
                        if not _coconut_match_kwargs:  #239 (line in Coconut source)
                            _coconut_match_check_1 = True  #239 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #239 (line in Coconut source)
                        _coconut_match_check_1 = None  #239 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_6, Just, 'Just', 1, ())  #239 (line in Coconut source)
            if _coconut_match_check_1:  #239 (line in Coconut source)
                x = _coconut_match_set_name_x  #239 (line in Coconut source)

                return [x,]  #239 (line in Coconut source)

        if not _coconut_match_check_1:  #240 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #240 (line in Coconut source)
            if _coconut_match_args_len == 1:  #240 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #240 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #240 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #240 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #240 (line in Coconut source)
                        if not _coconut_match_kwargs:  #240 (line in Coconut source)
                            _coconut_match_check_1 = True  #240 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #240 (line in Coconut source)
                        _coconut_match_check_1 = None  #240 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_8, Nothing, 'Nothing', 0, ())  #240 (line in Coconut source)
            if _coconut_match_check_1:  #240 (line in Coconut source)

                return []  #240 (line in Coconut source)

        if not _coconut_match_check_1:  #241 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #241 (line in Coconut source)
            if _coconut_match_args_len == 1:  #241 (line in Coconut source)
                if _coconut_match_args[0] is None:  #241 (line in Coconut source)
                    if not _coconut_match_kwargs:  #241 (line in Coconut source)
                        _coconut_match_check_1 = True  #241 (line in Coconut source)
            if _coconut_match_check_1:  #241 (line in Coconut source)

                return []  #241 (line in Coconut source)

        if not _coconut_match_check_1:  #242 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #242 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #242 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #242 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_10  #242 (line in Coconut source)
                if not _coconut_match_kwargs:  #242 (line in Coconut source)
                    _coconut_match_check_1 = True  #242 (line in Coconut source)
            if _coconut_match_check_1:  #242 (line in Coconut source)
                x = _coconut_match_set_name_x  #242 (line in Coconut source)
                if type(x) in (list, tuple):  #242 (line in Coconut source)

                    return x  #242 (line in Coconut source)
                else:  #242 (line in Coconut source)
                    _coconut_match_check_1 = False  #242 (line in Coconut source)

        if not _coconut_match_check_1:  #243 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #243 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #243 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #243 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_11  #243 (line in Coconut source)
                if not _coconut_match_kwargs:  #243 (line in Coconut source)
                    _coconut_match_check_1 = True  #243 (line in Coconut source)
            if _coconut_match_check_1:  #243 (line in Coconut source)
                x = _coconut_match_set_name_x  #243 (line in Coconut source)

                return [x,]  #243 (line in Coconut source)



        if not _coconut_match_check_1:  #235 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _values', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_0)  #235 (line in Coconut source)




_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #246 (line in Coconut source)

@_coconut_tco  #251 (line in Coconut source)
def fromForm(tp: TypeForm[_coconut_typevar_A_4], form: Form) -> Either[str, _coconut_typevar_A_4]:  #246 (line in Coconut source)
    """
    fromForm :: FromForm a => Form -> Either Text a
    -- tp can be a data type, a dict of lists (T.Dict[str, T.List[int]]), or a
    --  list of pairs (T.List[(str; int)])
    """  #251 (line in Coconut source)
    _coconut_where_origin_0, _coconut_where_args_0 = type_parts(tp)  #253 (line in Coconut source)


    return _coconut_tail_call_of(_from_form)(_coconut_where_origin_0, _coconut_where_args_0, form)  #252 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromForm)  #246 (line in Coconut source)


if TYPE_CHECKING:  #256 (line in Coconut source)
    @_coconut_tco  #256 (line in Coconut source)
    def _from_form(origin: T.Any, args: T.Tuple[T.Any, ...], form: Form) -> Either[str, T.Any]:  #256 (line in Coconut source)

        _coconut_case_item_0 = origin  #258 (line in Coconut source)
        if _coconut.bool():  #258 (line in Coconut source)
            return Right(form)  #258 (line in Coconut source)
        _coconut_case_origin_0 = origin  #259 (line in Coconut source)
        if (defines)(_coconut_case_origin_0, "__fromForm__"):  #263 (line in Coconut source)
            return method(_coconut_case_origin_0, "__fromForm__")(form, *args)  #264 (line in Coconut source)
        _coconut_case_origin_1 = _coconut_sentinel  #265 (line in Coconut source)
        if _coconut_case_origin_1 in (dict, _abc.Mapping):  #265 (line in Coconut source)
            return fmap(dict, toEntriesByKey(args[0], type_parts(args[1])[1][0], form))  #266 (line in Coconut source)
        _coconut_case_origin_2 = _coconut_sentinel  #267 (line in Coconut source)
        if _coconut_case_origin_2 in (list, _abc.Sequence, _abc.Iterable):  #267 (line in Coconut source)
            return fmap(lambda entries: [(key, value) for key, values in entries for value in values], toEntriesByKey(*type_parts(args[0])[1], form))  # type: ignore  #268 (line in Coconut source)
        _coconut_case_origin_3 = _coconut_sentinel  #272 (line in Coconut source)
        if (hasattr)(_coconut_case_origin_3, "_fields"):  #272 (line in Coconut source)
            return genericFromForm(defaultFormOptions, _coconut_case_origin_3[args] if args else _coconut_case_origin_3, form)  #273 (line in Coconut source)
        _coconut_case_origin_4 = _coconut_sentinel  #274 (line in Coconut source)
        raise TypeError(  #275 (line in Coconut source)
            f"no FromForm instance for {getattr(_coconut_case_origin_4, '__name__', _coconut_case_origin_4)}")  #276 (line in Coconut source)


else:  #256 (line in Coconut source)
    @_coconut_tco  #256 (line in Coconut source)
    @_coconut_match_params('0 origin, args, form', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "form": 'Form', "return": 'Either[str, T.Any]'})  #256 (line in Coconut source)
    def _from_form(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #256 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #256 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #256 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #256 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #256 (line in Coconut source)
        if not _coconut_match_check_2:  #258 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #258 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("form" in _coconut_match_kwargs)):  #258 (line in Coconut source)
                if _coconut_match_args[0] == Form:  #258 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("form")  #258 (line in Coconut source)
                    _coconut_match_set_name_form = _coconut_match_temp_12  #258 (line in Coconut source)
                    if not _coconut_match_kwargs:  #258 (line in Coconut source)
                        _coconut_match_check_2 = True  #258 (line in Coconut source)
            if _coconut_match_check_2:  #258 (line in Coconut source)
                form = _coconut_match_set_name_form  #258 (line in Coconut source)

                return _coconut_tail_call_of(Right)(form)  #258 (line in Coconut source)

        if not _coconut_match_check_2:  #259 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #259 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("form" in _coconut_match_kwargs)):  #259 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #259 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #259 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("form")  #259 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_13  #259 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_14  #259 (line in Coconut source)
                _coconut_match_set_name_form = _coconut_match_temp_15  #259 (line in Coconut source)
                if not _coconut_match_kwargs:  #259 (line in Coconut source)
                    _coconut_match_check_2 = True  #259 (line in Coconut source)
            if _coconut_match_check_2:  #259 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #259 (line in Coconut source)
                args = _coconut_match_set_name_args  #259 (line in Coconut source)
                form = _coconut_match_set_name_form  #259 (line in Coconut source)
                if (defines)(origin, "__fromForm__"):  #263 (line in Coconut source)

                    return _coconut_tail_call_of(method(origin, "__fromForm__"))(form, *args)  #264 (line in Coconut source)
                else:  #263 (line in Coconut source)
                    _coconut_match_check_2 = False  #259 (line in Coconut source)

        if not _coconut_match_check_2:  #265 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #265 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("form" in _coconut_match_kwargs)):  #265 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #265 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #265 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("form")  #265 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_16  #265 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_17  #265 (line in Coconut source)
                _coconut_match_set_name_form = _coconut_match_temp_18  #265 (line in Coconut source)
                if not _coconut_match_kwargs:  #265 (line in Coconut source)
                    _coconut_match_check_2 = True  #265 (line in Coconut source)
            if _coconut_match_check_2:  #265 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #265 (line in Coconut source)
                args = _coconut_match_set_name_args  #265 (line in Coconut source)
                form = _coconut_match_set_name_form  #265 (line in Coconut source)
                if origin in (dict, _abc.Mapping):  #265 (line in Coconut source)

                    return _coconut_tail_call_of(fmap)(dict, toEntriesByKey(args[0], type_parts(args[1])[1][0], form))  #266 (line in Coconut source)
                else:  #265 (line in Coconut source)
                    _coconut_match_check_2 = False  #265 (line in Coconut source)

        if not _coconut_match_check_2:  #267 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #267 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("form" in _coconut_match_kwargs)):  #267 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #267 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #267 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("form")  #267 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_19  #267 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_20  #267 (line in Coconut source)
                _coconut_match_set_name_form = _coconut_match_temp_21  #267 (line in Coconut source)
                if not _coconut_match_kwargs:  #267 (line in Coconut source)
                    _coconut_match_check_2 = True  #267 (line in Coconut source)
            if _coconut_match_check_2:  #267 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #267 (line in Coconut source)
                args = _coconut_match_set_name_args  #267 (line in Coconut source)
                form = _coconut_match_set_name_form  #267 (line in Coconut source)
                if origin in (list, _abc.Sequence, _abc.Iterable):  #267 (line in Coconut source)

                    return _coconut_tail_call_of(fmap)(lambda entries: [(key, value) for key, values in entries for value in values], toEntriesByKey(*type_parts(args[0])[1], form))  # type: ignore  #268 (line in Coconut source)
                else:  #267 (line in Coconut source)
                    _coconut_match_check_2 = False  #267 (line in Coconut source)

        if not _coconut_match_check_2:  #272 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #272 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("form" in _coconut_match_kwargs)):  #272 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #272 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #272 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("form")  #272 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_22  #272 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_23  #272 (line in Coconut source)
                _coconut_match_set_name_form = _coconut_match_temp_24  #272 (line in Coconut source)
                if not _coconut_match_kwargs:  #272 (line in Coconut source)
                    _coconut_match_check_2 = True  #272 (line in Coconut source)
            if _coconut_match_check_2:  #272 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #272 (line in Coconut source)
                args = _coconut_match_set_name_args  #272 (line in Coconut source)
                form = _coconut_match_set_name_form  #272 (line in Coconut source)
                if (hasattr)(origin, "_fields"):  #272 (line in Coconut source)

                    return _coconut_tail_call_of(genericFromForm)(defaultFormOptions, origin[args] if args else origin, form)  #273 (line in Coconut source)
                else:  #272 (line in Coconut source)
                    _coconut_match_check_2 = False  #272 (line in Coconut source)

        if not _coconut_match_check_2:  #274 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #274 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #274 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #274 (line in Coconut source)
                if not _coconut_match_kwargs:  #274 (line in Coconut source)
                    _coconut_match_check_2 = True  #274 (line in Coconut source)
            if _coconut_match_check_2:  #274 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #274 (line in Coconut source)

                raise TypeError(  #275 (line in Coconut source)
                    f"no FromForm instance for {getattr(origin, '__name__', origin)}")  #276 (line in Coconut source)



        if _coconut_match_check_2 is False:  #256 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _from_form', _coconut_match_args, _coconut_match_kwargs)  #256 (line in Coconut source)




@_coconut_tco  #280 (line in Coconut source)
def toEntriesByKey(  #280 (line in Coconut source)
    key_type: T.Any,  #281 (line in Coconut source)
    value_type: T.Any,  #282 (line in Coconut source)
    form: Form  #283 (line in Coconut source)
    ) -> Either[str, T.List[(_coconut.typing.Tuple[T.Any, _coconut.typing.Sequence[T.Any]])]]:  #284 (line in Coconut source)
    """
    toEntriesByKey :: (FromFormKey k, FromHttpApiData v) => Form -> Either Text [(k, [v])]
    """  #287 (line in Coconut source)
    return _coconut_tail_call_of(_all_right)(  #288 (line in Coconut source)
        [(bind)(parseQueryParam(key_type, key),  #289 (line in Coconut source)
            (lambda k: fmap(lambda vs: (k, vs), parseQueryParams(value_type, values))))  #290 (line in Coconut source)
        for key, values in form.unForm.items()])  #292 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toEntriesByKey)  #280 (line in Coconut source)


@_coconut_tco  #296 (line in Coconut source)
def toEntriesByKeyStable(  #296 (line in Coconut source)
    key_type: T.Any,  #297 (line in Coconut source)
    value_type: T.Any,  #298 (line in Coconut source)
    form: Form  #299 (line in Coconut source)
    ) -> Either[str, T.List[(_coconut.typing.Tuple[T.Any, _coconut.typing.Sequence[T.Any]])]]:  #300 (line in Coconut source)
    """
    toEntriesByKeyStable :: (Ord k, FromFormKey k, FromHttpApiData v) => Form -> Either Text [(k, [v])]
    -- in order of the keys
    """  #304 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(  #305 (line in Coconut source)
        lambda entries: sorted(entries, key=_coconut.operator.itemgetter((0))), toEntriesByKey(key_type, value_type, form))  #306 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toEntriesByKeyStable)  #296 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #310 (line in Coconut source)

@_coconut_tco  #318 (line in Coconut source)
def genericFromForm(  #310 (line in Coconut source)
    opts: FormOptions,  #311 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_5],  #312 (line in Coconut source)
    form: Form  #313 (line in Coconut source)
    ) -> Either[str, _coconut_typevar_A_5]:  #314 (line in Coconut source)
    """
    genericFromForm :: (Generic a, GFromForm a (Rep a)) => FormOptions -> Form -> Either Text a
    -- a field that has a default needn't be there, unlike in Haskell
    """  #318 (line in Coconut source)
    _coconut_where_origin_1, _coconut_where_args_1 = type_parts(tp)  #328 (line in Coconut source)


    return _coconut_tail_call_of(fmap)(lambda fields: _coconut_where_origin_1(*fields), _all_right([  #319 (line in Coconut source)
        Right(field_defaults(_coconut_where_origin_1)[name])  #320 (line in Coconut source)
        if name in field_defaults(_coconut_where_origin_1)  #321 (line in Coconut source)
        and not lookupAll(opts.fieldLabelModifier(name), form)  #322 (line in Coconut source)
        else _from_values(  #323 (line in Coconut source)
            *type_parts(field_type), field_type, opts.fieldLabelModifier(name), form)  #324 (line in Coconut source)
        for name, field_type in field_types(_coconut_where_origin_1, _coconut_where_args_1).items()]))  #326 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(genericFromForm)  #310 (line in Coconut source)


@_coconut_tco  #331 (line in Coconut source)
def _all_right(results: _coconut.typing.Sequence[Either[str, T.Any]]) -> Either[str, T.Any]:  #331 (line in Coconut source)
    return _coconut_tail_call_of(asTypeOf)(  #331 (line in Coconut source)
        traverse(ident, results), Right([]))  #332 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all_right)  #331 (line in Coconut source)


if TYPE_CHECKING:  #336 (line in Coconut source)
    @_coconut_tco  #336 (line in Coconut source)
    def _from_values(origin: T.Any, args: T.Tuple[T.Any, ...], tp: T.Any, key: str, form: Form) -> Either[str, T.Any]:  #336 (line in Coconut source)

        _coconut_case_origin_5 = origin  #344 (line in Coconut source)
        if _coconut_case_origin_5 is Maybe or _coconut_case_origin_5 is Just:  #350 (line in Coconut source)
            return parseMaybe(args[0], key, form)  #351 (line in Coconut source)
        _coconut_case_item_1 = origin  #352 (line in Coconut source)
        if _coconut.bool():  #352 (line in Coconut source)
            if type(None) in args:  #352 (line in Coconut source)
                return fmap(_coconut_partial(maybe, None, ident), parseMaybe(T.Union[tuple((tp for tp in args if tp is not type(None)))], key, form))  # type: ignore  #353 (line in Coconut source)
        _coconut_case_origin_6 = origin  #354 (line in Coconut source)
        if _coconut_case_origin_6 in (list, _abc.Sequence, _abc.Iterable):  #360 (line in Coconut source)
            return parseAll(args[0], key, form)  #361 (line in Coconut source)
        return parseUnique(tp, key, form)  #362 (line in Coconut source)


else:  #336 (line in Coconut source)
    @_coconut_tco  #336 (line in Coconut source)
    @_coconut_match_params('0 origin, args, tp, key, form', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "tp": 'T.Any', "key": 'str', "form": 'Form', "return": 'Either[str, T.Any]'})  #336 (line in Coconut source)
    def _from_values(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #336 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #336 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #336 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #336 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #336 (line in Coconut source)
        if not _coconut_match_check_3:  #344 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #344 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 5) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("key" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("form" in _coconut_match_kwargs)):  #344 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #344 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #344 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("key")  #344 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("form")  #344 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_25  #344 (line in Coconut source)
                _coconut_match_set_name_form = _coconut_match_temp_26  #344 (line in Coconut source)
                if not _coconut_match_kwargs:  #344 (line in Coconut source)
                    _coconut_match_check_3 = True  #344 (line in Coconut source)
            if _coconut_match_check_3:  #344 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #344 (line in Coconut source)
                args = _coconut_match_set_name_args  #344 (line in Coconut source)
                key = _coconut_match_set_name_key  #344 (line in Coconut source)
                form = _coconut_match_set_name_form  #344 (line in Coconut source)
                if origin is Maybe or origin is Just:  #350 (line in Coconut source)

                    return _coconut_tail_call_of(parseMaybe)(args[0], key, form)  #351 (line in Coconut source)
                else:  #350 (line in Coconut source)
                    _coconut_match_check_3 = False  #344 (line in Coconut source)

        if not _coconut_match_check_3:  #352 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #352 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 5) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("key" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("form" in _coconut_match_kwargs)):  #352 (line in Coconut source)
                if _coconut_match_args[0] == T.Union:  #352 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #352 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("key")  #352 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("form")  #352 (line in Coconut source)
                    _coconut_match_set_name_key = _coconut_match_temp_27  #352 (line in Coconut source)
                    _coconut_match_set_name_form = _coconut_match_temp_28  #352 (line in Coconut source)
                    if not _coconut_match_kwargs:  #352 (line in Coconut source)
                        _coconut_match_check_3 = True  #352 (line in Coconut source)
            if _coconut_match_check_3:  #352 (line in Coconut source)
                args = _coconut_match_set_name_args  #352 (line in Coconut source)
                key = _coconut_match_set_name_key  #352 (line in Coconut source)
                form = _coconut_match_set_name_form  #352 (line in Coconut source)
                if type(None) in args:  #352 (line in Coconut source)

                    return _coconut_tail_call_of(fmap)(_coconut_partial(maybe, None, ident), parseMaybe(T.Union[tuple((tp for tp in args if tp is not type(None)))], key, form))  # type: ignore  #353 (line in Coconut source)
                else:  #352 (line in Coconut source)
                    _coconut_match_check_3 = False  #352 (line in Coconut source)

        if not _coconut_match_check_3:  #354 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #354 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 5) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("key" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("form" in _coconut_match_kwargs)):  #354 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #354 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #354 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("key")  #354 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("form")  #354 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_29  #354 (line in Coconut source)
                _coconut_match_set_name_form = _coconut_match_temp_30  #354 (line in Coconut source)
                if not _coconut_match_kwargs:  #354 (line in Coconut source)
                    _coconut_match_check_3 = True  #354 (line in Coconut source)
            if _coconut_match_check_3:  #354 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #354 (line in Coconut source)
                args = _coconut_match_set_name_args  #354 (line in Coconut source)
                key = _coconut_match_set_name_key  #354 (line in Coconut source)
                form = _coconut_match_set_name_form  #354 (line in Coconut source)
                if origin in (list, _abc.Sequence, _abc.Iterable):  #360 (line in Coconut source)

                    return _coconut_tail_call_of(parseAll)(args[0], key, form)  #361 (line in Coconut source)
                else:  #360 (line in Coconut source)
                    _coconut_match_check_3 = False  #354 (line in Coconut source)

        if not _coconut_match_check_3:  #362 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #362 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 5) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("key" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("form" in _coconut_match_kwargs)):  #362 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #362 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("key")  #362 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("form")  #362 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_31  #362 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_32  #362 (line in Coconut source)
                _coconut_match_set_name_form = _coconut_match_temp_33  #362 (line in Coconut source)
                if not _coconut_match_kwargs:  #362 (line in Coconut source)
                    _coconut_match_check_3 = True  #362 (line in Coconut source)
            if _coconut_match_check_3:  #362 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #362 (line in Coconut source)
                key = _coconut_match_set_name_key  #362 (line in Coconut source)
                form = _coconut_match_set_name_form  #362 (line in Coconut source)

                return _coconut_tail_call_of(parseUnique)(tp, key, form)  #362 (line in Coconut source)



        if _coconut_match_check_3 is False:  #336 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _from_values', _coconut_match_args, _coconut_match_kwargs)  #336 (line in Coconut source)




__all__ = [  #365 (line in Coconut source)
    "Form",  #366 (line in Coconut source)
    "toListStable",  #367 (line in Coconut source)
    "urlEncodeParams",  #368 (line in Coconut source)
    "urlDecodeParams",  #369 (line in Coconut source)
    "urlEncodeForm",  #370 (line in Coconut source)
    "urlEncodeFormStable",  #371 (line in Coconut source)
    "urlDecodeForm",  #372 (line in Coconut source)
    "urlEncodeAsForm",  #373 (line in Coconut source)
    "urlEncodeAsFormStable",  #374 (line in Coconut source)
    "urlDecodeAsForm",  #375 (line in Coconut source)
    "lookupAll",  #376 (line in Coconut source)
    "lookupMaybe",  #377 (line in Coconut source)
    "lookupUnique",  #378 (line in Coconut source)
    "parseAll",  #379 (line in Coconut source)
    "parseMaybe",  #380 (line in Coconut source)
    "parseUnique",  #381 (line in Coconut source)
    "FormOptions",  #382 (line in Coconut source)
    "defaultFormOptions",  #383 (line in Coconut source)
    "toForm",  #384 (line in Coconut source)
    "fromEntriesByKey",  #385 (line in Coconut source)
    "genericToForm",  #386 (line in Coconut source)
    "fromForm",  #387 (line in Coconut source)
    "toEntriesByKey",  #388 (line in Coconut source)
    "toEntriesByKeyStable",  #389 (line in Coconut source)
    "genericFromForm"]  #390 (line in Coconut source)
