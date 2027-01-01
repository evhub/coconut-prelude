#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4797ddfd

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../prelude-source/Data/Sequences.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Sequences: the functions of Data.List for any sequence, whose results are
sequences of the same type: lists, strs, bytes, tuples, Seqs, vectors, … (the
mono-traversable package).

    takeWhile((. > 32), b"GET /") == b"GET"
    splitElem(0, b"a\\0b") == [b"a", b"b"]
    groupAllOn((. % 3), (1, 2, 3, 4)) == [(1, 4), (2,), (3,)]

Where Haskell knows from the context what to make, the type is the first
argument: pack(bytes, [1, 2]), replicate(str, 3, "a"), repack(Seq, "abc").

Functions on a NonEmpty or a NonNull that can give something without elements,
such as filter, take it out of its type; those that can't keep it.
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



if TYPE_CHECKING:  #17 (line in Coconut source)
    import typing as T  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    try:  #17 (line in Coconut source)
        T = _coconut.typing  #17 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #17 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #17 (line in Coconut source)

from prelude.base.classes import fmap  #19 (line in Coconut source)
from prelude.base.types import compare  #20 (line in Coconut source)
from prelude.base.types import Just  #20 (line in Coconut source)
from prelude.base.types import Maybe  #20 (line in Coconut source)
from prelude.base.types import Ordering  #20 (line in Coconut source)
from prelude.base.types import error  #20 (line in Coconut source)
from prelude.base.types import nothing  #20 (line in Coconut source)
from prelude.Data.Char import isSpace  #21 (line in Coconut source)
import prelude.Data.List as _L  #22 (line in Coconut source)
from prelude.Data.List import lines  #23 (line in Coconut source)
from prelude.Data.List import unlines  #23 (line in Coconut source)
from prelude.Data.List import unwords  #23 (line in Coconut source)
from prelude.Data.List import words  #23 (line in Coconut source)
import prelude.Data.List.Split as _Split  #24 (line in Coconut source)
from prelude.Data.Maybe import fromMaybe  #25 (line in Coconut source)
from prelude.Data.Maybe import isJust  #25 (line in Coconut source)
from prelude.Data.Maybe import maybe  #25 (line in Coconut source)
from prelude.Data.MonoTraversable import _append  #26 (line in Coconut source)
from prelude.Data.MonoTraversable import _like  #26 (line in Coconut source)
from prelude.Data.MonoTraversable import headMay  #26 (line in Coconut source)
from prelude.Data.MonoTraversable import ointercalate  #26 (line in Coconut source)
from prelude.Data.MonoTraversable import olength  #26 (line in Coconut source)
from prelude.Data.MonoTraversable import onull  #26 (line in Coconut source)
from prelude.Data.MonoTraversable import opoint  #26 (line in Coconut source)
from prelude.Data.MonoTraversable import otoList  #26 (line in Coconut source)
from prelude.Data.Ord import comparing  #29 (line in Coconut source)
from prelude.Data.Text import toCaseFold  #30 (line in Coconut source)
from prelude.Data.Text import toLower  #30 (line in Coconut source)
from prelude.Data.Text import toUpper  #30 (line in Coconut source)
import prelude.Control.Monad as _M  #31 (line in Coconut source)
from prelude.typevars import TypeForm  #32 (line in Coconut source)
from prelude.util import type_parts  #33 (line in Coconut source)


def _bare(xs: T.Any) -> T.Any:  #36 (line in Coconut source)
    """What's inside of a NonNull, which is what most functions work on."""  #37 (line in Coconut source)
    return xs.toNullable if (hasattr)(xs, "toNullable") else xs  #38 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bare)  #36 (line in Coconut source)


@_coconut_tco  #41 (line in Coconut source)
def _over(func: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any) -> T.Any:  #41 (line in Coconut source)
    """A function of lists on a sequence, whose result is the same type of sequence."""  #42 (line in Coconut source)
    return _coconut_tail_call_of(_like)(xs, func(otoList(xs)))  #43 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_over)  #41 (line in Coconut source)


@_coconut_tco  #46 (line in Coconut source)
def _some_of(func: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any) -> T.Any:  #46 (line in Coconut source)
    """The same, for functions whose result can be empty."""  #47 (line in Coconut source)
    return _coconut_tail_call_of(_over)(func, _bare(xs))  #48 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_some_of)  #46 (line in Coconut source)


def _several(func: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any) -> T.List[T.Any]:  #51 (line in Coconut source)
    """A function that gives several lists, as sequences of the same type."""  #52 (line in Coconut source)
    return [_like(_bare(xs), part) for part in func(otoList(xs))]  #53 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_several)  #51 (line in Coconut source)


