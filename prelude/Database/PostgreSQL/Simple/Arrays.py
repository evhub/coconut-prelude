#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x22d3f111

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Database/PostgreSQL/Simple/Arrays.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Database.PostgreSQL.Simple.Arrays: the text that arrays are, such as
{1,2,NULL} and {"a b",c}.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType]
else:
    from __coconut__ import *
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



import re as _re  #6 (line in Coconut source)
if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

from prelude.base.classes import fmap  #9 (line in Coconut source)
from prelude.base.deriving import Ord  #10 (line in Coconut source)
from prelude.base.deriving import deriving  #10 (line in Coconut source)
from prelude.base.types import Either  #11 (line in Coconut source)
from prelude.base.types import Left  #11 (line in Coconut source)
from prelude.base.types import Right  #11 (line in Coconut source)


@deriving(Ord)  #14 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('ArrayFormat'))  #15 (line in Coconut source)
class _coconut_union_ArrayFormat(_coconut.union_base):  #15 (line in Coconut source)
    """
    data ArrayFormat = Array [ArrayFormat] | Plain ByteString | Quoted ByteString
    -- an array, or an element of one, which has quotes if it needs them (so
    --  Plain(b"NULL") is a NULL, and Quoted(b"NULL") is text)
    """  #20 (line in Coconut source)
    __slots__ = ()  #15 (line in Coconut source)
    if TYPE_CHECKING:  #15 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Array], _coconut.typing.Type[Plain], _coconut.typing.Type[Quoted]], ...]]'  #15 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ArrayFormat]]'  #15 (line in Coconut source)
    else:  #15 (line in Coconut source)
        _coconut_union_variants = ('Array', 'Plain', 'Quoted')  #15 (line in Coconut source)
class Array(_coconut_union_ArrayFormat, _coconut.NamedTuple("Array", [("items", '_coconut.typing.Sequence[ArrayFormat]')]), _coconut.union_variant):  #21 (line in Coconut source)
    __slots__ = ()  #21 (line in Coconut source)
    _coconut_is_data = True  #21 (line in Coconut source)
    __match_args__ = ('items',)  #21 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #21 (line in Coconut source)
    def __eq__(self, other):  #21 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #21 (line in Coconut source)
    def __hash__(self):  #21 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #21 (line in Coconut source)
    if not TYPE_CHECKING:  #21 (line in Coconut source)
        items: _coconut.typing.Sequence[ArrayFormat]  #21 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #21 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #21 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #21 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #21 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #21 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (items,) = _coconut.data_field_getters(1)  #21 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #21 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('items',))  #21 (line in Coconut source)
class Plain(_coconut_union_ArrayFormat, _coconut.NamedTuple("Plain", [("text", 'bytes')]), _coconut.union_variant):  #22 (line in Coconut source)
    __slots__ = ()  #22 (line in Coconut source)
    _coconut_is_data = True  #22 (line in Coconut source)
    __match_args__ = ('text',)  #22 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #22 (line in Coconut source)
    def __eq__(self, other):  #22 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #22 (line in Coconut source)
    def __hash__(self):  #22 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #22 (line in Coconut source)
    if not TYPE_CHECKING:  #22 (line in Coconut source)
        text: bytes  #22 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #22 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #22 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #22 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #22 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #22 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #22 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #22 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #22 (line in Coconut source)
class Quoted(_coconut_union_ArrayFormat, _coconut.NamedTuple("Quoted", [("text", 'bytes')]), _coconut.union_variant):  #23 (line in Coconut source)
    __slots__ = ()  #23 (line in Coconut source)
    _coconut_is_data = True  #23 (line in Coconut source)
    __match_args__ = ('text',)  #23 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #23 (line in Coconut source)
    def __eq__(self, other):  #23 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #23 (line in Coconut source)
    def __hash__(self):  #23 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #23 (line in Coconut source)
    if not TYPE_CHECKING:  #23 (line in Coconut source)
        text: bytes  #23 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #23 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #23 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #23 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #23 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #23 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #23 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #23 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #23 (line in Coconut source)


if TYPE_CHECKING:  #15 (line in Coconut source)
    ArrayFormat = Array | Plain | Quoted  #15 (line in Coconut source)
else:  #15 (line in Coconut source)
    _coconut_union_ArrayFormat.__union_variants__ = (Array, Plain, Quoted)  #15 (line in Coconut source)
    _coconut_union_ArrayFormat.__union__ = _coconut_union_ArrayFormat  #15 (line in Coconut source)
    ArrayFormat = _coconut_union_ArrayFormat  #15 (line in Coconut source)

