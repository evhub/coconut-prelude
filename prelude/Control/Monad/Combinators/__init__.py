#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x57c940f

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Control/Monad/Combinators/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Monad.Combinators (the parser-combinators package): combinators for
any monad with <|>, such as the parsers of Megaparsec, Parsec, and ReadP,
transformers over them, and STM.

    from prelude.Control.Monad.Combinators import between, sepBy, someTill

    numbers = between(char("["), char("]"), sepBy(number, char(",")))

The ones that Haskell names with a prime end in an underscore, so count' is
count_ (manyTill_ and someTill_ have an underscore in Haskell too).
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType]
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



if TYPE_CHECKING:  #14 (line in Coconut source)
    import typing as T  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    try:  #14 (line in Coconut source)
        T = _coconut.typing  #14 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #14 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #14 (line in Coconut source)

from prelude.base.classes import fmap  # NOQA (re-exported)  #16 (line in Coconut source)
from prelude.base.classes import pure  # NOQA (re-exported)  #16 (line in Coconut source)
from prelude.base.classes import bind  # NOQA (re-exported)  #16 (line in Coconut source)
from prelude.base.classes import liftA2  # NOQA (re-exported)  #16 (line in Coconut source)
from prelude.base.classes import seqAr  # NOQA (re-exported)  #16 (line in Coconut source)
from prelude.base.classes import seqAl  # NOQA (re-exported)  #16 (line in Coconut source)
from prelude.base.classes import void  # NOQA (re-exported)  #16 (line in Coconut source)
from prelude.base.classes import empty  # NOQA (re-exported)  #16 (line in Coconut source)
from prelude.base.classes import alt  # NOQA (re-exported)  #16 (line in Coconut source)
from prelude.base.classes import optional  # NOQA (re-exported)  #16 (line in Coconut source)
from prelude.base.foldable import _push  #28 (line in Coconut source)
from prelude.base.foldable import _pushed  #28 (line in Coconut source)
from prelude.base.foldable import asum  #28 (line in Coconut source)
from prelude.base.types import Just  #29 (line in Coconut source)
from prelude.base.types import Left  #29 (line in Coconut source)
from prelude.base.types import Right  #29 (line in Coconut source)
from prelude.base.types import maybe  #29 (line in Coconut source)
from prelude.base.types import either  #29 (line in Coconut source)
from prelude.Control.Applicative import many  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Control.Applicative import some  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Control.Applicative import _accumulate  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Control.Monad import replicateM  #31 (line in Coconut source)
from prelude.Control.Monad.Extra import loopM  #32 (line in Coconut source)


def _cons(x: T.Any, xs: T.List[T.Any]) -> T.List[T.Any]:  #35 (line in Coconut source)
    return [x,] + xs  #35 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cons)  #35 (line in Coconut source)


@_coconut_tco  #38 (line in Coconut source)
def _until(end: T.Any, p: T.Any) -> T.Any:  #38 (line in Coconut source)
    """Runs p until end succeeds, giving the results of p, and then end's result."""  #39 (line in Coconut source)
    @_coconut_tco  #40 (line in Coconut source)
    def _coconut_where_step_0(acc):  #40 (line in Coconut source)
        return _coconut_tail_call_of((bind))(optional(end), _coconut_lambda_partial(maybe,  #41 (line in Coconut source)
            (fmap)(lambda x: Left(_push(acc, x)), p),  #42 (line in Coconut source)
            lambda done: pure(Right((_pushed(acc), done)))))  #43 (line in Coconut source)



    return _coconut_tail_call_of(loopM)(_coconut_where_step_0, ())  #40 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_until)  #38 (line in Coconut source)


@_coconut_tco  #47 (line in Coconut source)
def between(open: T.Any, close: T.Any, p: T.Any) -> T.Any:  #47 (line in Coconut source)
    """
    between :: Applicative m => m open -> m close -> m a -> m a
    """  #50 (line in Coconut source)
    return _coconut_tail_call_of((seqAl))((seqAr)(open, p), close)  #51 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(between)  #47 (line in Coconut source)