def _two(func: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #56 (line in Coconut source)
    _coconut_where_first_0, _coconut_where_second_0 = _several(func, xs)  #58 (line in Coconut source)


    return _coconut_where_first_0, _coconut_where_second_0  #57 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_two)  #56 (line in Coconut source)


if TYPE_CHECKING:  #61 (line in Coconut source)
    @_coconut_tco  #61 (line in Coconut source)
    def _sliced(part: slice, xs: T.Any) -> T.Any:  #61 (line in Coconut source)

        _coconut_case_xs_0 = xs  #63 (line in Coconut source)
        if type(_coconut_case_xs_0) in (str, bytes, list, tuple):  #63 (line in Coconut source)
            return _coconut_case_xs_0[part]  #63 (line in Coconut source)
        _coconut_case_xs_1 = _coconut_sentinel  #64 (line in Coconut source)
        return _some_of(_coconut.operator.itemgetter((part)), _coconut_case_xs_1)  #64 (line in Coconut source)


else:  #61 (line in Coconut source)
    @_coconut_tco  #61 (line in Coconut source)
    @_coconut_match_params('0 part, xs', {"part": 'slice', "xs": 'T.Any', "return": 'T.Any'})  #61 (line in Coconut source)
    def _sliced(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #61 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #61 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #61 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #61 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #61 (line in Coconut source)
        if not _coconut_match_check_0:  #63 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #63 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("part" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #63 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("part")  #63 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #63 (line in Coconut source)
                _coconut_match_set_name_part = _coconut_match_temp_0  #63 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_1  #63 (line in Coconut source)
                if not _coconut_match_kwargs:  #63 (line in Coconut source)
                    _coconut_match_check_0 = True  #63 (line in Coconut source)
            if _coconut_match_check_0:  #63 (line in Coconut source)
                part = _coconut_match_set_name_part  #63 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #63 (line in Coconut source)
                if type(xs) in (str, bytes, list, tuple):  #63 (line in Coconut source)

                    return xs[part]  #63 (line in Coconut source)
                else:  #63 (line in Coconut source)
                    _coconut_match_check_0 = False  #63 (line in Coconut source)

        if not _coconut_match_check_0:  #64 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #64 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("part" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #64 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("part")  #64 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #64 (line in Coconut source)
                _coconut_match_set_name_part = _coconut_match_temp_2  #64 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_3  #64 (line in Coconut source)
                if not _coconut_match_kwargs:  #64 (line in Coconut source)
                    _coconut_match_check_0 = True  #64 (line in Coconut source)
            if _coconut_match_check_0:  #64 (line in Coconut source)
                part = _coconut_match_set_name_part  #64 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #64 (line in Coconut source)

                return _coconut_tail_call_of(_some_of)(_coconut.operator.itemgetter((part)), xs)  #64 (line in Coconut source)



        if _coconut_match_check_0 is False:  #61 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _sliced', _coconut_match_args, _coconut_match_kwargs)  #61 (line in Coconut source)




_coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #67 (line in Coconut source)

@_coconut_tco  #68 (line in Coconut source)
def _rest(name: str, func: _coconut.typing.Callable[[int, _coconut_typevar_M_0], _coconut_typevar_M_0], xs: _coconut_typevar_M_0) -> _coconut_typevar_M_0:  #67 (line in Coconut source)
    """What's left of a sequence without one of its elements."""  #68 (line in Coconut source)
    if onull(xs):  #69 (line in Coconut source)
        return _coconut_tail_call_of(error)(f"Data.Sequences.{name}: empty sequence")  #69 (line in Coconut source)
    return _coconut_tail_call_of(func)(1, xs)  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rest)  #67 (line in Coconut source)


_coconut_typevar_M_1 = _coconut.typing.TypeVar("_coconut_typevar_M_1", infer_variance=True)  #72 (line in Coconut source)

@_coconut_tco  #75 (line in Coconut source)
def intersperse(x: T.Any, xs: _coconut_typevar_M_1) -> _coconut_typevar_M_1:  #72 (line in Coconut source)
    """
    intersperse :: SemiSequence seq => Element seq -> seq -> seq
    """  #75 (line in Coconut source)
    return _coconut_tail_call_of(_over)(_coconut_partial(_L.intersperse, x), xs)  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersperse)  #72 (line in Coconut source)


_coconut_typevar_M_2 = _coconut.typing.TypeVar("_coconut_typevar_M_2", infer_variance=True)  #79 (line in Coconut source)

@_coconut_tco  #82 (line in Coconut source)
def reverse(xs: _coconut_typevar_M_2) -> _coconut_typevar_M_2:  #79 (line in Coconut source)
    """
    reverse :: SemiSequence seq => seq -> seq
    """  #82 (line in Coconut source)
    return _coconut_tail_call_of(_over)(_coconut.operator.itemgetter((_coconut.slice(None, None, -1))), xs)  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reverse)  #79 (line in Coconut source)


@_coconut_tco  #86 (line in Coconut source)
def find(pred: _coconut.typing.Callable[[T.Any], bool], xs: T.Any) -> Maybe[T.Any]:  #86 (line in Coconut source)
    """
    find :: SemiSequence seq => (Element seq -> Bool) -> seq -> Maybe (Element seq)
    """  #89 (line in Coconut source)
    return _coconut_tail_call_of(_L.find)(pred, otoList(xs))  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(find)  #86 (line in Coconut source)


_coconut_typevar_M_3 = _coconut.typing.TypeVar("_coconut_typevar_M_3", infer_variance=True)  #93 (line in Coconut source)

@_coconut_tco  #96 (line in Coconut source)
def sortBy(comp: _coconut.typing.Callable[[T.Any, T.Any], Ordering], xs: _coconut_typevar_M_3) -> _coconut_typevar_M_3:  #93 (line in Coconut source)
    """
    sortBy :: SemiSequence seq => (Element seq -> Element seq -> Ordering) -> seq -> seq
    """  #96 (line in Coconut source)
    return _coconut_tail_call_of(_over)(_coconut_partial(_L.sortBy, comp), xs)  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sortBy)  #93 (line in Coconut source)


_coconut_typevar_M_4 = _coconut.typing.TypeVar("_coconut_typevar_M_4", infer_variance=True)  #100 (line in Coconut source)

@_coconut_tco  #103 (line in Coconut source)
def sortOn(func: _coconut.typing.Callable[[T.Any], T.Any], xs: _coconut_typevar_M_4) -> _coconut_typevar_M_4:  #100 (line in Coconut source)
    """
    sortOn :: (Ord o, SemiSequence seq) => (Element seq -> o) -> seq -> seq
    """  #103 (line in Coconut source)
    return _coconut_tail_call_of(sortBy)(comparing(func), xs)  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sortOn)  #100 (line in Coconut source)


_coconut_typevar_M_5 = _coconut.typing.TypeVar("_coconut_typevar_M_5", infer_variance=True)  #107 (line in Coconut source)

@_coconut_tco  #110 (line in Coconut source)
def sort(xs: _coconut_typevar_M_5) -> _coconut_typevar_M_5:  #107 (line in Coconut source)
    """
    sort :: (SemiSequence seq, Ord (Element seq)) => seq -> seq
    """  #110 (line in Coconut source)
    return _coconut_tail_call_of(sortBy)(compare, xs)  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sort)  #107 (line in Coconut source)


_coconut_typevar_M_6 = _coconut.typing.TypeVar("_coconut_typevar_M_6", infer_variance=True)  #114 (line in Coconut source)

@_coconut_tco  #117 (line in Coconut source)
def cons(x: T.Any, xs: _coconut_typevar_M_6) -> _coconut_typevar_M_6:  #114 (line in Coconut source)
    """
    cons :: SemiSequence seq => Element seq -> seq -> seq
    """  #117 (line in Coconut source)
    return _coconut_tail_call_of(_over)(lambda items: [x, *items], xs)  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cons)  #114 (line in Coconut source)


_coconut_typevar_M_7 = _coconut.typing.TypeVar("_coconut_typevar_M_7", infer_variance=True)  #121 (line in Coconut source)

@_coconut_tco  #124 (line in Coconut source)
def snoc(xs: _coconut_typevar_M_7, x: T.Any) -> _coconut_typevar_M_7:  #121 (line in Coconut source)
    """
    snoc :: SemiSequence seq => seq -> Element seq -> seq
    """  #124 (line in Coconut source)
    return _coconut_tail_call_of(_over)(lambda items: [*items, x], xs)  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(snoc)  #121 (line in Coconut source)


_coconut_typevar_M_8 = _coconut.typing.TypeVar("_coconut_typevar_M_8", infer_variance=True)  #128 (line in Coconut source)