if TYPE_CHECKING:  #26 (line in Coconut source)
    _Tokens = _coconut.TypeAliasType("_Tokens", 'T.Iterator[T.Match[bytes]]')  # type: _coconut.typing.TypeAlias  #26 (line in Coconut source)
else:  #26 (line in Coconut source)
    _Tokens = _coconut_type_alias('_Tokens', 'T.Iterator[T.Match[bytes]]', _coconut.globals())  #26 (line in Coconut source)



@memoize(16)  #29 (line in Coconut source)
@_coconut_tco  #30 (line in Coconut source)
def _token_of(delim: str) -> T.Pattern[bytes]:  #30 (line in Coconut source)
    """An element with quotes, one without, or a brace or delimiter."""  #31 (line in Coconut source)
    _coconut_where_mark_0 = _re.escape(delim.encode())  #35 (line in Coconut source)


    # (an array whose first index isn't 1 says so: [0:2]={1,2,3})
    return _coconut_tail_call_of(_re.compile)(  #32 (line in Coconut source)
        br'"((?:[^"\\]|\\.)*)"|([^"{}' + _coconut_where_mark_0 + br']+)|([{}' + _coconut_where_mark_0 + br'])', _re.DOTALL)  #33 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_token_of)  #29 (line in Coconut source)


_BOUNDS = _re.compile(br"(?:\[[-+\d]+:[-+\d]+\])+=")  #39 (line in Coconut source)

_ESCAPED = _re.compile(br"\\(.)", _re.DOTALL)  #41 (line in Coconut source)


def _items(tokens: _Tokens) -> T.List[ArrayFormat]:  #44 (line in Coconut source)
    """The elements up to the end of the array that tokens are in."""  #45 (line in Coconut source)
    return [  #46 (line in Coconut source)
        _item(token, tokens) for token in takewhile(lambda token: token[3] != b"}", tokens)  #47 (line in Coconut source)
        if token[3] in (None, b"{")]  #48 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_items)  #44 (line in Coconut source)


def _item(token: T.Match[bytes], tokens: _Tokens) -> ArrayFormat:  #52 (line in Coconut source)
    return (Quoted(_ESCAPED.sub(br"\1", token[1])) if token[1] is not None  #53 (line in Coconut source)
        else Plain(token[2]) if token[2] is not None  #54 (line in Coconut source)
        else Array(_items(tokens)))  #55 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_item)  #52 (line in Coconut source)


def _is_array(tokens: T.List[T.Match[bytes]], size: int) -> bool:  #59 (line in Coconut source)
    _coconut_where_braces_0 = [token[3] for token in tokens]  #66 (line in Coconut source)


    return (  #60 (line in Coconut source)
        sum((len(token[0]) for token in tokens)) == size  #61 (line in Coconut source)
        and tokens[0][3] == b"{"  #62 (line in Coconut source)
        and tokens[-1][3] == b"}"  #63 (line in Coconut source)
        and _coconut_where_braces_0.count(b"{") == _coconut_where_braces_0.count(b"}"))  #64 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_array)  #59 (line in Coconut source)


@_coconut_tco  #69 (line in Coconut source)
def arrayFormat(delim: str, text: bytes) -> Either[str, ArrayFormat]:  #69 (line in Coconut source)
    """
    arrayFormat :: Char -> Parser ArrayFormat
    -- all of a text as an array, with a delimiter between its elements, which
    --  is a comma for every type but box
    """  #74 (line in Coconut source)
    _coconut_where_bounds_0 = _BOUNDS.match(text)  #80 (line in Coconut source)
    _coconut_where_start_0 = 0 if _coconut_where_bounds_0 is None else _coconut_where_bounds_0.end()  #81 (line in Coconut source)
    _coconut_where_tokens_0 = [*_token_of(delim).finditer(text, _coconut_where_start_0),]  #82 (line in Coconut source)


    if _coconut_where_tokens_0 and _is_array(_coconut_where_tokens_0, len(text) - _coconut_where_start_0):  #77 (line in Coconut source)
        return _coconut_tail_call_of(Right)(_item(_coconut_where_tokens_0[0], iter(_coconut_where_tokens_0[1:])))  #76 (line in Coconut source)
    return _coconut_tail_call_of(Left)(f"not an array: {text[:40]!r}")  #78 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(arrayFormat)  #69 (line in Coconut source)


