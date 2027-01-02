#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x18f2c0f6

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Text/Pandoc/Walk.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Pandoc.Walk: changing or collecting everything of one type in a document.
In Haskell, the type of the function says what of, and here it's an argument:
    from prelude.Text.Pandoc.Definition import Block, Header, Inline, Link, Pandoc, Para

    case def behead:
        type(block: Block) -> Block
        case(Header(n, _, xs) if n >= 2) = Para([Emph(xs)])
        case(x) = x

    case def urls:
        type(inline: Inline) -> T.List[str]
        case(Link(_, _, (url, _))) = [url]
        case(_) = []

    walk(Block, behead, doc)   # the document, with small headers as text
    query(Inline, urls, doc)   # all of its links
The type can be Inline, Block, a list of either (type Inline[], for what a run
of text, or a list of blocks, is next to), Meta, MetaValue, or any other type
in Text.Pandoc.Definition; and what's walked can be any of those.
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



if TYPE_CHECKING:  #23 (line in Coconut source)
    import typing as T  #23 (line in Coconut source)
else:  #23 (line in Coconut source)
    try:  #23 (line in Coconut source)
        T = _coconut.typing  #23 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #23 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #23 (line in Coconut source)

from prelude.base.classes import bind  #25 (line in Coconut source)
from prelude.base.classes import mconcat  #25 (line in Coconut source)
from prelude.base.classes import pure  #25 (line in Coconut source)
from prelude.base.classes import fmap  #25 (line in Coconut source)
from prelude.base.foldable import mapM  #26 (line in Coconut source)
from prelude.Text.Pandoc.Internal import layer  #27 (line in Coconut source)
from prelude.Text.Pandoc.Internal import shapeOf  #27 (line in Coconut source)
from prelude.Text.Pandoc.Internal import typeOf  #27 (line in Coconut source)
from prelude.Text.Pandoc.Internal import within  #27 (line in Coconut source)
from prelude.typevars import TypeForm  #28 (line in Coconut source)


def _has(tp: T.Any, wanted: T.Any) -> bool:  #31 (line in Coconut source)
    return shapeOf(wanted) in within(tp)  #31 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_has)  #31 (line in Coconut source)


@_coconut_tco  #34 (line in Coconut source)
def _walk(wanted: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any], tp: T.Any, x: T.Any) -> T.Any:  #34 (line in Coconut source)
    if not _has(tp, wanted):  #35 (line in Coconut source)
        return x  #36 (line in Coconut source)
    parts, whole = layer(shapeOf(tp), x)  #37 (line in Coconut source)
    walked = whole([_walk(wanted, func, part, y) for part, y in parts])  #38 (line in Coconut source)
    if shapeOf(tp) == shapeOf(wanted):  #39 (line in Coconut source)
        return _coconut_tail_call_of(func)(walked)  #39 (line in Coconut source)
    return walked  #39 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_walk)  #34 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #42 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #42 (line in Coconut source)

@_coconut_tco  #47 (line in Coconut source)
def walk(tp: TypeForm[_coconut_typevar_A_0], func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_A_0], x: _coconut_typevar_B_0) -> _coconut_typevar_B_0:  #42 (line in Coconut source)
    """
    walk :: Walkable a b => (a -> a) -> b -> b
    -- x, with everything of the type tp in it changed by func, which gets each
    --  of them after what's in it has been changed
    """  #47 (line in Coconut source)
    return _coconut_tail_call_of(_walk)(tp, T.cast(T.Any, func), typeOf(x, tp), x)  #48 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(walk)  #42 (line in Coconut source)


@_coconut_tco  #51 (line in Coconut source)
def _walkM(wanted: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any], tp: T.Any, x: T.Any) -> T.Any:  #51 (line in Coconut source)
    if not _has(tp, wanted):  #52 (line in Coconut source)
        return _coconut_tail_call_of(pure)(x)  #53 (line in Coconut source)
    parts, whole = layer(shapeOf(tp), x)  #54 (line in Coconut source)
    walked = fmap(whole, mapM(lambda part: _walkM(wanted, func, *part), list(parts)))  #55 (line in Coconut source)
    if shapeOf(tp) == shapeOf(wanted):  #56 (line in Coconut source)
        return _coconut_tail_call_of(bind)(walked, func)  #56 (line in Coconut source)
    return walked  #56 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_walkM)  #51 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #59 (line in Coconut source)

@_coconut_tco  #63 (line in Coconut source)
def walkM(tp: TypeForm[_coconut_typevar_A_1], func: _coconut.typing.Callable[[_coconut_typevar_A_1], T.Any], x: T.Any) -> T.Any:  #59 (line in Coconut source)
    """
    walkM :: (Walkable a b, Monad m) => (a -> m a) -> b -> m b
    -- like walk, with a function that gives actions, which are done in order
    """  #63 (line in Coconut source)
    return _coconut_tail_call_of(_walkM)(tp, T.cast(T.Any, func), typeOf(x, tp), x)  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(walkM)  #59 (line in Coconut source)


def _found(wanted: T.Any, tp: T.Any, x: T.Any) -> _coconut.typing.Iterable[T.Any]:  #67 (line in Coconut source)
    """Everything of a type in something, with what's outside before what's inside."""  #68 (line in Coconut source)
    if not _has(tp, wanted):  #69 (line in Coconut source)
        return ()  #70 (line in Coconut source)
    parts, _ = layer(shapeOf(tp), x)  #71 (line in Coconut source)
    inside = flatten([_found(wanted, part, y) for part, y in parts])  #72 (line in Coconut source)
    return _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: (x,), _coconut_eager_thunk(lambda: inside)))) if shapeOf(tp) == shapeOf(wanted) else inside  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_found)  #67 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #76 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #76 (line in Coconut source)

@_coconut_tco  #81 (line in Coconut source)
def query(tp: TypeForm[_coconut_typevar_A_2], func: _coconut.typing.Callable[[_coconut_typevar_A_2], _coconut_typevar_C_0], x: T.Any) -> _coconut_typevar_C_0:  #76 (line in Coconut source)
    """
    query :: (Walkable a b, Monoid c) => (a -> c) -> b -> c
    -- what func gives for everything of the type tp in x, put together with
    --  (<>): a list, a str, or any other Monoid (and mempty if there's none)
    """  #81 (line in Coconut source)
    return _coconut_tail_call_of((mconcat))(  #82 (line in Coconut source)
        (map)(T.cast(T.Any, func),  #84 (line in Coconut source)
        _found(tp, typeOf(x, tp), x)))  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(query)  #76 (line in Coconut source)


__all__ = [  #89 (line in Coconut source)
    "walk",  #90 (line in Coconut source)
    "walkM",  #91 (line in Coconut source)
    "query"]  #92 (line in Coconut source)
