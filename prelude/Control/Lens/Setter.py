#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xaec5e29a

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Control/Lens/Setter.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Lens.Setter: updating through an optic.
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
from prelude.base.classes import mempty  #7 (line in Coconut source)
from prelude.base.types import Just  #8 (line in Coconut source)
from prelude.Control.Lens.Internal import Indexed  #9 (line in Coconut source)
from prelude.Control.Lens.Internal import applied  #9 (line in Coconut source)
from prelude.Control.Lens.Internal import plain  #9 (line in Coconut source)
from prelude.Control.Lens.Internal import withIndices  #9 (line in Coconut source)
from prelude.Control.Lens.Internal import run_identity  #9 (line in Coconut source)
from prelude.Control.Lens.Type import Setter  #16 (line in Coconut source)
from prelude.Control.Lens.Type import IndexedSetter  #16 (line in Coconut source)
from prelude.Control.Monad.Reader.Class import local  #17 (line in Coconut source)
from prelude.Control.Monad.State.Class import modify  #18 (line in Coconut source)
from prelude.Control.Monad.Writer.Class import tell  #19 (line in Coconut source)
from prelude.Control.Monad.Writer.Class import pass_  #19 (line in Coconut source)
from prelude.Control.Monad.Writer.Class import censor  #19 (line in Coconut source)
from prelude.Data.Functor.Contravariant import contramap  #20 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #21 (line in Coconut source)
from prelude.Data.Functor.WithIndex import imap  #22 (line in Coconut source)


# Making setters:


def sets(update: _coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], T.Any], T.Any], T.Any]) -> Setter:  #28 (line in Coconut source)
    """
    sets :: ((a -> b) -> s -> t) -> Setter s t a b
    -- sets(fmap) is mapped
    """  #32 (line in Coconut source)
    return _coconut_lambda_partial(plain, lambda k, s: Identity(update(_coconut_base_compose(k, (run_identity, 0, False)), s)))  #33 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sets)  #28 (line in Coconut source)


setting = sets  #36 (line in Coconut source)


def isets(update: _coconut.typing.Callable[[_coconut.typing.Callable[[T.Any, T.Any], T.Any], T.Any], T.Any]) -> IndexedSetter:  #39 (line in Coconut source)
    """
    isets :: ((i -> a -> b) -> s -> t) -> IndexedSetter i s t a b
    """  #42 (line in Coconut source)
    return _coconut_lambda_partial(withIndices, lambda k, s: Identity(update(_coconut_base_compose(k, (run_identity, 0, False)), s)))  #43 (line in Coconut source)


#: mapped :: Functor f => Setter (f a) (f b) a b
#: -- every element of any Functor (only for setting)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(isets)  #39 (line in Coconut source)


mapped: Setter = sets(fmap)  #48 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #48 (line in Coconut source)

#: lifted :: Monad m => Setter (m a) (m b) a b
lifted: Setter = mapped  #51 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #51 (line in Coconut source)

#: imapped :: FunctorWithIndex i f => IndexedSetter i (f a) (f b) a b
imapped: IndexedSetter = isets(imap)  #54 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #54 (line in Coconut source)

#: contramapped :: Contravariant f => Setter (f b) (f a) a b
#: -- what goes into a Predicate, Comparison, ...
contramapped: Setter = sets(contramap)  #58 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #58 (line in Coconut source)

#: argument :: Profunctor p => Setter (p b r) (p a r) a b
#: -- what a function is given: (str |> argument %~ (.+1))(1) == "2"
argument: Setter = sets(lambda func, f: _coconut_base_compose(func, (f, 0, False)))  #62 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #62 (line in Coconut source)


# Using setters:


@_coconut_tco  #68 (line in Coconut source)
def over(l: Setter, func: _coconut.typing.Callable[[T.Any], T.Any], s: T.Any) -> T.Any:  #68 (line in Coconut source)
    """
    over :: Setter s t a b -> (a -> b) -> s -> t
    (%~) = over
    """  #72 (line in Coconut source)
    return _coconut_tail_call_of(run_identity)(applied(l, _coconut_base_compose(func, (Identity, 0, False)), s))  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(over)  #68 (line in Coconut source)