@_coconut_tco  #85 (line in Coconut source)
def array(delim: str, text: bytes) -> Either[str, _coconut.typing.Sequence[ArrayFormat]]:  #85 (line in Coconut source)
    """
    array :: Char -> Parser [ArrayFormat]
    """  #88 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #89 (line in Coconut source)
    def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #89 (line in Coconut source)
        if TYPE_CHECKING:  #89 (line in Coconut source)
            _coconut_match_set_name_items = _coconut_sentinel  #89 (line in Coconut source)
            items = _coconut_sentinel  #89 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #89 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #89 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #89 (line in Coconut source)
            raise _coconut_FunctionMatchError('def (Array(items))', _coconut_match_args, _coconut_match_kwargs)  #89 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_args[0]  #89 (line in Coconut source)
        if not (_coconut.isinstance(_coconut_match_temp_0, Array)):  #89 (line in Coconut source)
            raise _coconut_FunctionMatchError('def (Array(items))', _coconut_match_args, _coconut_match_kwargs)  #89 (line in Coconut source)
        _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_match_temp_0, Array, 'Array', 1)  #89 (line in Coconut source)
        if _coconut_match_temp_1 is None:  #89 (line in Coconut source)
            raise _coconut_FunctionMatchError('def (Array(items))', _coconut_match_args, _coconut_match_kwargs)  #89 (line in Coconut source)
        _coconut_match_set_name_items = _coconut_match_temp_1[0]  #89 (line in Coconut source)
        if _coconut_match_kwargs:  #89 (line in Coconut source)
            raise _coconut_FunctionMatchError('def (Array(items))', _coconut_match_args, _coconut_match_kwargs)  #89 (line in Coconut source)
        items = _coconut_match_set_name_items  #89 (line in Coconut source)
        return items  #89 (line in Coconut source)

    return _coconut_tail_call_of((fmap))(_coconut_lambda_0, arrayFormat(delim, text))  #89 (line in Coconut source)


# Back to text:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(array)  #85 (line in Coconut source)


@_coconut_tco  #95 (line in Coconut source)
def fmt(delim: str, x: ArrayFormat) -> bytes:  #95 (line in Coconut source)
    """
    fmt :: Char -> ArrayFormat -> ByteString
    -- an element's text by itself, without the quotes
    """  #99 (line in Coconut source)
    return _coconut_tail_call_of(_shown)(False, delim, x)  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fmt)  #95 (line in Coconut source)


@_coconut_tco  #103 (line in Coconut source)
def delimit(delim: str, items: _coconut.typing.Sequence[ArrayFormat]) -> bytes:  #103 (line in Coconut source)
    """
    delimit :: Char -> [ArrayFormat] -> ByteString
    """  #106 (line in Coconut source)
    return _coconut_tail_call_of((b"," if any(map((_coconut_complex_partial(isinstance, {1: Array}, 2, ())), items)) else delim.encode()).join)(  #107 (line in Coconut source)
        map(_coconut_partial(_shown, True, delim), items))  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delimit)  #103 (line in Coconut source)


if TYPE_CHECKING:  #112 (line in Coconut source)
    def _shown(is_quoted: bool, delim: str, x: ArrayFormat) -> bytes:  #112 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #112 (line in Coconut source)
            if _coconut.isinstance(x, Array) or _coconut.isinstance(x, Plain):  #112 (line in Coconut source)
                pass  #112 (line in Coconut source)
            elif _coconut.isinstance(x, Quoted):  #112 (line in Coconut source)
                _coconut.match_unhandled(x)  #112 (line in Coconut source)
                if is_quoted is True or is_quoted is False:  #112 (line in Coconut source)
                    pass  #112 (line in Coconut source)
                else:  #112 (line in Coconut source)
                    _coconut.match_must_be_total(is_quoted)  #112 (line in Coconut source)
            else:  #112 (line in Coconut source)
                _coconut.match_must_be_total(x)  #112 (line in Coconut source)
        if _coconut.isinstance(x, Array):  #114 (line in Coconut source)
            items = x.items  #114 (line in Coconut source)
            return b"{" + delimit(delim, items) + b"}"  #114 (line in Coconut source)
        if _coconut.isinstance(x, Plain):  #115 (line in Coconut source)
            _coconut_case_text_0 = x.text  #115 (line in Coconut source)
            return _coconut_case_text_0  #115 (line in Coconut source)
        if _coconut.isinstance(is_quoted, _coconut.bool) and is_quoted is True and _coconut.isinstance(x, Quoted):  #116 (line in Coconut source)
            _coconut_case_text_1 = x.text  #116 (line in Coconut source)
            return b'"' + esc(_coconut_case_text_1) + b'"'  #116 (line in Coconut source)
        if _coconut.isinstance(is_quoted, _coconut.bool) and is_quoted is False and _coconut.isinstance(x, Quoted):  #117 (line in Coconut source)
            _coconut_case_text_2 = x.text  #117 (line in Coconut source)
            return _coconut_case_text_2  #117 (line in Coconut source)


        raise _coconut.NotImplementedError  #112 (line in Coconut source)
