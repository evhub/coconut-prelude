#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb505beaa

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Control/Lens/Getter.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Lens.Getter: reading through an optic.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

from prelude.base.classes import fmap  #7 (line in Coconut source)
from prelude.base.classes import asTypeOf  #7 (line in Coconut source)
from prelude.Control.Lens.Internal import Indexed  #8 (line in Coconut source)
from prelude.Control.Lens.Internal import applied  #8 (line in Coconut source)
from prelude.Control.Lens.Internal import plain  #8 (line in Coconut source)
from prelude.Control.Lens.Internal import withIndices  #8 (line in Coconut source)
from prelude.Control.Lens.Internal import phantom  #8 (line in Coconut source)
from prelude.Control.Lens.Internal import nothing_seen  #8 (line in Coconut source)
from prelude.Control.Lens.Type import Getter  #16 (line in Coconut source)
from prelude.Control.Lens.Type import IndexedGetter  #16 (line in Coconut source)
from prelude.Control.Monad.State.Class import gets  #17 (line in Coconut source)
from prelude.Control.Monad.Writer.Class import listen  #18 (line in Coconut source)
from prelude.Data.Functor.Const import Const  #19 (line in Coconut source)


def to(func: _coconut.typing.Callable[[T.Any], T.Any]) -> Getter:  #22 (line in Coconut source)
    """
    to :: (s -> a) -> Getter s a
    -- a function as a read-only lens: "abc" ^. to(len) == 3
    """  #26 (line in Coconut source)
    return _coconut_lambda_partial(plain, lambda k, s: phantom(k(func(s))))  #27 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(to)  #22 (line in Coconut source)


def ito(func: _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]) -> IndexedGetter:  #30 (line in Coconut source)
    """
    ito :: (s -> (i, a)) -> IndexedGetter i s a
    """  #33 (line in Coconut source)
    return _coconut_lambda_partial(withIndices, lambda k, s: phantom(k(*func(s))))  #34 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ito)  #30 (line in Coconut source)


@_coconut_tco  #37 (line in Coconut source)
def like(x: T.Any) -> Getter:  #37 (line in Coconut source)
    """
    like :: a -> Getter s a
    -- always gives the same value
    """  #41 (line in Coconut source)
    return _coconut_tail_call_of(to)(const(x))  #42 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(like)  #37 (line in Coconut source)


@_coconut_tco  #45 (line in Coconut source)
def ilike(i: T.Any, x: T.Any) -> IndexedGetter:  #45 (line in Coconut source)
    """
    ilike :: i -> a -> IndexedGetter i s a
    """  #48 (line in Coconut source)
    return _coconut_tail_call_of(ito)(const((i, x)))  #49 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ilike)  #45 (line in Coconut source)


def view(l: Getter, s: T.Any) -> T.Any:  #52 (line in Coconut source)
    """
    view :: Getter s a -> s -> a
    (^.) = flip view
    -- on a traversal, view mappends all the foci together; partially
    --  apply it to read from an environment: asks(view$(l))
    """  #58 (line in Coconut source)
    return ((asTypeOf)(applied(l, Const, s), nothing_seen)).getConst  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(view)  #52 (line in Coconut source)


def views(l: Getter, func: _coconut.typing.Callable[[T.Any], T.Any], s: T.Any) -> T.Any:  #62 (line in Coconut source)
    """
    views :: Getter s a -> (a -> r) -> s -> r
    """  #65 (line in Coconut source)
    return ((asTypeOf)(applied(l, _coconut_base_compose(func, (Const, 0, False)), s), nothing_seen)).getConst  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(views)  #62 (line in Coconut source)


def iview(l: IndexedGetter, s: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #69 (line in Coconut source)
    """
    iview :: IndexedGetter i s a -> s -> (i, a)
    (^@.) = flip iview
    """  #73 (line in Coconut source)
    return ((asTypeOf)(applied(l, Indexed(lambda i, x: Const((i, x))), s), nothing_seen)).getConst  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iview)  #69 (line in Coconut source)


def iviews(l: IndexedGetter, func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], s: T.Any) -> T.Any:  #77 (line in Coconut source)
    """
    iviews :: IndexedGetter i s a -> (i -> a -> r) -> s -> r
    """  #80 (line in Coconut source)
    return (  #81 (line in Coconut source)
        (asTypeOf)(applied(l, Indexed(lambda i, x: Const(func(i, x))), s), nothing_seen)  #82 (line in Coconut source)
        ).getConst  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iviews)  #77 (line in Coconut source)