@_coconut_tco  #131 (line in Coconut source)
def singleton(tp: TypeForm[_coconut_typevar_M_8], x: T.Any) -> _coconut_typevar_M_8:  #128 (line in Coconut source)
    """
    singleton :: MonoPointed seq => Element seq -> seq
    """  #131 (line in Coconut source)
    return _coconut_tail_call_of(opoint)(tp, x)  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(singleton)  #128 (line in Coconut source)


_coconut_typevar_M_9 = _coconut.typing.TypeVar("_coconut_typevar_M_9", infer_variance=True)  #135 (line in Coconut source)

@_coconut_tco  #138 (line in Coconut source)
def fromList(tp: TypeForm[_coconut_typevar_M_9], xs: _coconut.typing.Iterable[T.Any]) -> _coconut_typevar_M_9:  #135 (line in Coconut source)
    """
    fromList :: IsSequence seq => [Element seq] -> seq
    """  #138 (line in Coconut source)
    return _coconut_tail_call_of(_like)(type_parts(tp)[0], xs)  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromList)  #135 (line in Coconut source)


@_coconut_tco  #142 (line in Coconut source)
def lengthIndex(xs: T.Any) -> int:  #142 (line in Coconut source)
    """
    lengthIndex :: IsSequence seq => seq -> Index seq
    """  #145 (line in Coconut source)
    return _coconut_tail_call_of(olength)(xs)  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lengthIndex)  #142 (line in Coconut source)


_coconut_typevar_M_10 = _coconut.typing.TypeVar("_coconut_typevar_M_10", infer_variance=True)  #149 (line in Coconut source)

@_coconut_tco  #152 (line in Coconut source)
def break_(pred: _coconut.typing.Callable[[T.Any], bool], xs: _coconut_typevar_M_10) -> (_coconut.typing.Tuple[_coconut_typevar_M_10, _coconut_typevar_M_10]):  #149 (line in Coconut source)
    """
    break :: IsSequence seq => (Element seq -> Bool) -> seq -> (seq, seq)
    """  #152 (line in Coconut source)
    return _coconut_tail_call_of(_two)(_coconut_partial(_L.break_, pred), xs)  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(break_)  #149 (line in Coconut source)


_coconut_typevar_M_11 = _coconut.typing.TypeVar("_coconut_typevar_M_11", infer_variance=True)  #156 (line in Coconut source)

@_coconut_tco  #159 (line in Coconut source)
def span(pred: _coconut.typing.Callable[[T.Any], bool], xs: _coconut_typevar_M_11) -> (_coconut.typing.Tuple[_coconut_typevar_M_11, _coconut_typevar_M_11]):  #156 (line in Coconut source)
    """
    span :: IsSequence seq => (Element seq -> Bool) -> seq -> (seq, seq)
    """  #159 (line in Coconut source)
    return _coconut_tail_call_of(_two)(_coconut_partial(_L.span, pred), xs)  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(span)  #156 (line in Coconut source)


_coconut_typevar_M_12 = _coconut.typing.TypeVar("_coconut_typevar_M_12", infer_variance=True)  #163 (line in Coconut source)

@_coconut_tco  #166 (line in Coconut source)
def dropWhile(pred: _coconut.typing.Callable[[T.Any], bool], xs: _coconut_typevar_M_12) -> _coconut_typevar_M_12:  #163 (line in Coconut source)
    """
    dropWhile :: IsSequence seq => (Element seq -> Bool) -> seq -> seq
    """  #166 (line in Coconut source)
    return _coconut_tail_call_of(_some_of)(_coconut_partial(_L.dropWhile, pred), xs)  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropWhile)  #163 (line in Coconut source)


_coconut_typevar_M_13 = _coconut.typing.TypeVar("_coconut_typevar_M_13", infer_variance=True)  #170 (line in Coconut source)

@_coconut_tco  #173 (line in Coconut source)
def takeWhile(pred: _coconut.typing.Callable[[T.Any], bool], xs: _coconut_typevar_M_13) -> _coconut_typevar_M_13:  #170 (line in Coconut source)
    """
    takeWhile :: IsSequence seq => (Element seq -> Bool) -> seq -> seq
    """  #173 (line in Coconut source)
    return _coconut_tail_call_of(_some_of)(_coconut_partial(_L.takeWhile, pred), xs)  #174 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeWhile)  #170 (line in Coconut source)


_coconut_typevar_M_14 = _coconut.typing.TypeVar("_coconut_typevar_M_14", infer_variance=True)  #177 (line in Coconut source)

def splitAt(n: int, xs: _coconut_typevar_M_14) -> (_coconut.typing.Tuple[_coconut_typevar_M_14, _coconut_typevar_M_14]):  #177 (line in Coconut source)
    """
    splitAt :: IsSequence seq => Index seq -> seq -> (seq, seq)
    """  #180 (line in Coconut source)
    return take(n, xs), drop(n, xs)  #181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitAt)  #177 (line in Coconut source)


_coconut_typevar_M_15 = _coconut.typing.TypeVar("_coconut_typevar_M_15", infer_variance=True)  #184 (line in Coconut source)

@_coconut_tco  #187 (line in Coconut source)
def take(n: int, xs: _coconut_typevar_M_15) -> _coconut_typevar_M_15:  #184 (line in Coconut source)
    """
    take :: IsSequence seq => Index seq -> seq -> seq
    """  #187 (line in Coconut source)
    return _coconut_tail_call_of(_sliced)(slice(0, max(n, 0)), xs)  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(take)  #184 (line in Coconut source)


_coconut_typevar_M_16 = _coconut.typing.TypeVar("_coconut_typevar_M_16", infer_variance=True)  #191 (line in Coconut source)

@_coconut_tco  #194 (line in Coconut source)
def drop(n: int, xs: _coconut_typevar_M_16) -> _coconut_typevar_M_16:  #191 (line in Coconut source)
    """
    drop :: IsSequence seq => Index seq -> seq -> seq
    """  #194 (line in Coconut source)
    return _coconut_tail_call_of(_sliced)(slice(max(n, 0), None), xs)  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drop)  #191 (line in Coconut source)


_coconut_typevar_M_17 = _coconut.typing.TypeVar("_coconut_typevar_M_17", infer_variance=True)  #198 (line in Coconut source)

@_coconut_tco  #201 (line in Coconut source)
def dropEnd(n: int, xs: _coconut_typevar_M_17) -> _coconut_typevar_M_17:  #198 (line in Coconut source)
    """
    dropEnd :: IsSequence seq => Index seq -> seq -> seq
    """  #201 (line in Coconut source)
    return _coconut_tail_call_of(take)(olength(xs) - n, xs)  #202 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropEnd)  #198 (line in Coconut source)


_coconut_typevar_M_18 = _coconut.typing.TypeVar("_coconut_typevar_M_18", infer_variance=True)  #205 (line in Coconut source)