else:  #112 (line in Coconut source)
    @_coconut_match_params('3 is_quoted, delim, x', {"is_quoted": 'bool', "delim": 'str', "x": 'ArrayFormat', "return": 'bytes'})  #112 (line in Coconut source)
    def _shown(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #112 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #112 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #112 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #112 (line in Coconut source)
        if not _coconut_match_check_0:  #114 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("delim" not in _coconut_match_kwargs):  #114 (line in Coconut source)
                _coconut_match_set_name_delim = _coconut_match_args[1]  #114 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[2]  #114 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Array):  #114 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_match_temp_2, Array, 'Array', 1)  #114 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #114 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_match_temp_3[0]  #114 (line in Coconut source)
                        if not _coconut_match_kwargs:  #114 (line in Coconut source)
                            _coconut_match_check_0 = True  #114 (line in Coconut source)
            if _coconut_match_check_0:  #114 (line in Coconut source)
                delim = _coconut_match_set_name_delim  #114 (line in Coconut source)
                items = _coconut_match_set_name_items  #114 (line in Coconut source)

                return b"{" + delimit(delim, items) + b"}"  #114 (line in Coconut source)

        if not _coconut_match_check_0:  #115 (line in Coconut source)
            if _coconut_match_args_len == 3:  #115 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[2]  #115 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Plain):  #115 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_data_fields(_coconut_match_temp_4, Plain, 'Plain', 1)  #115 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #115 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_5[0]  #115 (line in Coconut source)
                        if not _coconut_match_kwargs:  #115 (line in Coconut source)
                            _coconut_match_check_0 = True  #115 (line in Coconut source)
            if _coconut_match_check_0:  #115 (line in Coconut source)
                text = _coconut_match_set_name_text  #115 (line in Coconut source)

                return text  #115 (line in Coconut source)

        if not _coconut_match_check_0:  #116 (line in Coconut source)
            if _coconut_match_args_len == 3:  #116 (line in Coconut source)
                if _coconut_match_args[0] is True:  #116 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[2]  #116 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_6, Quoted):  #116 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_data_fields(_coconut_match_temp_6, Quoted, 'Quoted', 1)  #116 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #116 (line in Coconut source)
                            _coconut_match_set_name_text = _coconut_match_temp_7[0]  #116 (line in Coconut source)
                            if not _coconut_match_kwargs:  #116 (line in Coconut source)
                                _coconut_match_check_0 = True  #116 (line in Coconut source)
            if _coconut_match_check_0:  #116 (line in Coconut source)
                text = _coconut_match_set_name_text  #116 (line in Coconut source)

                return b'"' + esc(text) + b'"'  #116 (line in Coconut source)

        if not _coconut_match_check_0:  #117 (line in Coconut source)
            if _coconut_match_args_len == 3:  #117 (line in Coconut source)
                if _coconut_match_args[0] is False:  #117 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[2]  #117 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_8, Quoted):  #117 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_data_fields(_coconut_match_temp_8, Quoted, 'Quoted', 1)  #117 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #117 (line in Coconut source)
                            _coconut_match_set_name_text = _coconut_match_temp_9[0]  #117 (line in Coconut source)
                            if not _coconut_match_kwargs:  #117 (line in Coconut source)
                                _coconut_match_check_0 = True  #117 (line in Coconut source)
            if _coconut_match_check_0:  #117 (line in Coconut source)
                text = _coconut_match_set_name_text  #117 (line in Coconut source)

                return text  #117 (line in Coconut source)



        if _coconut_match_check_0 is False:  #112 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _shown', _coconut_match_args, _coconut_match_kwargs)  #112 (line in Coconut source)




@_coconut_tco  #120 (line in Coconut source)
def esc(text: bytes) -> bytes:  #120 (line in Coconut source)
    """
    esc :: ByteString -> ByteString
    -- escapes the characters that end or change what's in quotes
    """  #124 (line in Coconut source)
    return _coconut_tail_call_of(text.replace(b"\\", b"\\\\").replace)(b'"', b'\\"')  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(esc)  #120 (line in Coconut source)


__all__ = [  #128 (line in Coconut source)
    "ArrayFormat",  #129 (line in Coconut source)
    "Array",  #130 (line in Coconut source)
    "Plain",  #131 (line in Coconut source)
    "Quoted",  #132 (line in Coconut source)
    "arrayFormat",  #133 (line in Coconut source)
    "array",  #134 (line in Coconut source)
    "fmt",  #135 (line in Coconut source)
    "delimit",  #136 (line in Coconut source)
    "esc"]  #137 (line in Coconut source)