@_coconut_tco  #86 (line in Coconut source)
def use(l: Getter) -> T.Any:  #86 (line in Coconut source)
    """
    use :: MonadState s m => Getter s a -> m a
    -- what l sees in the state: x = await use(_1)
    """  #90 (line in Coconut source)
    return _coconut_tail_call_of(gets)(_coconut_partial(view, l))  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(use)  #86 (line in Coconut source)


@_coconut_tco  #94 (line in Coconut source)
def uses(l: Getter, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #94 (line in Coconut source)
    """
    uses :: MonadState s m => Getter s a -> (a -> r) -> m r
    """  #97 (line in Coconut source)
    return _coconut_tail_call_of(gets)(_coconut_partial(views, l, func))  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uses)  #94 (line in Coconut source)


@_coconut_tco  #101 (line in Coconut source)
def iuse(l: IndexedGetter) -> T.Any:  #101 (line in Coconut source)
    """
    iuse :: MonadState s m => IndexedGetter i s a -> m (i, a)
    """  #104 (line in Coconut source)
    return _coconut_tail_call_of(gets)(_coconut_partial(iview, l))  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iuse)  #101 (line in Coconut source)


@_coconut_tco  #108 (line in Coconut source)
def iuses(l: IndexedGetter, func: _coconut.typing.Callable[[T.Any, T.Any], T.Any]) -> T.Any:  #108 (line in Coconut source)
    """
    iuses :: MonadState s m => IndexedGetter i s a -> (i -> a -> r) -> m r
    """  #111 (line in Coconut source)
    return _coconut_tail_call_of(gets)(_coconut_partial(iviews, l, func))  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iuses)  #108 (line in Coconut source)


@_coconut_tco  #115 (line in Coconut source)
def listening(l: Getter, m: T.Any) -> T.Any:  #115 (line in Coconut source)
    """
    listening :: MonadWriter w m => Getter w u -> m a -> m (a, u)
    """  #118 (line in Coconut source)
    return _coconut_tail_call_of(listenings)(l, ident, m)  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listening)  #115 (line in Coconut source)


@_coconut_tco  #122 (line in Coconut source)
def listenings(l: Getter, func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #122 (line in Coconut source)
    """
    listenings :: MonadWriter w m => Getter w u -> (u -> v) -> m a -> m (a, v)
    """  #125 (line in Coconut source)
    if TYPE_CHECKING:  #126 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((x, views(l, func, w))) for [x, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #126 (line in Coconut source)
    else:  #126 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #126 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #126 (line in Coconut source)
            if TYPE_CHECKING:  #126 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #126 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_sentinel  #126 (line in Coconut source)
                x = _coconut_sentinel  #126 (line in Coconut source)
                w = _coconut_sentinel  #126 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #126 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #126 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #126 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, w))', _coconut_match_args, _coconut_match_kwargs)  #126 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #126 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #126 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, w))', _coconut_match_args, _coconut_match_kwargs)  #126 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_0[0]  #126 (line in Coconut source)
            _coconut_match_set_name_w = _coconut_match_temp_0[1]  #126 (line in Coconut source)
            if _coconut_match_kwargs:  #126 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, w))', _coconut_match_args, _coconut_match_kwargs)  #126 (line in Coconut source)
            x = _coconut_match_set_name_x  #126 (line in Coconut source)
            w = _coconut_match_set_name_w  #126 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #126 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, w))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #126 (line in Coconut source)
            return (x, views(l, func, w))  #126 (line in Coconut source)

    return _coconut_tail_call_of((fmap))(((lambda _coconut_lambda_arg_0: ([((x, views(l, func, w))) for [x, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0), listen(m))  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listenings)  #122 (line in Coconut source)


__all__ = [  #129 (line in Coconut source)
    "to",  #130 (line in Coconut source)
    "ito",  #131 (line in Coconut source)
    "like",  #132 (line in Coconut source)
    "ilike",  #133 (line in Coconut source)
    "view",  #134 (line in Coconut source)
    "views",  #135 (line in Coconut source)
    "iview",  #136 (line in Coconut source)
    "iviews",  #137 (line in Coconut source)
    "use",  #138 (line in Coconut source)
    "uses",  #139 (line in Coconut source)
    "iuse",  #140 (line in Coconut source)
    "iuses",  #141 (line in Coconut source)
    "listening",  #142 (line in Coconut source)
    "listenings"]  #143 (line in Coconut source)