@_coconut_tco  #54 (line in Coconut source)
def choice(ps: _coconut.typing.Iterable[T.Any]) -> T.Any:  #54 (line in Coconut source)
    """
    choice :: (Foldable f, Alternative m) => f (m a) -> m a
    """  #57 (line in Coconut source)
    return _coconut_tail_call_of(asum)(ps)  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(choice)  #54 (line in Coconut source)


@_coconut_tco  #61 (line in Coconut source)
def option(x: T.Any, p: T.Any) -> T.Any:  #61 (line in Coconut source)
    """
    option :: Alternative m => a -> m a -> m a
    -- p, or x if it fails
    """  #65 (line in Coconut source)
    return _coconut_tail_call_of((alt))(p, pure(x))  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(option)  #61 (line in Coconut source)


@_coconut_tco  #69 (line in Coconut source)
def eitherP(p: T.Any, q: T.Any) -> T.Any:  #69 (line in Coconut source)
    """
    eitherP :: Alternative m => m a -> m b -> m (Either a b)
    """  #72 (line in Coconut source)
    return _coconut_tail_call_of((alt))(fmap(Left, p), fmap(Right, q))  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(eitherP)  #69 (line in Coconut source)


@_coconut_tco  #76 (line in Coconut source)
def count(n: int, p: T.Any) -> T.Any:  #76 (line in Coconut source)
    """
    count :: Monad m => Int -> m a -> m [a]
    -- p exactly n times
    """  #80 (line in Coconut source)
    return _coconut_tail_call_of(replicateM)(n, p)  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(count)  #76 (line in Coconut source)


@_coconut_tco  #84 (line in Coconut source)
def count_(least: int, most: int, p: T.Any) -> T.Any:  #84 (line in Coconut source)
    """
    count' :: MonadPlus m => Int -> Int -> m a -> m [a]
    -- p from least to most times
    """  #88 (line in Coconut source)
    @_coconut_tco  #89 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #89 (line in Coconut source)
    def _coconut_where_step_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  # pyright: ignore[reportRedeclaration]  #89 (line in Coconut source)
        if TYPE_CHECKING:  #90 (line in Coconut source)
            _coconut_match_set_name_n = _coconut_sentinel  #90 (line in Coconut source)
            _coconut_match_set_name_acc = _coconut_sentinel  #90 (line in Coconut source)
            n = _coconut_sentinel  #90 (line in Coconut source)
            acc = _coconut_sentinel  #90 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #91 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #90 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #90 (line in Coconut source)
            raise _coconut_FunctionMatchError('def step((n, acc))', _coconut_match_args, _coconut_match_kwargs)  #90 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_args[0]  #90 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #90 (line in Coconut source)
            raise _coconut_FunctionMatchError('def step((n, acc))', _coconut_match_args, _coconut_match_kwargs)  #90 (line in Coconut source)
        _coconut_match_set_name_n = _coconut_match_temp_0[0]  #90 (line in Coconut source)
        _coconut_match_set_name_acc = _coconut_match_temp_0[1]  #90 (line in Coconut source)
        if _coconut_match_kwargs:  #90 (line in Coconut source)
            raise _coconut_FunctionMatchError('def step((n, acc))', _coconut_match_args, _coconut_match_kwargs)  #90 (line in Coconut source)
        n = _coconut_match_set_name_n  #90 (line in Coconut source)
        acc = _coconut_match_set_name_acc  #90 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #90 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def step((n, acc))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #90 (line in Coconut source)

        if n >= most or least > most:  #91 (line in Coconut source)
            return _coconut_tail_call_of(pure)(Right(_pushed(acc)))  #91 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(_coconut_base_compose(_coconut_partial(_accumulate, acc), (_coconut_lambda_partial(either, lambda xs: Left((n + 1, xs)), Right), 0, False)),  #93 (line in Coconut source)
            ((fmap)(Just, p) if n < least else optional(p)))  #92 (line in Coconut source)


    if TYPE_CHECKING:  #90 (line in Coconut source)
        @_coconut_match_signature(_coconut_where_step_1)  # type: ignore  #90 (line in Coconut source)
        def _coconut_where_step_1(_coconut_match_arg_0: _coconut.typing.Any, /): ...  #90 (line in Coconut source)


    return _coconut_tail_call_of(loopM)(_coconut_where_step_1, (0, ()))  #89 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(count_)  #84 (line in Coconut source)


