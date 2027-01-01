#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x3e4b77d4

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Control/Lens/Prism.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Lens.Prism: optics with at most one focus, which can also build a
whole structure from one.

    review(_Just, 1) == Just(1)
    [Left(1), Right(2)] ^.. traversed .. _Right == [2]
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #9 (line in Coconut source)

from prelude.base.classes import fmap  #11 (line in Coconut source)
from prelude.base.classes import pure  #11 (line in Coconut source)
from prelude.base.classes import asTypeOf  #11 (line in Coconut source)
from prelude.base.types import Maybe  #12 (line in Coconut source)
from prelude.base.types import Either  #12 (line in Coconut source)
from prelude.base.types import Left  #12 (line in Coconut source)
from prelude.base.types import Right  #12 (line in Coconut source)
from prelude.base.types import Just  #12 (line in Coconut source)
from prelude.base.types import nothing  #12 (line in Coconut source)
from prelude.base.types import either  #12 (line in Coconut source)
from prelude.base.types import maybe  #12 (line in Coconut source)
from prelude.base.foldable import traverse  #13 (line in Coconut source)
from prelude.base.show import show  #14 (line in Coconut source)
from prelude.Control.Lens.Internal import Market  #15 (line in Coconut source)
from prelude.Control.Lens.Internal import run_identity  #15 (line in Coconut source)
from prelude.Control.Lens.Internal import applied  #15 (line in Coconut source)
from prelude.Control.Lens.Internal import foci  #15 (line in Coconut source)
from prelude.Control.Lens.Lens import lens  #16 (line in Coconut source)
from prelude.Control.Lens.Type import Prism  #17 (line in Coconut source)
from prelude.Control.Lens.Type import Lens  #17 (line in Coconut source)
from prelude.Control.Lens.Type import Traversal  #17 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #18 (line in Coconut source)
from prelude.Data.Profunctor import dimap  #19 (line in Coconut source)
from prelude.Data.Profunctor import right_  #19 (line in Coconut source)
from prelude.Data.Void import absurd  #20 (line in Coconut source)
from prelude.Text.Read import readMaybe  #21 (line in Coconut source)


def prism(build: _coconut.typing.Callable[[T.Any], T.Any], match_: _coconut.typing.Callable[[T.Any], Either]) -> Prism:  #24 (line in Coconut source)
    """
    prism :: (b -> t) -> (s -> Either t a) -> Prism s t a b
    -- match_ gives Right of the focus, or Left of what to leave s as if there's none
    """  #28 (line in Coconut source)
    return _coconut_base_compose(right_, (_coconut_partial(dimap, match_, _coconut_partial(either, pure, _coconut_partial(fmap, build))), 0, False))  #29 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prism)  #24 (line in Coconut source)


@_coconut_tco  #32 (line in Coconut source)
def prism_(build: _coconut.typing.Callable[[T.Any], T.Any], match_: _coconut.typing.Callable[[T.Any], Maybe]) -> Prism:  #32 (line in Coconut source)
    """
    prism' :: (b -> s) -> (s -> Maybe a) -> Prism s s a b
    """  #35 (line in Coconut source)
    return _coconut_tail_call_of(prism)(build, lambda s: maybe(Left(s), Right, match_(s)))  #36 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prism_)  #32 (line in Coconut source)


@_coconut_tco  #39 (line in Coconut source)
def withPrism(p: Prism, func: _coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], T.Any], _coconut.typing.Callable[[T.Any], Either]], T.Any]) -> T.Any:  #39 (line in Coconut source)
    """
    withPrism :: Prism s t a b -> ((b -> t) -> (s -> Either t a) -> r) -> r
    """  #42 (line in Coconut source)
    _coconut_where_both_0 = p(Market(Identity, Right))  #47 (line in Coconut source)


    return _coconut_tail_call_of(func)(  #43 (line in Coconut source)
        _coconut_base_compose(_coconut_where_both_0.build, (run_identity, 0, False)),  #44 (line in Coconut source)
        _coconut_base_compose(_coconut_where_both_0.match_, (_coconut_partial(either, _coconut_base_compose(run_identity, (Left, 0, False)), Right), 0, False)))  #45 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(withPrism)  #39 (line in Coconut source)


@_coconut_tco  #50 (line in Coconut source)
def matching(p: Prism, s: T.Any) -> Either:  #50 (line in Coconut source)
    """
    matching :: Prism s t a b -> s -> Either t a
    -- Right of the focus, or Left of s if there isn't one
    """  #54 (line in Coconut source)
    return _coconut_tail_call_of(withPrism)(p, lambda _, match_: match_(s))  #55 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(matching)  #50 (line in Coconut source)