@_coconut_tco  #208 (line in Coconut source)
def partition(pred: _coconut.typing.Callable[[T.Any], bool], xs: _coconut_typevar_M_18) -> (_coconut.typing.Tuple[_coconut_typevar_M_18, _coconut_typevar_M_18]):  #205 (line in Coconut source)
    """
    partition :: IsSequence seq => (Element seq -> Bool) -> seq -> (seq, seq)
    """  #208 (line in Coconut source)
    return _coconut_tail_call_of(_two)(_coconut_partial(_L.partition, pred), xs)  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(partition)  #205 (line in Coconut source)


_coconut_typevar_M_19 = _coconut.typing.TypeVar("_coconut_typevar_M_19", infer_variance=True)  #212 (line in Coconut source)

@_coconut_tco  #215 (line in Coconut source)
def uncons(xs: _coconut_typevar_M_19) -> Maybe[(_coconut.typing.Tuple[T.Any, _coconut_typevar_M_19])]:  #212 (line in Coconut source)
    """
    uncons :: IsSequence seq => seq -> Maybe (Element seq, seq)
    """  #215 (line in Coconut source)
    if onull(xs):  #216 (line in Coconut source)
        return nothing  #216 (line in Coconut source)
    return _coconut_tail_call_of(Just)((otoList(xs)[0], drop(1, xs)))  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uncons)  #212 (line in Coconut source)


_coconut_typevar_M_20 = _coconut.typing.TypeVar("_coconut_typevar_M_20", infer_variance=True)  #219 (line in Coconut source)

@_coconut_tco  #222 (line in Coconut source)
def unsnoc(xs: _coconut_typevar_M_20) -> Maybe[(_coconut.typing.Tuple[_coconut_typevar_M_20, T.Any])]:  #219 (line in Coconut source)
    """
    unsnoc :: IsSequence seq => seq -> Maybe (seq, Element seq)
    """  #222 (line in Coconut source)
    if onull(xs):  #223 (line in Coconut source)
        return nothing  #223 (line in Coconut source)
    return _coconut_tail_call_of(Just)((dropEnd(1, xs), otoList(xs)[-1]))  #223 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsnoc)  #219 (line in Coconut source)


_coconut_typevar_M_21 = _coconut.typing.TypeVar("_coconut_typevar_M_21", infer_variance=True)  #226 (line in Coconut source)

@_coconut_tco  #229 (line in Coconut source)
def filter(pred: _coconut.typing.Callable[[T.Any], bool], xs: _coconut_typevar_M_21) -> _coconut_typevar_M_21:  #226 (line in Coconut source)
    """
    filter :: IsSequence seq => (Element seq -> Bool) -> seq -> seq
    """  #229 (line in Coconut source)
    return _coconut_tail_call_of(_some_of)(_coconut_partial(_L.filter, pred), xs)  #230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filter)  #226 (line in Coconut source)


@_coconut_tco  #233 (line in Coconut source)
def filterM(pred: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any) -> T.Any:  #233 (line in Coconut source)
    """
    filterM :: (Monad m, IsSequence seq) => (Element seq -> m Bool) -> seq -> m seq
    """  #236 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_coconut_partial(_like, _bare(xs)), _M.filterM(pred, otoList(xs)))  #237 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filterM)  #233 (line in Coconut source)


_coconut_typevar_M_22 = _coconut.typing.TypeVar("_coconut_typevar_M_22", infer_variance=True)  #240 (line in Coconut source)

@_coconut_tco  #243 (line in Coconut source)
def replicate(tp: TypeForm[_coconut_typevar_M_22], n: int, x: T.Any) -> _coconut_typevar_M_22:  #240 (line in Coconut source)
    """
    replicate :: IsSequence seq => Index seq -> Element seq -> seq
    """  #243 (line in Coconut source)
    return _coconut_tail_call_of(fromList)(tp, [x,] * n)  #244 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replicate)  #240 (line in Coconut source)


@_coconut_tco  #247 (line in Coconut source)
def replicateM(tp: T.Any, n: int, m: T.Any) -> T.Any:  #247 (line in Coconut source)
    """
    replicateM :: (Monad m, IsSequence seq) => Index seq -> m (Element seq) -> m seq
    """  #250 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_coconut_partial(fromList, tp), _M.replicateM(n, m))  #251 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replicateM)  #247 (line in Coconut source)


_coconut_typevar_M_23 = _coconut.typing.TypeVar("_coconut_typevar_M_23", infer_variance=True)  #254 (line in Coconut source)

@_coconut_tco  #257 (line in Coconut source)
def groupBy(eq: _coconut.typing.Callable[[T.Any, T.Any], bool], xs: _coconut_typevar_M_23) -> T.List[_coconut_typevar_M_23]:  #254 (line in Coconut source)
    """
    groupBy :: IsSequence seq => (Element seq -> Element seq -> Bool) -> seq -> [seq]
    """  #257 (line in Coconut source)
    return _coconut_tail_call_of(_several)(_coconut_partial(_L.groupBy, eq), xs)  #258 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(groupBy)  #254 (line in Coconut source)


_coconut_typevar_M_24 = _coconut.typing.TypeVar("_coconut_typevar_M_24", infer_variance=True)  #261 (line in Coconut source)

@_coconut_tco  #264 (line in Coconut source)
def group(xs: _coconut_typevar_M_24) -> T.List[_coconut_typevar_M_24]:  #261 (line in Coconut source)
    """
    group :: (IsSequence seq, Eq (Element seq)) => seq -> [seq]
    """  #264 (line in Coconut source)
    return _coconut_tail_call_of(groupBy)((_coconut.operator.eq), xs)  #265 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(group)  #261 (line in Coconut source)


_coconut_typevar_M_25 = _coconut.typing.TypeVar("_coconut_typevar_M_25", infer_variance=True)  #268 (line in Coconut source)

@_coconut_tco  #272 (line in Coconut source)
def groupAllOn(func: _coconut.typing.Callable[[T.Any], T.Any], xs: _coconut_typevar_M_25) -> T.List[_coconut_typevar_M_25]:  #268 (line in Coconut source)
    """
    groupAllOn :: (IsSequence seq, Eq b) => (Element seq -> b) -> seq -> [seq]
    -- groups of all of the elements for which func gives the same, in the order that they begin
    """  #272 (line in Coconut source)
    return _coconut_tail_call_of(_several)(lambda items: collectby(func, items).values(), xs)  #273 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(groupAllOn)  #268 (line in Coconut source)


_coconut_typevar_M_26 = _coconut.typing.TypeVar("_coconut_typevar_M_26", infer_variance=True)  #276 (line in Coconut source)