@_coconut_tco  #97 (line in Coconut source)
def sepBy1(p: T.Any, sep: T.Any) -> T.Any:  #97 (line in Coconut source)
    """
    sepBy1 :: MonadPlus m => m a -> m sep -> m [a]
    -- one or more p, separated by sep
    """  #101 (line in Coconut source)
    return _coconut_tail_call_of(liftA2)(_cons, p, many((seqAr)(sep, p)))  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sepBy1)  #97 (line in Coconut source)


@_coconut_tco  #105 (line in Coconut source)
def sepBy(p: T.Any, sep: T.Any) -> T.Any:  #105 (line in Coconut source)
    """
    sepBy :: MonadPlus m => m a -> m sep -> m [a]
    -- zero or more p, separated by sep
    """  #109 (line in Coconut source)
    return _coconut_tail_call_of((alt))(sepBy1(p, sep), pure([]))  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sepBy)  #105 (line in Coconut source)


@_coconut_tco  #113 (line in Coconut source)
def endBy(p: T.Any, sep: T.Any) -> T.Any:  #113 (line in Coconut source)
    """
    endBy :: MonadPlus m => m a -> m sep -> m [a]
    -- zero or more p, each followed by sep
    """  #117 (line in Coconut source)
    return _coconut_tail_call_of(many)((seqAl)(p, sep))  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(endBy)  #113 (line in Coconut source)


@_coconut_tco  #121 (line in Coconut source)
def endBy1(p: T.Any, sep: T.Any) -> T.Any:  #121 (line in Coconut source)
    """
    endBy1 :: MonadPlus m => m a -> m sep -> m [a]
    -- one or more p, each followed by sep
    """  #125 (line in Coconut source)
    return _coconut_tail_call_of(some)((seqAl)(p, sep))  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(endBy1)  #121 (line in Coconut source)


@_coconut_tco  #129 (line in Coconut source)
def sepEndBy1(p: T.Any, sep: T.Any) -> T.Any:  #129 (line in Coconut source)
    """
    sepEndBy1 :: MonadPlus m => m a -> m sep -> m [a]
    -- one or more p, separated by sep, and optionally ending with it
    """  #133 (line in Coconut source)
    return _coconut_tail_call_of((bind))(p, (lambda x: (bind)(option(False, (fmap)(const(True), sep)),  #134 (line in Coconut source)
        (lambda more: (fmap)(_coconut_partial(_cons, x), sepEndBy(p, sep)) if more else pure([x,])))))  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sepEndBy1)  #129 (line in Coconut source)


@_coconut_tco  #139 (line in Coconut source)
def sepEndBy(p: T.Any, sep: T.Any) -> T.Any:  #139 (line in Coconut source)
    """
    sepEndBy :: MonadPlus m => m a -> m sep -> m [a]
    -- zero or more p, separated by sep, and optionally ending with it
    """  #143 (line in Coconut source)
    @_coconut_tco  #144 (line in Coconut source)
    def _coconut_where_step_2(acc):  #144 (line in Coconut source)
        return _coconut_tail_call_of((bind))(optional(p),  #145 (line in Coconut source)
            (lambda result: _coconut_where_after_0(acc, result.x) if result else pure(Right(_pushed(acc)))))  #146 (line in Coconut source)


    @_coconut_tco  #149 (line in Coconut source)
    def _coconut_where_after_0(xs, x):  #149 (line in Coconut source)
        _coconut_where_new_0 = _push(xs, x)  #152 (line in Coconut source)


        return _coconut_tail_call_of((fmap))(  #149 (line in Coconut source)
            lambda more: Left(_coconut_where_new_0) if more else Right(_pushed(_coconut_where_new_0)),  #150 (line in Coconut source)
            optional(sep))  #149 (line in Coconut source)


    return _coconut_tail_call_of(loopM)(_coconut_where_step_2, ())  #144 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(sepEndBy)  #139 (line in Coconut source)