@_coconut_tco  #58 (line in Coconut source)
def matching_(l: Traversal, s: T.Any) -> Either:  #58 (line in Coconut source)
    """
    matching_ :: Traversal s t a b -> s -> Either t a
    matching_ = matching'
    -- like matching, but for any optic: Right of the first focus
    """  #63 (line in Coconut source)
    if TYPE_CHECKING:  #64 (line in Coconut source)
        return next((map)(Right, iter(foci(l, s))), None) or Left(  #64 (line in Coconut source)
            run_identity(applied(l, Identity, s)))  #65 (line in Coconut source)
    else:  #64 (line in Coconut source)
        _coconut_tail_operand_0 = next((map)(Right, iter(foci(l, s))), None)  #64 (line in Coconut source)
        if _coconut_tail_operand_0:  #64 (line in Coconut source)
            return _coconut_tail_operand_0  #64 (line in Coconut source)
        return _coconut_tail_call_of(Left)(  #64 (line in Coconut source)
            run_identity(applied(l, Identity, s)))  #65 (line in Coconut source)



#: _Left :: Prism (Either a c) (Either b c) a b
if not TYPE_CHECKING: _coconut_lazy_annotate_def(matching_)  #58 (line in Coconut source)


_Left: Prism = prism(Left, lambda e: Right(e.x) if (isinstance)(e, Left) else Left(e))  #70 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #70 (line in Coconut source)

#: _Right :: Prism (Either c a) (Either c b) a b
_Right: Prism = prism(Right, lambda e: e if (isinstance)(e, Right) else Left(e))  #73 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #73 (line in Coconut source)

#: _Just :: Prism (Maybe a) (Maybe b) a b
_Just: Prism = prism(Just, lambda m: Right(m.x) if (isinstance)(m, Just) else Left(m))  #76 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #76 (line in Coconut source)

#: _Nothing :: Prism' (Maybe a) ()
_Nothing: Prism = prism_(  #79 (line in Coconut source)
    const(nothing), lambda m: nothing if (isinstance)(m, Just) else Just(()))  #80 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #79 (line in Coconut source)

#: _Void :: Prism s s a Void
_Void: Prism = prism(absurd, Left)  #84 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #84 (line in Coconut source)


@_coconut_tco  #87 (line in Coconut source)
def _Show(tp: T.Any) -> Prism:  #87 (line in Coconut source)
    """
    _Show :: (Read a, Show a) => Prism' String a
    -- takes the type to read, which Haskell infers: "5" ^? _Show(int) == Just(5)
    """  #91 (line in Coconut source)
    return _coconut_tail_call_of(prism_)(show, lambda s: readMaybe(s, tp))  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_Show)  #87 (line in Coconut source)


@_coconut_tco  #95 (line in Coconut source)
def only(x: T.Any) -> Prism:  #95 (line in Coconut source)
    """
    only :: Eq a => a -> Prism' a ()
    -- focuses on a () if a value is x
    """  #99 (line in Coconut source)
    return _coconut_tail_call_of(nearly)(x, (_coconut_complex_partial(_coconut.operator.eq, {1: x}, 2, ())))  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(only)  #95 (line in Coconut source)


@_coconut_tco  #103 (line in Coconut source)
def nearly(x: T.Any, pred: _coconut.typing.Callable[[T.Any], bool]) -> Prism:  #103 (line in Coconut source)
    """
    nearly :: a -> (a -> Bool) -> Prism' a ()
    """  #106 (line in Coconut source)
    return _coconut_tail_call_of(prism_)(const(x), lambda s: Just(()) if pred(s) else nothing)  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nearly)  #103 (line in Coconut source)


@_coconut_tco  #110 (line in Coconut source)
def prefixed(prefix: T.Any) -> Prism:  #110 (line in Coconut source)
    """
    prefixed :: Eq a => [a] -> Prism' [a] [a]
    -- what comes after a prefix
    """  #114 (line in Coconut source)
    return _coconut_tail_call_of(prism_)(  #115 (line in Coconut source)
        (_coconut_left_section(_coconut.operator.add, prefix)),  #116 (line in Coconut source)
        lambda s: Just(s[len(prefix):]) if s[:len(prefix)] == prefix else nothing)  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prefixed)  #110 (line in Coconut source)


@_coconut_tco  #121 (line in Coconut source)
def suffixed(suffix: T.Any) -> Prism:  #121 (line in Coconut source)
    """
    suffixed :: Eq a => [a] -> Prism' [a] [a]
    -- what comes before a suffix
    """  #125 (line in Coconut source)
    return _coconut_tail_call_of(prism_)((_coconut_complex_partial(_coconut.operator.add, {1:  #126 (line in Coconut source)
        suffix}, 2, ())),  #127 (line in Coconut source)
        lambda s: Just(s[:len(s) - len(suffix)]) if s[  #128 (line in Coconut source)
            max(0, len(s) - len(suffix)):  #129 (line in Coconut source)
        ] == suffix else nothing)  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(suffixed)  #121 (line in Coconut source)