@_coconut_tco  #279 (line in Coconut source)
def groupAll(xs: _coconut_typevar_M_26) -> T.List[_coconut_typevar_M_26]:  #276 (line in Coconut source)
    """
    groupAll :: (IsSequence seq, Eq (Element seq)) => seq -> [seq]
    """  #279 (line in Coconut source)
    return _coconut_tail_call_of(groupAllOn)(lambda x: x, xs)  #280 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(groupAll)  #276 (line in Coconut source)


_coconut_typevar_M_27 = _coconut.typing.TypeVar("_coconut_typevar_M_27", infer_variance=True)  #283 (line in Coconut source)

@_coconut_tco  #286 (line in Coconut source)
def subsequences(xs: _coconut_typevar_M_27) -> T.List[_coconut_typevar_M_27]:  #283 (line in Coconut source)
    """
    subsequences :: IsSequence seq => seq -> [seq]
    """  #286 (line in Coconut source)
    return _coconut_tail_call_of(_several)(_L.subsequences, xs)  #287 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(subsequences)  #283 (line in Coconut source)


_coconut_typevar_M_28 = _coconut.typing.TypeVar("_coconut_typevar_M_28", infer_variance=True)  #290 (line in Coconut source)

@_coconut_tco  #293 (line in Coconut source)
def permutations(xs: _coconut_typevar_M_28) -> T.List[_coconut_typevar_M_28]:  #290 (line in Coconut source)
    """
    permutations :: IsSequence seq => seq -> [seq]
    """  #293 (line in Coconut source)
    return _coconut_tail_call_of(_several)(_L.permutations, xs)  #294 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(permutations)  #290 (line in Coconut source)


_coconut_typevar_M_29 = _coconut.typing.TypeVar("_coconut_typevar_M_29", infer_variance=True)  #297 (line in Coconut source)

@_coconut_tco  #300 (line in Coconut source)
def tailEx(xs: _coconut_typevar_M_29) -> _coconut_typevar_M_29:  #297 (line in Coconut source)
    """
    tailEx :: IsSequence seq => seq -> seq
    """  #300 (line in Coconut source)
    return _coconut_tail_call_of(_rest)("tailEx", drop, xs)  #301 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tailEx)  #297 (line in Coconut source)


_coconut_typevar_M_30 = _coconut.typing.TypeVar("_coconut_typevar_M_30", infer_variance=True)  #304 (line in Coconut source)

@_coconut_tco  #307 (line in Coconut source)
def initEx(xs: _coconut_typevar_M_30) -> _coconut_typevar_M_30:  #304 (line in Coconut source)
    """
    initEx :: IsSequence seq => seq -> seq
    """  #307 (line in Coconut source)
    return _coconut_tail_call_of(_rest)("initEx", dropEnd, xs)  #308 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(initEx)  #304 (line in Coconut source)


_coconut_typevar_M_31 = _coconut.typing.TypeVar("_coconut_typevar_M_31", infer_variance=True)  #311 (line in Coconut source)

@_coconut_tco  #314 (line in Coconut source)
def tailMay(xs: _coconut_typevar_M_31) -> Maybe[_coconut_typevar_M_31]:  #311 (line in Coconut source)
    """
    tailMay :: IsSequence seq => seq -> Maybe seq
    """  #314 (line in Coconut source)
    if onull(xs):  #315 (line in Coconut source)
        return nothing  #315 (line in Coconut source)
    return _coconut_tail_call_of(Just)(drop(1, xs))  #315 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tailMay)  #311 (line in Coconut source)


_coconut_typevar_M_32 = _coconut.typing.TypeVar("_coconut_typevar_M_32", infer_variance=True)  #318 (line in Coconut source)

@_coconut_tco  #321 (line in Coconut source)
def initMay(xs: _coconut_typevar_M_32) -> Maybe[_coconut_typevar_M_32]:  #318 (line in Coconut source)
    """
    initMay :: IsSequence seq => seq -> Maybe seq
    """  #321 (line in Coconut source)
    if onull(xs):  #322 (line in Coconut source)
        return nothing  #322 (line in Coconut source)
    return _coconut_tail_call_of(Just)(dropEnd(1, xs))  #322 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(initMay)  #318 (line in Coconut source)


_coconut_typevar_M_33 = _coconut.typing.TypeVar("_coconut_typevar_M_33", infer_variance=True)  #325 (line in Coconut source)

@_coconut_tco  #329 (line in Coconut source)
def tailDef(xs: _coconut_typevar_M_33) -> _coconut_typevar_M_33:  #325 (line in Coconut source)
    """
    tailDef :: IsSequence seq => seq -> seq
    -- empty for an empty sequence
    """  #329 (line in Coconut source)
    return _coconut_tail_call_of(drop)(1, xs)  #330 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tailDef)  #325 (line in Coconut source)


_coconut_typevar_M_34 = _coconut.typing.TypeVar("_coconut_typevar_M_34", infer_variance=True)  #333 (line in Coconut source)

@_coconut_tco  #337 (line in Coconut source)
def initDef(xs: _coconut_typevar_M_34) -> _coconut_typevar_M_34:  #333 (line in Coconut source)
    """
    initDef :: IsSequence seq => seq -> seq
    -- empty for an empty sequence
    """  #337 (line in Coconut source)
    return _coconut_tail_call_of(dropEnd)(1, xs)  #338 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(initDef)  #333 (line in Coconut source)


@_coconut_tco  #341 (line in Coconut source)
def index(xs: T.Any, n: int) -> Maybe[T.Any]:  #341 (line in Coconut source)
    """
    index :: IsSequence seq => seq -> Index seq -> Maybe (Element seq)
    """  #344 (line in Coconut source)
    if n < 0:  #345 (line in Coconut source)
        return nothing  #345 (line in Coconut source)
    return _coconut_tail_call_of(headMay)(drop(n, xs))  #345 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(index)  #341 (line in Coconut source)


@_coconut_tco  #348 (line in Coconut source)
def indexEx(xs: T.Any, n: int) -> T.Any:  #348 (line in Coconut source)
    """
    indexEx :: IsSequence seq => seq -> Index seq -> Element seq
    """  #351 (line in Coconut source)
    return _coconut_tail_call_of(maybe(error, const, index(xs, n)))("Data.Sequences.indexEx")  #352 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(indexEx)  #348 (line in Coconut source)


_coconut_typevar_M_35 = _coconut.typing.TypeVar("_coconut_typevar_M_35", infer_variance=True)  #355 (line in Coconut source)