@_coconut_tco  #155 (line in Coconut source)
def manyTill_(p: T.Any, end: T.Any) -> T.Any:  #155 (line in Coconut source)
    """
    manyTill_ :: MonadPlus m => m a -> m end -> m ([a], end)
    -- p until end succeeds, with end's result
    """  #159 (line in Coconut source)
    return _coconut_tail_call_of(_until)(end, p)  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(manyTill_)  #155 (line in Coconut source)


@_coconut_tco  #163 (line in Coconut source)
def manyTill(p: T.Any, end: T.Any) -> T.Any:  #163 (line in Coconut source)
    """
    manyTill :: MonadPlus m => m a -> m end -> m [a]
    -- p until end succeeds
    """  #167 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_coconut.operator.itemgetter((0)), manyTill_(p, end))  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(manyTill)  #163 (line in Coconut source)


@_coconut_tco  #171 (line in Coconut source)
def someTill(p: T.Any, end: T.Any) -> T.Any:  #171 (line in Coconut source)
    """
    someTill :: MonadPlus m => m a -> m end -> m [a]
    -- like manyTill, but p has to succeed at least once
    """  #175 (line in Coconut source)
    return _coconut_tail_call_of(liftA2)(_cons, p, manyTill(p, end))  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(someTill)  #171 (line in Coconut source)