mapOf = over  #76 (line in Coconut source)


@_coconut_tco  #79 (line in Coconut source)
def iover(l: IndexedSetter, func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], s: T.Any) -> T.Any:  #79 (line in Coconut source)
    """
    iover :: IndexedSetter i s t a b -> (i -> a -> b) -> s -> t
    (%@~) = iover
    """  #83 (line in Coconut source)
    return _coconut_tail_call_of(run_identity)(applied(l, Indexed(lambda i, x: Identity(func(i, x))), s))  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iover)  #79 (line in Coconut source)


imapOf = iover  #87 (line in Coconut source)


@_coconut_tco  #90 (line in Coconut source)
def set(l: Setter, b: T.Any, s: T.Any) -> T.Any:  #90 (line in Coconut source)
    """
    set :: Setter s t a b -> b -> s -> t
    (.~) = set
    """  #94 (line in Coconut source)
    return _coconut_tail_call_of(over)(l, const(b), s)  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(set)  #90 (line in Coconut source)


set_ = set  #98 (line in Coconut source)


@_coconut_tco  #101 (line in Coconut source)
def iset(l: IndexedSetter, func: _coconut.typing.Callable[[T.Any], T.Any], s: T.Any) -> T.Any:  #101 (line in Coconut source)
    """
    iset :: IndexedSetter i s t a b -> (i -> b) -> s -> t
    (.@~) = iset
    """  #105 (line in Coconut source)
    return _coconut_tail_call_of(iover)(l, lambda i, _: func(i), s)  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iset)  #101 (line in Coconut source)


@_coconut_tco  #109 (line in Coconut source)
def assign(l: Setter, b: T.Any) -> T.Any:  #109 (line in Coconut source)
    """
    assign :: MonadState s m => Setter s s a b -> b -> m ()
    (.~=) = assign
    """  #113 (line in Coconut source)
    return _coconut_tail_call_of(modify)(_coconut_partial(set, l, b))  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(assign)  #109 (line in Coconut source)


@_coconut_tco  #117 (line in Coconut source)
def modifying(l: Setter, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #117 (line in Coconut source)
    """
    modifying :: MonadState s m => Setter s s a b -> (a -> b) -> m ()
    (%~=) = modifying
    """  #121 (line in Coconut source)
    return _coconut_tail_call_of(modify)(_coconut_partial(over, l, func))  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modifying)  #117 (line in Coconut source)


@_coconut_tco  #125 (line in Coconut source)
def imodifying(l: IndexedSetter, func: _coconut.typing.Callable[[T.Any, T.Any], T.Any]) -> T.Any:  #125 (line in Coconut source)
    """
    imodifying :: MonadState s m => IndexedSetter i s s a b -> (i -> a -> b) -> m ()
    (%@~=) = imodifying
    """  #129 (line in Coconut source)
    return _coconut_tail_call_of(modify)(_coconut_partial(iover, l, func))  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(imodifying)  #125 (line in Coconut source)


def assignA(l: Setter, func: _coconut.typing.Callable[[T.Any], T.Any]) -> _coconut.typing.Callable[[T.Any], T.Any]:  #133 (line in Coconut source)
    """
    assignA :: Setter s t a b -> (s -> b) -> s -> t
    -- set to something worked out from the whole structure
    """  #137 (line in Coconut source)
    return lambda s: set(l, func(s), s)  #138 (line in Coconut source)


# Setters in other monads:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(assignA)  #133 (line in Coconut source)


@_coconut_tco  #144 (line in Coconut source)
def scribe(l: Setter, b: T.Any, blank: T.Any=mempty) -> T.Any:  #144 (line in Coconut source)
    """
    scribe :: (MonadWriter t m, Monoid s) => Setter s t a b -> b -> m ()
    -- tell with only one part of the output filled in; blank is an empty
    --  output to fill it in on, such as ([], 0)
    """  #149 (line in Coconut source)
    return _coconut_tail_call_of(tell)(set(l, b, blank))  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scribe)  #144 (line in Coconut source)