@_coconut_tco  #358 (line in Coconut source)
def splitWhen(pred: _coconut.typing.Callable[[T.Any], bool], xs: _coconut_typevar_M_35) -> T.List[_coconut_typevar_M_35]:  #355 (line in Coconut source)
    """
    splitWhen :: IsSequence seq => (Element seq -> Bool) -> seq -> [seq]
    """  #358 (line in Coconut source)
    return _coconut_tail_call_of(_several)(_coconut_partial(_Split.splitWhen, pred), xs)  #359 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitWhen)  #355 (line in Coconut source)


_coconut_typevar_M_36 = _coconut.typing.TypeVar("_coconut_typevar_M_36", infer_variance=True)  #362 (line in Coconut source)

@_coconut_tco  #366 (line in Coconut source)
def tails(xs: _coconut_typevar_M_36) -> T.List[_coconut_typevar_M_36]:  #362 (line in Coconut source)
    """
    tails :: IsSequence seq => seq -> [seq]
    -- the longest first
    """  #366 (line in Coconut source)
    return _coconut_tail_call_of(_several)(_L.tails, xs)  #367 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tails)  #362 (line in Coconut source)


_coconut_typevar_M_37 = _coconut.typing.TypeVar("_coconut_typevar_M_37", infer_variance=True)  #370 (line in Coconut source)

@_coconut_tco  #374 (line in Coconut source)
def inits(xs: _coconut_typevar_M_37) -> T.List[_coconut_typevar_M_37]:  #370 (line in Coconut source)
    """
    inits :: IsSequence seq => seq -> [seq]
    -- the shortest first
    """  #374 (line in Coconut source)
    return _coconut_tail_call_of(_several)(_L.inits, xs)  #375 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inits)  #370 (line in Coconut source)


_coconut_typevar_M_38 = _coconut.typing.TypeVar("_coconut_typevar_M_38", infer_variance=True)  #378 (line in Coconut source)

def initTails(xs: _coconut_typevar_M_38) -> T.List[(_coconut.typing.Tuple[_coconut_typevar_M_38, _coconut_typevar_M_38])]:  #378 (line in Coconut source)
    """
    initTails :: IsSequence seq => seq -> [(seq, seq)]
    """  #381 (line in Coconut source)
    return [*zip(inits(xs), tails(xs)),]  #382 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(initTails)  #378 (line in Coconut source)


_coconut_typevar_M_39 = _coconut.typing.TypeVar("_coconut_typevar_M_39", infer_variance=True)  #385 (line in Coconut source)

@_coconut_tco  #388 (line in Coconut source)
def splitElem(x: T.Any, xs: _coconut_typevar_M_39) -> T.List[_coconut_typevar_M_39]:  #385 (line in Coconut source)
    """
    splitElem :: (IsSequence seq, Eq (Element seq)) => Element seq -> seq -> [seq]
    """  #388 (line in Coconut source)
    return _coconut_tail_call_of(splitWhen)((_coconut_complex_partial(_coconut.operator.eq, {1: x}, 2, ())), xs)  #389 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitElem)  #385 (line in Coconut source)


_coconut_typevar_M_40 = _coconut.typing.TypeVar("_coconut_typevar_M_40", infer_variance=True)  #392 (line in Coconut source)

@_coconut_tco  #395 (line in Coconut source)
def splitSeq(sep: T.Any, xs: _coconut_typevar_M_40) -> T.List[_coconut_typevar_M_40]:  #392 (line in Coconut source)
    """
    splitSeq :: (IsSequence seq, Eq (Element seq)) => seq -> seq -> [seq]
    """  #395 (line in Coconut source)
    return _coconut_tail_call_of(_several)(_coconut_partial(_Split.splitOn, otoList(sep)), xs)  #396 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitSeq)  #392 (line in Coconut source)


_coconut_typevar_M_41 = _coconut.typing.TypeVar("_coconut_typevar_M_41", infer_variance=True)  #399 (line in Coconut source)

@_coconut_tco  #402 (line in Coconut source)
def replaceSeq(old: _coconut_typevar_M_41, new: _coconut_typevar_M_41, xs: _coconut_typevar_M_41) -> _coconut_typevar_M_41:  #399 (line in Coconut source)
    """
    replaceSeq :: (IsSequence seq, Eq (Element seq)) => seq -> seq -> seq -> seq
    """  #402 (line in Coconut source)
    return _coconut_tail_call_of(ointercalate)(new, splitSeq(old, xs))  #403 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replaceSeq)  #399 (line in Coconut source)


_coconut_typevar_M_42 = _coconut.typing.TypeVar("_coconut_typevar_M_42", infer_variance=True)  #406 (line in Coconut source)

@_coconut_tco  #409 (line in Coconut source)
def stripPrefix(prefix: T.Any, xs: _coconut_typevar_M_42) -> Maybe[_coconut_typevar_M_42]:  #406 (line in Coconut source)
    """
    stripPrefix :: (IsSequence seq, Eq (Element seq)) => seq -> seq -> Maybe seq
    """  #409 (line in Coconut source)
    if (isPrefixOf)(prefix, xs):  #410 (line in Coconut source)
        return _coconut_tail_call_of(Just)(drop(olength(prefix), xs))  #410 (line in Coconut source)
    return nothing  #410 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stripPrefix)  #406 (line in Coconut source)


_coconut_typevar_M_43 = _coconut.typing.TypeVar("_coconut_typevar_M_43", infer_variance=True)  #413 (line in Coconut source)

@_coconut_tco  #416 (line in Coconut source)
def stripSuffix(suffix: T.Any, xs: _coconut_typevar_M_43) -> Maybe[_coconut_typevar_M_43]:  #413 (line in Coconut source)
    """
    stripSuffix :: (IsSequence seq, Eq (Element seq)) => seq -> seq -> Maybe seq
    """  #416 (line in Coconut source)
    if (isSuffixOf)(suffix, xs):  #417 (line in Coconut source)
        return _coconut_tail_call_of(Just)(dropEnd(olength(suffix), xs))  #417 (line in Coconut source)
    return nothing  #417 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stripSuffix)  #413 (line in Coconut source)


_coconut_typevar_M_44 = _coconut.typing.TypeVar("_coconut_typevar_M_44", infer_variance=True)  #420 (line in Coconut source)

@_coconut_tco  #424 (line in Coconut source)
def dropPrefix(prefix: T.Any, xs: _coconut_typevar_M_44) -> _coconut_typevar_M_44:  #420 (line in Coconut source)
    """
    dropPrefix :: (IsSequence seq, Eq (Element seq)) => seq -> seq -> seq
    -- if it's there
    """  #424 (line in Coconut source)
    return _coconut_tail_call_of(fromMaybe)(xs, stripPrefix(prefix, xs))  #425 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropPrefix)  #420 (line in Coconut source)


_coconut_typevar_M_45 = _coconut.typing.TypeVar("_coconut_typevar_M_45", infer_variance=True)  #428 (line in Coconut source)