@_coconut_tco  #179 (line in Coconut source)
def someTill_(p: T.Any, end: T.Any) -> T.Any:  #179 (line in Coconut source)
    """
    someTill_ :: MonadPlus m => m a -> m end -> m ([a], end)
    """  #182 (line in Coconut source)
    if TYPE_CHECKING:  #183 (line in Coconut source)
        _coconut_lambda_0 = (lambda x, _coconut_lambda_arg_1: ([(([x,] + xs, done)) for [xs, done] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0]))  #183 (line in Coconut source)
    else:  #183 (line in Coconut source)
        @_coconut_match_params('2 x, _coconut_match_arg_1')  #183 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #183 (line in Coconut source)
            if TYPE_CHECKING:  #183 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #183 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #183 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_sentinel  #183 (line in Coconut source)
                x = _coconut_sentinel  #183 (line in Coconut source)
                xs = _coconut_sentinel  #183 (line in Coconut source)
                done = _coconut_sentinel  #183 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #183 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #183 (line in Coconut source)
            if not (_coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs)):  #183 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (x, (xs, done))', _coconut_match_args, _coconut_match_kwargs)  #183 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_args[0]  #183 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_args[1]  #183 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 2)):  #183 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (x, (xs, done))', _coconut_match_args, _coconut_match_kwargs)  #183 (line in Coconut source)
            _coconut_match_set_name_xs = _coconut_match_temp_1[0]  #183 (line in Coconut source)
            _coconut_match_set_name_done = _coconut_match_temp_1[1]  #183 (line in Coconut source)
            if _coconut_match_kwargs:  #183 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (x, (xs, done))', _coconut_match_args, _coconut_match_kwargs)  #183 (line in Coconut source)
            x = _coconut_match_set_name_x  #183 (line in Coconut source)
            xs = _coconut_match_set_name_xs  #183 (line in Coconut source)
            done = _coconut_match_set_name_done  #183 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #183 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def (x, (xs, done))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #183 (line in Coconut source)
            return ([x,] + xs, done)  #183 (line in Coconut source)

    return _coconut_tail_call_of(liftA2)((((lambda x, _coconut_lambda_arg_1: ([(([x,] + xs, done)) for [xs, done] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), p, manyTill_(p, end))  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(someTill_)  #179 (line in Coconut source)


@_coconut_tco  #186 (line in Coconut source)
def skipMany(p: T.Any) -> T.Any:  #186 (line in Coconut source)
    """
    skipMany :: MonadPlus m => m a -> m ()
    """  #189 (line in Coconut source)
    return _coconut_tail_call_of(void)(many(p))  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(skipMany)  #186 (line in Coconut source)


@_coconut_tco  #193 (line in Coconut source)
def skipSome(p: T.Any) -> T.Any:  #193 (line in Coconut source)
    """
    skipSome :: MonadPlus m => m a -> m ()
    """  #196 (line in Coconut source)
    return _coconut_tail_call_of((seqAr))(p, skipMany(p))  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(skipSome)  #193 (line in Coconut source)


@_coconut_tco  #200 (line in Coconut source)
def skipCount(n: int, p: T.Any) -> T.Any:  #200 (line in Coconut source)
    """
    skipCount :: Monad m => Int -> m a -> m ()
    """  #203 (line in Coconut source)
    return _coconut_tail_call_of(void)(count(n, p))  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(skipCount)  #200 (line in Coconut source)


@_coconut_tco  #207 (line in Coconut source)
def skipManyTill(p: T.Any, end: T.Any) -> T.Any:  #207 (line in Coconut source)
    """
    skipManyTill :: MonadPlus m => m a -> m end -> m end
    -- p until end succeeds, giving end's result
    """  #211 (line in Coconut source)
    return _coconut_tail_call_of(loopM)(  #212 (line in Coconut source)
        lambda _: (bind)(optional(end), _coconut_partial(maybe, (fmap)(const(Left(())), p), _coconut_base_compose(Right, (pure, 0, False)))), ())  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(skipManyTill)  #207 (line in Coconut source)


@_coconut_tco  #217 (line in Coconut source)
def skipSomeTill(p: T.Any, end: T.Any) -> T.Any:  #217 (line in Coconut source)
    """
    skipSomeTill :: MonadPlus m => m a -> m end -> m end
    """  #220 (line in Coconut source)
    return _coconut_tail_call_of((seqAr))(p, skipManyTill(p, end))  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(skipSomeTill)  #217 (line in Coconut source)


__all__ = [  #224 (line in Coconut source)
    "many",  #225 (line in Coconut source)
    "some",  #226 (line in Coconut source)
    "optional",  #227 (line in Coconut source)
    "empty",  #228 (line in Coconut source)
    "count_",  #229 (line in Coconut source)
    "between",  #230 (line in Coconut source)
    "choice",  #231 (line in Coconut source)
    "option",  #232 (line in Coconut source)
    "eitherP",  #233 (line in Coconut source)
    "count",  #234 (line in Coconut source)
    "sepBy1",  #235 (line in Coconut source)
    "sepBy",  #236 (line in Coconut source)
    "endBy",  #237 (line in Coconut source)
    "endBy1",  #238 (line in Coconut source)
    "sepEndBy1",  #239 (line in Coconut source)
    "sepEndBy",  #240 (line in Coconut source)
    "manyTill_",  #241 (line in Coconut source)
    "manyTill",  #242 (line in Coconut source)
    "someTill",  #243 (line in Coconut source)
    "someTill_",  #244 (line in Coconut source)
    "skipMany",  #245 (line in Coconut source)
    "skipSome",  #246 (line in Coconut source)
    "skipCount",  #247 (line in Coconut source)
    "skipManyTill",  #248 (line in Coconut source)
    "skipSomeTill"]  #249 (line in Coconut source)