def isn_t(p: Prism, s: T.Any) -> bool:  #134 (line in Coconut source)
    """
    isn't :: Prism s t a b -> s -> Bool
    """  #137 (line in Coconut source)
    return (isinstance)(matching(p, s), Left)  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isn_t)  #134 (line in Coconut source)


@_coconut_tco  #141 (line in Coconut source)
def aside(p: Prism) -> Prism:  #141 (line in Coconut source)
    """
    aside :: Prism s t a b -> Prism (e, s) (e, t) (e, a) (e, b)
    -- a prism on the second half of a pair, keeping the first
    """  #145 (line in Coconut source)
    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #146 (line in Coconut source)
        if TYPE_CHECKING:  #146 (line in Coconut source)
            build = match_ = _coconut.typing.cast(_coconut.typing.Any, None)  #146 (line in Coconut source)
        else:  #146 (line in Coconut source)
            try: build = _coconut_lambda_locals_0['build'] if 'build' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #146 (line in Coconut source)
            except _coconut.NameError: pass  #146 (line in Coconut source)
            try: match_ = _coconut_lambda_locals_0['match_'] if 'match_' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[1]()  #146 (line in Coconut source)
            except _coconut.NameError: pass  #146 (line in Coconut source)
        if TYPE_CHECKING:  #146 (line in Coconut source)
            _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((e, build(x))) for  #147 (line in Coconut source)
                [e, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #148 (line in Coconut source)
        else:  #146 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #146 (line in Coconut source)
            def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #146 (line in Coconut source)
                if TYPE_CHECKING:  #146 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut.unmatched  #146 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut.unmatched  #146 (line in Coconut source)
                    e = _coconut.unmatched  #146 (line in Coconut source)
                    x = _coconut.unmatched  #146 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #147 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #146 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #146 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((e, x))', _coconut_match_args, _coconut_match_kwargs)  #146 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #146 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #146 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((e, x))', _coconut_match_args, _coconut_match_kwargs)  #146 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_temp_0[0]  #146 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_0[1]  #146 (line in Coconut source)
                if _coconut_match_kwargs:  #146 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((e, x))', _coconut_match_args, _coconut_match_kwargs)  #146 (line in Coconut source)
                e = _coconut_match_set_name_e  #146 (line in Coconut source)
                x = _coconut_match_set_name_x  #146 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #146 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((e, x))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #146 (line in Coconut source)
                return (e, build(x))  #147 (line in Coconut source)

        return _coconut_lambda_0  #146 (line in Coconut source)
    def _coconut_lambda_builder_1(_coconut_lambda_locals_1, _coconut_lambda_refs_1):  #146 (line in Coconut source)
        if TYPE_CHECKING:  #146 (line in Coconut source)
            build = match_ = _coconut.typing.cast(_coconut.typing.Any, None)  #146 (line in Coconut source)
        else:  #146 (line in Coconut source)
            try: build = _coconut_lambda_locals_1['build'] if 'build' in _coconut_lambda_locals_1 else _coconut_lambda_refs_1()[0]()  #146 (line in Coconut source)
            except _coconut.NameError: pass  #146 (line in Coconut source)
            try: match_ = _coconut_lambda_locals_1['match_'] if 'match_' in _coconut_lambda_locals_1 else _coconut_lambda_refs_1()[1]()  #146 (line in Coconut source)
            except _coconut.NameError: pass  #146 (line in Coconut source)
        if TYPE_CHECKING:  #146 (line in Coconut source)
            _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(either(lambda t: Left((e, t)), lambda x: Right((e, x)), match_(s))) for [e, s] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #148 (line in Coconut source)
        else:  #146 (line in Coconut source)
            @_coconut_tco  #146 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #146 (line in Coconut source)
            def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #146 (line in Coconut source)
                if TYPE_CHECKING:  #146 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut.unmatched  #146 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut.unmatched  #146 (line in Coconut source)
                    e = _coconut.unmatched  #148 (line in Coconut source)
                    s = _coconut.unmatched  #148 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #148 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #146 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #146 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((e, s))', _coconut_match_args, _coconut_match_kwargs)  #146 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #146 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 2)):  #146 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((e, s))', _coconut_match_args, _coconut_match_kwargs)  #146 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_temp_1[0]  #146 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_1[1]  #146 (line in Coconut source)
                if _coconut_match_kwargs:  #146 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((e, s))', _coconut_match_args, _coconut_match_kwargs)  #146 (line in Coconut source)
                e = _coconut_match_set_name_e  #146 (line in Coconut source)
                s = _coconut_match_set_name_s  #146 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #146 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((e, s))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #146 (line in Coconut source)
                return _coconut_tail_call_of(either)(lambda t: Left((e, t)), lambda x: Right((e, x)), match_(s))  #148 (line in Coconut source)

        return _coconut_lambda_1  #146 (line in Coconut source)
    return _coconut_tail_call_of(withPrism)(p, lambda build, match_: prism(  #146 (line in Coconut source)
        (((lambda _coconut_lambda_arg_0: ([((e, build(x))) for  #147 (line in Coconut source)
        [e,  #148 (line in Coconut source)
        x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: build, lambda: match_, ))))),  #147 (line in Coconut source)
        (((lambda _coconut_lambda_arg_0: ([(either(lambda t: Left((e, t)), lambda x: Right((e, x)), match_(s))) for [e, s] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_1(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: build, lambda: match_, )))))))  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(aside)  #141 (line in Coconut source)


@_coconut_tco  #152 (line in Coconut source)
def without(p: Prism, q: Prism) -> Prism:  #152 (line in Coconut source)
    """
    without :: Prism s t a b -> Prism u v c d -> Prism (Either s u) (Either t v) (Either a c) (Either b d)
    -- a prism on each side of an Either
    """  #156 (line in Coconut source)
    return _coconut_tail_call_of(withPrism)(p, lambda p_build, p_match: withPrism(q, lambda q_build, q_match: prism(  #157 (line in Coconut source)
        _coconut_partial(either, _coconut_base_compose(p_build, (Left, 0, False)), _coconut_base_compose(q_build, (Right, 0, False))),  #158 (line in Coconut source)
        _coconut_partial(either,  #159 (line in Coconut source)
            _coconut_base_compose(p_match, (_coconut_partial(either, _coconut_base_compose(Left, (Left, 0, False)), _coconut_base_compose(Left, (Right, 0, False))), 0, False)),  #160 (line in Coconut source)
            _coconut_base_compose(q_match, (_coconut_partial(either, _coconut_base_compose(Right, (Left, 0, False)), _coconut_base_compose(Right, (Right, 0, False))), 0, False))))))  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(without)  #152 (line in Coconut source)


@_coconut_tco  #166 (line in Coconut source)
def below(p: Prism) -> Prism:  #166 (line in Coconut source)
    """
    below :: Traversable f => Prism' s a -> Prism' (f s) (f a)
    -- matches only if every element does
    """  #170 (line in Coconut source)
    return _coconut_tail_call_of(withPrism)(p, lambda build, match_: prism(  #171 (line in Coconut source)
        _coconut_partial(fmap, build),  #172 (line in Coconut source)
        lambda s: either(lambda _: Left(s), Right, (asTypeOf)(traverse(match_, s), Right(None)))))  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(below)  #166 (line in Coconut source)


@_coconut_tco  #177 (line in Coconut source)
def outside(p: Prism) -> Lens:  #177 (line in Coconut source)
    """
    outside :: Representable p => Prism s t a b -> Lens (p t r) (p s r) (p b r) (p a r)
    -- a lens onto what a function does with one constructor:
    --  (const(0) |> outside(_Just) .~ len)(Just([1, 2])) == 2
    """  #182 (line in Coconut source)
    return _coconut_tail_call_of(withPrism)(p, lambda build, match_: lens(  #183 (line in Coconut source)
        lambda f: _coconut_base_compose(build, (f, 0, False)),  #184 (line in Coconut source)
        lambda f, g: _coconut_base_compose(match_, (_coconut_partial(either, f, g), 0, False))))  #185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(outside)  #177 (line in Coconut source)


clonePrism = ident  #189 (line in Coconut source)


__all__ = [  #192 (line in Coconut source)
    "prism",  #193 (line in Coconut source)
    "prism_",  #194 (line in Coconut source)
    "withPrism",  #195 (line in Coconut source)
    "matching",  #196 (line in Coconut source)
    "matching_",  #197 (line in Coconut source)
    "_Left",  #198 (line in Coconut source)
    "_Right",  #199 (line in Coconut source)
    "_Just",  #200 (line in Coconut source)
    "_Nothing",  #201 (line in Coconut source)
    "_Void",  #202 (line in Coconut source)
    "_Show",  #203 (line in Coconut source)
    "only",  #204 (line in Coconut source)
    "nearly",  #205 (line in Coconut source)
    "prefixed",  #206 (line in Coconut source)
    "suffixed",  #207 (line in Coconut source)
    "isn_t",  #208 (line in Coconut source)
    "aside",  #209 (line in Coconut source)
    "without",  #210 (line in Coconut source)
    "below",  #211 (line in Coconut source)
    "outside",  #212 (line in Coconut source)
    "clonePrism"]  #213 (line in Coconut source)