@_coconut_tco  #432 (line in Coconut source)
def dropSuffix(suffix: T.Any, xs: _coconut_typevar_M_45) -> _coconut_typevar_M_45:  #428 (line in Coconut source)
    """
    dropSuffix :: (IsSequence seq, Eq (Element seq)) => seq -> seq -> seq
    -- if it's there
    """  #432 (line in Coconut source)
    return _coconut_tail_call_of(fromMaybe)(xs, stripSuffix(suffix, xs))  #433 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropSuffix)  #428 (line in Coconut source)


_coconut_typevar_M_46 = _coconut.typing.TypeVar("_coconut_typevar_M_46", infer_variance=True)  #436 (line in Coconut source)

@_coconut_tco  #440 (line in Coconut source)
def ensurePrefix(prefix: _coconut_typevar_M_46, xs: _coconut_typevar_M_46) -> _coconut_typevar_M_46:  #436 (line in Coconut source)
    """
    ensurePrefix :: (IsSequence seq, Eq (Element seq)) => seq -> seq -> seq
    -- unless it's there
    """  #440 (line in Coconut source)
    if (isPrefixOf)(prefix, xs):  #441 (line in Coconut source)
        return xs  #441 (line in Coconut source)
    return _coconut_tail_call_of((_append))(prefix, xs)  #441 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ensurePrefix)  #436 (line in Coconut source)


_coconut_typevar_M_47 = _coconut.typing.TypeVar("_coconut_typevar_M_47", infer_variance=True)  #444 (line in Coconut source)

@_coconut_tco  #448 (line in Coconut source)
def ensureSuffix(suffix: _coconut_typevar_M_47, xs: _coconut_typevar_M_47) -> _coconut_typevar_M_47:  #444 (line in Coconut source)
    """
    ensureSuffix :: (IsSequence seq, Eq (Element seq)) => seq -> seq -> seq
    -- unless it's there
    """  #448 (line in Coconut source)
    if (isSuffixOf)(suffix, xs):  #449 (line in Coconut source)
        return xs  #449 (line in Coconut source)
    return _coconut_tail_call_of((_append))(xs, suffix)  #449 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ensureSuffix)  #444 (line in Coconut source)


def isPrefixOf(xs: T.Any, ys: T.Any) -> bool:  #452 (line in Coconut source)
    """
    isPrefixOf :: (IsSequence seq, Eq (Element seq)) => seq -> seq -> Bool
    """  #455 (line in Coconut source)
    return otoList(ys)[:olength(xs)] == otoList(xs)  #456 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isPrefixOf)  #452 (line in Coconut source)


@_coconut_tco  #459 (line in Coconut source)
def isSuffixOf(xs: T.Any, ys: T.Any) -> bool:  #459 (line in Coconut source)
    """
    isSuffixOf :: (IsSequence seq, Eq (Element seq)) => seq -> seq -> Bool
    """  #462 (line in Coconut source)
    return _coconut_tail_call_of(isPrefixOf)(otoList(xs)[::-1], otoList(ys)[::-1])  #463 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSuffixOf)  #459 (line in Coconut source)


@_coconut_tco  #466 (line in Coconut source)
def isInfixOf(xs: T.Any, ys: T.Any) -> bool:  #466 (line in Coconut source)
    """
    isInfixOf :: (IsSequence seq, Eq (Element seq)) => seq -> seq -> Bool
    """  #469 (line in Coconut source)
    return _coconut_tail_call_of(_L.isInfixOf)(otoList(xs), otoList(ys))  #470 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isInfixOf)  #466 (line in Coconut source)


_coconut_typevar_M_48 = _coconut.typing.TypeVar("_coconut_typevar_M_48", infer_variance=True)  #473 (line in Coconut source)

@_coconut_tco  #476 (line in Coconut source)
def delete(x: T.Any, xs: _coconut_typevar_M_48) -> _coconut_typevar_M_48:  #473 (line in Coconut source)
    """
    delete :: (IsSequence seq, Eq (Element seq)) => Element seq -> seq -> seq
    """  #476 (line in Coconut source)
    return _coconut_tail_call_of(deleteBy)((_coconut.operator.eq), x, xs)  #477 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delete)  #473 (line in Coconut source)


_coconut_typevar_M_49 = _coconut.typing.TypeVar("_coconut_typevar_M_49", infer_variance=True)  #480 (line in Coconut source)

@_coconut_tco  #483 (line in Coconut source)
def deleteBy(eq: _coconut.typing.Callable[[T.Any, T.Any], bool], x: T.Any, xs: _coconut_typevar_M_49) -> _coconut_typevar_M_49:  #480 (line in Coconut source)
    """
    deleteBy :: (IsSequence seq, Eq (Element seq)) => (Element seq -> Element seq -> Bool) -> Element seq -> seq -> seq
    """  #483 (line in Coconut source)
    return _coconut_tail_call_of(_some_of)(_coconut_partial(_L.deleteBy, eq, x), xs)  #484 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteBy)  #480 (line in Coconut source)


_coconut_typevar_M_50 = _coconut.typing.TypeVar("_coconut_typevar_M_50", infer_variance=True)  #487 (line in Coconut source)

@_coconut_tco  #490 (line in Coconut source)
def catMaybes(xs: _coconut_typevar_M_50) -> T.Any:  #487 (line in Coconut source)
    """
    catMaybes :: (IsSequence (f (Maybe t)), Functor f, Element (f (Maybe t)) ~ Maybe t) => f (Maybe t) -> f t
    """  #490 (line in Coconut source)
    return _coconut_tail_call_of(_some_of)(lambda items: [m.x for m in items if isJust(m)], xs)  #491 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catMaybes)  #487 (line in Coconut source)


@_coconut_tco  #494 (line in Coconut source)
def unpack(xs: T.Any) -> T.List[T.Any]:  #494 (line in Coconut source)
    """
    unpack :: MonoFoldable mono => mono -> [Element mono]
    """  #497 (line in Coconut source)
    return _coconut_tail_call_of(otoList)(xs)  #498 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unpack)  #494 (line in Coconut source)


_coconut_typevar_M_51 = _coconut.typing.TypeVar("_coconut_typevar_M_51", infer_variance=True)  #501 (line in Coconut source)

@_coconut_tco  #504 (line in Coconut source)
def repack(tp: TypeForm[_coconut_typevar_M_51], xs: T.Any) -> _coconut_typevar_M_51:  #501 (line in Coconut source)
    """
    repack :: (MonoFoldable a, IsSequence b, Element a ~ Element b) => a -> b
    """  #504 (line in Coconut source)
    return _coconut_tail_call_of(fromList)(tp, otoList(xs))  #505 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(repack)  #501 (line in Coconut source)