@_coconut_tco  #153 (line in Coconut source)
def passing(l: Setter, m: T.Any) -> T.Any:  #153 (line in Coconut source)
    """
    passing :: MonadWriter w m => Setter w w u v -> m (a, u -> v) -> m a
    """  #156 (line in Coconut source)
    if TYPE_CHECKING:  #157 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((x, _coconut_partial(over, l, func))) for [x, func] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #157 (line in Coconut source)
    else:  #157 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #157 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #157 (line in Coconut source)
            if TYPE_CHECKING:  #157 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #157 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #157 (line in Coconut source)
                x = _coconut_sentinel  #157 (line in Coconut source)
                func = _coconut_sentinel  #157 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #157 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #157 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #157 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, func))', _coconut_match_args, _coconut_match_kwargs)  #157 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #157 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #157 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, func))', _coconut_match_args, _coconut_match_kwargs)  #157 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_0[0]  #157 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_match_temp_0[1]  #157 (line in Coconut source)
            if _coconut_match_kwargs:  #157 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, func))', _coconut_match_args, _coconut_match_kwargs)  #157 (line in Coconut source)
            x = _coconut_match_set_name_x  #157 (line in Coconut source)
            func = _coconut_match_set_name_func  #157 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #157 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, func))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #157 (line in Coconut source)
            return (x, _coconut_partial(over, l, func))  #157 (line in Coconut source)

    return _coconut_tail_call_of(pass_)((fmap)(((lambda _coconut_lambda_arg_0: ([((x, _coconut_partial(over, l, func))) for [x, func] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0), m))  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(passing)  #153 (line in Coconut source)


@_coconut_tco  #160 (line in Coconut source)
def censoring(l: Setter, func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #160 (line in Coconut source)
    """
    censoring :: MonadWriter w m => Setter w w u v -> (u -> v) -> m a -> m a
    """  #163 (line in Coconut source)
    return _coconut_tail_call_of(censor)(_coconut_partial(over, l, func), m)  #164 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(censoring)  #160 (line in Coconut source)


@_coconut_tco  #167 (line in Coconut source)
def locally(l: Setter, func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #167 (line in Coconut source)
    """
    locally :: MonadReader s m => Setter s s a b -> (a -> b) -> m r -> m r
    -- runs m with part of its environment changed
    """  #171 (line in Coconut source)
    return _coconut_tail_call_of(local)(_coconut_partial(over, l, func), m)  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(locally)  #167 (line in Coconut source)


@_coconut_tco  #175 (line in Coconut source)
def set_just(l: Setter, b: T.Any, s: T.Any) -> T.Any:  #175 (line in Coconut source)
    """
    set_just :: Setter s t a (Maybe b) -> b -> s -> t
    set_just = (?~)
    """  #179 (line in Coconut source)
    return _coconut_tail_call_of(set)(l, Just(b), s)  #180 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(set_just)  #175 (line in Coconut source)


__all__ = [  #183 (line in Coconut source)
    "sets",  #184 (line in Coconut source)
    "setting",  #185 (line in Coconut source)
    "isets",  #186 (line in Coconut source)
    "mapped",  #187 (line in Coconut source)
    "lifted",  #188 (line in Coconut source)
    "imapped",  #189 (line in Coconut source)
    "contramapped",  #190 (line in Coconut source)
    "argument",  #191 (line in Coconut source)
    "over",  #192 (line in Coconut source)
    "mapOf",  #193 (line in Coconut source)
    "iover",  #194 (line in Coconut source)
    "imapOf",  #195 (line in Coconut source)
    "set",  #196 (line in Coconut source)
    "set_",  #197 (line in Coconut source)
    "iset",  #198 (line in Coconut source)
    "assign",  #199 (line in Coconut source)
    "modifying",  #200 (line in Coconut source)
    "imodifying",  #201 (line in Coconut source)
    "assignA",  #202 (line in Coconut source)
    "scribe",  #203 (line in Coconut source)
    "passing",  #204 (line in Coconut source)
    "censoring",  #205 (line in Coconut source)
    "locally",  #206 (line in Coconut source)
    "set_just"]  #207 (line in Coconut source)