pack = fromList  #508 (line in Coconut source)
defaultFind = find  #509 (line in Coconut source)
unsafeSplitAt = splitAt  #510 (line in Coconut source)
unsafeTake = take  #511 (line in Coconut source)
unsafeDrop = drop  #512 (line in Coconut source)
unsafeTail = tailEx  #513 (line in Coconut source)
unsafeInit = initEx  #514 (line in Coconut source)
unsafeIndex = indexEx  #515 (line in Coconut source)


# Text (a str; the lazy kind is the same here, and so is the lazy ByteString):


def breakWord(s: str) -> (_coconut.typing.Tuple[str, str]):  #521 (line in Coconut source)
    """
    breakWord :: Textual t => t -> (t, t)
    -- the first word, and what comes after the spaces that follow it
    """  #525 (line in Coconut source)
    _coconut_where_word_0, _coconut_where_rest_0 = break_(isSpace, s)  #527 (line in Coconut source)


    return (_coconut_where_word_0, dropWhile(isSpace, _coconut_where_rest_0))  #526 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(breakWord)  #521 (line in Coconut source)


def breakLine(s: str) -> (_coconut.typing.Tuple[str, str]):  #530 (line in Coconut source)
    """
    breakLine :: Textual t => t -> (t, t)
    -- the first line, and what comes after it
    """  #534 (line in Coconut source)
    _coconut_where_line_0, _coconut_where_newline_0, _coconut_where_rest_1 = s.partition("\n")  #536 (line in Coconut source)


    return (dropSuffix("\r", _coconut_where_line_0) if _coconut_where_newline_0 else _coconut_where_line_0, _coconut_where_rest_1)  #535 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(breakLine)  #530 (line in Coconut source)


@_coconut_tco  #539 (line in Coconut source)
def encodeUtf8(s: str) -> bytes:  #539 (line in Coconut source)
    """
    encodeUtf8 :: Utf8 textual binary => textual -> binary
    """  #542 (line in Coconut source)
    return _coconut_tail_call_of(s.encode)("utf-8")  #543 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeUtf8)  #539 (line in Coconut source)


@_coconut_tco  #546 (line in Coconut source)
def decodeUtf8(s: bytes) -> str:  #546 (line in Coconut source)
    """
    decodeUtf8 :: Utf8 textual binary => binary -> textual
    -- with a \ufffd for what isn't valid
    """  #550 (line in Coconut source)
    return _coconut_tail_call_of(s.decode)("utf-8", "replace")  #551 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeUtf8)  #546 (line in Coconut source)


__all__ = [  #554 (line in Coconut source)
    "break_",  #555 (line in Coconut source)
    "breakLine",  #556 (line in Coconut source)
    "breakWord",  #557 (line in Coconut source)
    "catMaybes",  #558 (line in Coconut source)
    "cons",  #559 (line in Coconut source)
    "decodeUtf8",  #560 (line in Coconut source)
    "defaultFind",  #561 (line in Coconut source)
    "delete",  #562 (line in Coconut source)
    "deleteBy",  #563 (line in Coconut source)
    "drop",  #564 (line in Coconut source)
    "dropEnd",  #565 (line in Coconut source)
    "dropPrefix",  #566 (line in Coconut source)
    "dropSuffix",  #567 (line in Coconut source)
    "dropWhile",  #568 (line in Coconut source)
    "encodeUtf8",  #569 (line in Coconut source)
    "ensurePrefix",  #570 (line in Coconut source)
    "ensureSuffix",  #571 (line in Coconut source)
    "filter",  #572 (line in Coconut source)
    "filterM",  #573 (line in Coconut source)
    "find",  #574 (line in Coconut source)
    "fromList",  #575 (line in Coconut source)
    "group",  #576 (line in Coconut source)
    "groupAll",  #577 (line in Coconut source)
    "groupAllOn",  #578 (line in Coconut source)
    "groupBy",  #579 (line in Coconut source)
    "index",  #580 (line in Coconut source)
    "indexEx",  #581 (line in Coconut source)
    "initDef",  #582 (line in Coconut source)
    "initEx",  #583 (line in Coconut source)
    "initMay",  #584 (line in Coconut source)
    "inits",  #585 (line in Coconut source)
    "initTails",  #586 (line in Coconut source)
    "intersperse",  #587 (line in Coconut source)
    "isInfixOf",  #588 (line in Coconut source)
    "isPrefixOf",  #589 (line in Coconut source)
    "isSuffixOf",  #590 (line in Coconut source)
    "lengthIndex",  #591 (line in Coconut source)
    "lines",  #592 (line in Coconut source)
    "pack",  #593 (line in Coconut source)
    "partition",  #594 (line in Coconut source)
    "permutations",  #595 (line in Coconut source)
    "repack",  #596 (line in Coconut source)
    "replaceSeq",  #597 (line in Coconut source)
    "replicate",  #598 (line in Coconut source)
    "replicateM",  #599 (line in Coconut source)
    "reverse",  #600 (line in Coconut source)
    "singleton",  #601 (line in Coconut source)
    "snoc",  #602 (line in Coconut source)
    "sort",  #603 (line in Coconut source)
    "sortBy",  #604 (line in Coconut source)
    "sortOn",  #605 (line in Coconut source)
    "span",  #606 (line in Coconut source)
    "splitAt",  #607 (line in Coconut source)
    "splitElem",  #608 (line in Coconut source)
    "splitSeq",  #609 (line in Coconut source)
    "splitWhen",  #610 (line in Coconut source)
    "stripPrefix",  #611 (line in Coconut source)
    "stripSuffix",  #612 (line in Coconut source)
    "subsequences",  #613 (line in Coconut source)
    "tailDef",  #614 (line in Coconut source)
    "tailEx",  #615 (line in Coconut source)
    "tailMay",  #616 (line in Coconut source)
    "tails",  #617 (line in Coconut source)
    "take",  #618 (line in Coconut source)
    "takeWhile",  #619 (line in Coconut source)
    "toCaseFold",  #620 (line in Coconut source)
    "toLower",  #621 (line in Coconut source)
    "toUpper",  #622 (line in Coconut source)
    "uncons",  #623 (line in Coconut source)
    "unlines",  #624 (line in Coconut source)
    "unpack",  #625 (line in Coconut source)
    "unsafeDrop",  #626 (line in Coconut source)
    "unsafeIndex",  #627 (line in Coconut source)
    "unsafeInit",  #628 (line in Coconut source)
    "unsafeSplitAt",  #629 (line in Coconut source)
    "unsafeTail",  #630 (line in Coconut source)
    "unsafeTake",  #631 (line in Coconut source)
    "unsnoc",  #632 (line in Coconut source)
    "unwords",  #633 (line in Coconut source)
    "words"]  #634 (line in Coconut source)
