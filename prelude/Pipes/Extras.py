#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa7548248

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/Pipes/Extras.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Pipes.Extras (the pipes-extras package): pipes for a part of what goes by, and
ones from Control.Foldl's folds.

    runEffect(each([Left(1), Right("a")]) >-> left(P.map((. + 1))) >-> P.print)
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #8 (line in Coconut source)

from prelude.base.classes import bind  #10 (line in Coconut source)
from prelude.base.classes import liftIO  #10 (line in Coconut source)
from prelude.base.classes import pure  #10 (line in Coconut source)
from prelude.base.classes import seqM  #10 (line in Coconut source)
from prelude.base.io import IO  #11 (line in Coconut source)
from prelude.base.io import getLine  #11 (line in Coconut source)
from prelude.base.io import putStr  #11 (line in Coconut source)
from prelude.base.io import putStrLn  #11 (line in Coconut source)
from prelude.base.show import show as _show  #12 (line in Coconut source)
from prelude.base.types import Either  #13 (line in Coconut source)
from prelude.base.types import Right  #13 (line in Coconut source)
from prelude.Control.Concurrent import threadDelay  #14 (line in Coconut source)
from prelude.Control.Foldl import Fold  #15 (line in Coconut source)
from prelude.Control.Foldl import FoldM  #15 (line in Coconut source)
from prelude.Control.Foldl import impurely  #15 (line in Coconut source)
from prelude.Control.Foldl import purely  #15 (line in Coconut source)
from prelude.Control.Lens.Prism import Prism  #16 (line in Coconut source)
from prelude.Control.Lens.Prism import _Left  #16 (line in Coconut source)
from prelude.Control.Lens.Prism import _Right  #16 (line in Coconut source)
from prelude.Control.Lens.Prism import withPrism  #16 (line in Coconut source)
from prelude.Control.Lens.Setter import Setter  #17 (line in Coconut source)
from prelude.Control.Lens.Setter import sets  #17 (line in Coconut source)
from prelude.Pipes import Awaited  #18 (line in Coconut source)
from prelude.Pipes import Finished  #18 (line in Coconut source)
from prelude.Pipes import Pipe  #18 (line in Coconut source)
from prelude.Pipes import Producer  #18 (line in Coconut source)
from prelude.Pipes import Proxy  #18 (line in Coconut source)
from prelude.Pipes import Stepped  #18 (line in Coconut source)
from prelude.Pipes import Yielded  #18 (line in Coconut source)
from prelude.Pipes import await_  #18 (line in Coconut source)
from prelude.Pipes import cat  #18 (line in Coconut source)
from prelude.Pipes import connect  #18 (line in Coconut source)
from prelude.Pipes import feed  #18 (line in Coconut source)
from prelude.Pipes import for_  #18 (line in Coconut source)
from prelude.Pipes import request  #18 (line in Coconut source)
from prelude.Pipes import respond  #18 (line in Coconut source)
from prelude.Pipes import runEffect  #18 (line in Coconut source)
from prelude.Pipes import step  #18 (line in Coconut source)
from prelude.Pipes import yield_  #18 (line in Coconut source)
from prelude.Pipes import _Action  #18 (line in Coconut source)
from prelude.Pipes import _Return  #18 (line in Coconut source)
import prelude.Pipes.Prelude as P  #22 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #25 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #25 (line in Coconut source)

@_coconut_tco  #28 (line in Coconut source)
def arr(func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> Pipe[_coconut_typevar_A_0, _coconut_typevar_B_0, T.Never]:  #25 (line in Coconut source)
    """
    arr :: Monad m => (a -> b) -> Pipe a b m r
    """  #28 (line in Coconut source)
    return _coconut_tail_call_of(P.map)(func)  #29 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arr)  #25 (line in Coconut source)


@_coconut_tco  #32 (line in Coconut source)
def select(  #32 (line in Coconut source)
    inject: _coconut.typing.Callable[[T.Any], T.Any],  #33 (line in Coconut source)
    project: _coconut.typing.Callable[[T.Any], Either[T.Any, T.Any]],  #34 (line in Coconut source)
    pipe: Pipe[T.Any, T.Any, T.Any]  #35 (line in Coconut source)
    ) -> Pipe[T.Any, T.Any, T.Any]:  #36 (line in Coconut source)
    """
    select :: Monad m => (b -> t) -> (s -> Either t a) -> Pipe a b m r -> Pipe s t m r
    -- a pipe for what project gives a Right of. The Lefts go past it
    """  #40 (line in Coconut source)
    return _coconut_tail_call_of(feed)(_wanted(project), for_(pipe, _coconut_base_compose(inject, (yield_, 0, False))))  #41 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(select)  #32 (line in Coconut source)


@_coconut_tco  #44 (line in Coconut source)
def _wanted(project: _coconut.typing.Callable[[T.Any], Either[T.Any, T.Any]]) -> Pipe[T.Any, T.Any, T.Any]:  #44 (line in Coconut source)
    """The next value that project gives a Right of, yielding the Lefts."""  #45 (line in Coconut source)
    return _coconut_tail_call_of((bind))(await_, (_coconut_base_compose(project, ((lambda found: (  #46 (line in Coconut source)
        _Return(found.x) if (isinstance)(found, Right) else  #47 (line in Coconut source)
        (bind)(yield_(found.x), (lambda _: _wanted(project))))), 0, False))))  #48 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wanted)  #44 (line in Coconut source)


@_coconut_tco  #52 (line in Coconut source)
def select_(prism: Prism, pipe: Pipe[T.Any, T.Any, T.Any]) -> Pipe[T.Any, T.Any, T.Any]:  #52 (line in Coconut source)
    """
    select' :: Monad m => Prism s t a b -> Pipe a b m r -> Pipe s t m r
    """  #55 (line in Coconut source)
    return _coconut_tail_call_of(withPrism)(prism, _coconut_complex_partial(select, {2: pipe}, 3, ()))  #56 (line in Coconut source)


#: left :: Monad m => Pipe a b m r -> Pipe (Either a x) (Either b x) m r
if not TYPE_CHECKING: _coconut_lazy_annotate_def(select_)  #52 (line in Coconut source)


left: _coconut.typing.Callable[[Pipe[T.Any, T.Any, T.Any]], Pipe[T.Any, T.Any, T.Any]] = _coconut_partial(select_, _Left)  #60 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #60 (line in Coconut source)

#: right :: Monad m => Pipe a b m r -> Pipe (Either x a) (Either x b) m r
right: _coconut.typing.Callable[[Pipe[T.Any, T.Any, T.Any]], Pipe[T.Any, T.Any, T.Any]] = _coconut_partial(select_, _Right)  #63 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #63 (line in Coconut source)


@_coconut_tco  #66 (line in Coconut source)
def splitPipes(  #66 (line in Coconut source)
    one: Pipe[T.Any, T.Any, T.Any],  #67 (line in Coconut source)
    other: Pipe[T.Any, T.Any, T.Any]  #68 (line in Coconut source)
    ) -> Pipe[T.Any, T.Any, T.Any]:  #69 (line in Coconut source)
    """
    (+++) :: Monad m => Pipe a b m r -> Pipe c d m r -> Pipe (Either a c) (Either b d) m r
    -- one for the Lefts, and one for the Rights
    """  #73 (line in Coconut source)
    return _coconut_tail_call_of(connect)(left(one), right(other))  #74 (line in Coconut source)


#: input :: Monad m => Setter (Proxy x' b y' y m r) (Proxy x' a y' y m r) a b
#: -- changes what a pipe is given
if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitPipes)  #66 (line in Coconut source)


input: Setter = sets(lambda func, p: feed(await_.__fmap__(func), p))  #79 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #79 (line in Coconut source)

#: output :: Monad m => Setter (Proxy x' x y' a m r) (Proxy x' x y' b m r) a b
#: -- changes what a pipe yields
output: Setter = sets(lambda func, p: for_(p, _coconut_base_compose(func, (respond, 0, False))))  #83 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #83 (line in Coconut source)


@_coconut_tco  #86 (line in Coconut source)
def _allowed(x: T.Any) -> IO[bool]:  #86 (line in Coconut source)
    return _coconut_tail_call_of((bind))((seqM)(putStrLn(f"Allow <{_show(x)}> [Y/n]?"), getLine), (lambda answer: (  #87 (line in Coconut source)
        pure(answer.lower() in ("", "y", "yes"))  #88 (line in Coconut source)
        if answer.lower() in ("", "y", "yes", "n", "no")  #89 (line in Coconut source)
        else (seqM)(putStrLn("Please enter (y)es or (n)o."), _allowed(x)))))  #90 (line in Coconut source)


#: check :: Show a => Pipe a a IO r
#: -- asks whether to let each value through
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_allowed)  #86 (line in Coconut source)


check: Pipe[T.Any, T.Any, T.Never] = P.filterM(_coconut_base_compose(_allowed, (liftIO, 0, False)))  #96 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #96 (line in Coconut source)


@_coconut_tco  #99 (line in Coconut source)
def delay(seconds: float) -> Pipe[T.Any, T.Any, T.Never]:  #99 (line in Coconut source)
    """
    delay :: Double -> Pipe a a IO r
    -- waits after each value
    """  #103 (line in Coconut source)
    return _coconut_tail_call_of(for_)(cat, lambda x: (bind)(yield_(x),  #104 (line in Coconut source)
        (lambda _: _Action(liftIO(threadDelay(int(seconds * 1000000)))))))  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delay)  #99 (line in Coconut source)


@_coconut_tco  #109 (line in Coconut source)
def _progress(n: int) -> Pipe[T.Any, T.Any, T.Never]:  #109 (line in Coconut source)
    _coconut_where_shown_0 = "{0} {1}".format(('|/-\\'[n % 4]), (n))  #113 (line in Coconut source)


    #: progress :: Pipe a a IO r
    #: -- shows how many values have gone by
    return _coconut_tail_call_of((bind))((bind)((bind)((seqM)(_Action(liftIO(putStr(_coconut_where_shown_0))), await_), yield_),  #110 (line in Coconut source)
        (lambda _: _Action(liftIO(putStr("\b" * len(_coconut_where_shown_0)))))),  #111 (line in Coconut source)
        (lambda _: _progress(n + 1)))  #112 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_progress)  #109 (line in Coconut source)


progress: Pipe[T.Any, T.Any, T.Never] = _progress(0)  #118 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #118 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #121 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #121 (line in Coconut source)

@_coconut_tco  #124 (line in Coconut source)
def fold(f: Fold[_coconut_typevar_A_1, _coconut_typevar_B_1], p: Producer[_coconut_typevar_A_1, T.Any]) -> T.Any:  #121 (line in Coconut source)
    """
    fold :: Monad m => Fold a b -> Producer a m () -> m b
    """  #124 (line in Coconut source)
    return _coconut_tail_call_of(purely)(lambda func, begin, done: P.fold(func, begin, done, p), f)  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fold)  #121 (line in Coconut source)


@_coconut_tco  #128 (line in Coconut source)
def foldM(f: FoldM[T.Any, T.Any], p: Producer[T.Any, T.Any]) -> T.Any:  #128 (line in Coconut source)
    """
    foldM :: Monad m => FoldM m a b -> Producer a m () -> m b
    """  #131 (line in Coconut source)
    return _coconut_tail_call_of(impurely)(lambda func, begin, done: P.foldM(func, begin, done, p), f)  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldM)  #128 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #135 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #135 (line in Coconut source)

@_coconut_tco  #138 (line in Coconut source)
def scan(f: Fold[_coconut_typevar_A_2, _coconut_typevar_B_2]) -> Pipe[_coconut_typevar_A_2, _coconut_typevar_B_2, T.Never]:  #135 (line in Coconut source)
    """
    scan :: Monad m => Fold a b -> Pipe a b m r
    """  #138 (line in Coconut source)
    return _coconut_tail_call_of(purely)(P.scan, f)  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scan)  #135 (line in Coconut source)


@_coconut_tco  #142 (line in Coconut source)
def scanM(f: FoldM[T.Any, T.Any]) -> Pipe[T.Any, T.Any, T.Never]:  #142 (line in Coconut source)
    """
    scanM :: Monad m => FoldM m a b -> Pipe a b m r
    """  #145 (line in Coconut source)
    return _coconut_tail_call_of(impurely)(P.scanM, f)  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanM)  #142 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #149 (line in Coconut source)

@_coconut_tco  #153 (line in Coconut source)
def scan1i(func: _coconut.typing.Callable[[_coconut_typevar_A_3, _coconut_typevar_A_3], _coconut_typevar_A_3]) -> Pipe[_coconut_typevar_A_3, _coconut_typevar_A_3, T.Never]:  #149 (line in Coconut source)
    """
    scan1i :: Monad m => (a -> a -> a) -> Pipe a a m r
    -- begins with the first value
    """  #153 (line in Coconut source)
    return _coconut_tail_call_of(scan1)(func, ident, ident)  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scan1i)  #149 (line in Coconut source)


@_coconut_tco  #157 (line in Coconut source)
def scan1iM(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any]) -> Pipe[T.Any, T.Any, T.Never]:  #157 (line in Coconut source)
    """
    scan1iM :: Monad m => (a -> a -> m a) -> Pipe a a m r
    """  #160 (line in Coconut source)
    return _coconut_tail_call_of(scan1M)(func, pure, pure)  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scan1iM)  #157 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #164 (line in Coconut source)
_coconut_typevar_X_0 = _coconut.typing.TypeVar("_coconut_typevar_X_0", infer_variance=True)  #164 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #164 (line in Coconut source)

@_coconut_tco  #171 (line in Coconut source)
def scan1(  #164 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_X_0, _coconut_typevar_A_4], _coconut_typevar_X_0],  #165 (line in Coconut source)
    begin: _coconut.typing.Callable[[_coconut_typevar_A_4], _coconut_typevar_X_0],  #166 (line in Coconut source)
    done: _coconut.typing.Callable[[_coconut_typevar_X_0], _coconut_typevar_B_3]  #167 (line in Coconut source)
    ) -> Pipe[_coconut_typevar_A_4, _coconut_typevar_B_3, T.Never]:  #168 (line in Coconut source)
    """
    scan1 :: Monad m => (x -> a -> x) -> (a -> x) -> (x -> b) -> Pipe a b m r
    """  #171 (line in Coconut source)
    return _coconut_tail_call_of((bind))(T.cast(T.Any, await_), (lambda x: P.scan(func, begin(x), done)))  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scan1)  #164 (line in Coconut source)


@_coconut_tco  #175 (line in Coconut source)
def scan1M(  #175 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #176 (line in Coconut source)
    begin: _coconut.typing.Callable[[T.Any], T.Any],  #177 (line in Coconut source)
    done: _coconut.typing.Callable[[T.Any], T.Any]  #178 (line in Coconut source)
    ) -> Pipe[T.Any, T.Any, T.Never]:  #179 (line in Coconut source)
    """
    scan1M :: Monad m => (x -> a -> m x) -> (a -> m x) -> (x -> m b) -> Pipe a b m r
    """  #182 (line in Coconut source)
    return _coconut_tail_call_of((bind))(await_, (lambda x: P.scanM(func, begin(x), done)))  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scan1M)  #175 (line in Coconut source)


@_coconut_tco  #186 (line in Coconut source)
def toProxy(  #186 (line in Coconut source)
    use:  #187 (line in Coconut source)
        _coconut.typing.Callable[[_coconut.typing.Callable[[T.Any, _coconut.typing.Callable[[T.Any], T.Any]], T.Any],  #188 (line in Coconut source)
        _coconut.typing.Callable[[T.Any, _coconut.typing.Callable[[T.Any], T.Any]], T.Any]],  #189 (line in Coconut source)
    Proxy[T.Any, T.Any, T.Any]]  #190 (line in Coconut source)
    ) -> Proxy[T.Any, T.Any, T.Any]:  #191 (line in Coconut source)
    """
    toProxy :: Monad n => (forall m. Monad m => (a' -> (a -> m r) -> m r) -> (b -> (b' -> m r) -> m r) -> m r) -> Proxy a' a b' b n r
    -- a proxy from its use of a function for requests and one for responses,
    --  which take what to go on with
    """  #196 (line in Coconut source)
    return _coconut_tail_call_of(use)(lambda x, go_on: (bind)(request(x), go_on), lambda x, go_on: (bind)(respond(x), go_on))  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toProxy)  #186 (line in Coconut source)


@_coconut_tco  #200 (line in Coconut source)
def fromProxy(  #200 (line in Coconut source)
    p: Proxy[T.Any, T.Any, T.Any],  #201 (line in Coconut source)
    on_request: _coconut.typing.Callable[[T.Any, _coconut.typing.Callable[[T.Any], T.Any]], T.Any],  #202 (line in Coconut source)
    on_respond: _coconut.typing.Callable[[T.Any, _coconut.typing.Callable[[T.Any], T.Any]], T.Any]  #203 (line in Coconut source)
    ) -> T.Any:  #204 (line in Coconut source)
    """
    fromProxy :: Monad m => Proxy a' a b' b m r -> (a' -> (a -> m r) -> m r) -> (b -> (b' -> m r) -> m r) -> m r
    """  #207 (line in Coconut source)
    return _coconut_tail_call_of((bind))(runEffect(step(p)), _coconut_partial(_use_step, on_request, on_respond))  #208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromProxy)  #200 (line in Coconut source)


if TYPE_CHECKING:  #211 (line in Coconut source)
    @_coconut_tco  #211 (line in Coconut source)
    def _use_step(on_request: _coconut.typing.Callable[[T.Any, _coconut.typing.Callable[[T.Any], T.Any]], T.Any], on_respond: _coconut.typing.Callable[[T.Any, _coconut.typing.Callable[[T.Any], T.Any]], T.Any], stepped: Stepped[T.Any, T.Any, T.Any]) -> T.Any:  #211 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #211 (line in Coconut source)
            if _coconut.isinstance(stepped, _coconut.unhandled_data_type(Finished, 1)[0] or Finished) or _coconut.isinstance(stepped, _coconut.unhandled_data_type(Awaited, 2)[0] or Awaited) or _coconut.isinstance(stepped, _coconut.unhandled_data_type(Yielded, 2)[0] or Yielded):  #211 (line in Coconut source)
                pass  #211 (line in Coconut source)
            else:  #211 (line in Coconut source)
                _coconut.match_must_be_total(stepped)  #211 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Finished, 'Finished', 1)  # type: _coconut_matched_fields  #217 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Awaited, 'Awaited', 2)  # type: _coconut_matched_fields  #218 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Yielded, 'Yielded', 2)  # type: _coconut_matched_fields  #220 (line in Coconut source)
        if _coconut.isinstance(stepped, Finished):  #217 (line in Coconut source)
            r = _coconut.data_fields_tuple(_coconut.fields_of(Finished)(stepped))[0]  #217 (line in Coconut source)
            return pure(r)  #217 (line in Coconut source)
        if _coconut.isinstance(stepped, Awaited):  #218 (line in Coconut source)
            _coconut_case_x_0 = _coconut.data_fields_tuple(_coconut.fields_of(Awaited)(stepped))[0]  #218 (line in Coconut source)
            _coconut_case_resume_0 = _coconut.data_fields_tuple(_coconut.fields_of(Awaited)(stepped))[1]  #218 (line in Coconut source)
            return on_request(_coconut_case_x_0, lambda y: fromProxy(_coconut_case_resume_0(y), on_request, on_respond))  #219 (line in Coconut source)
        if _coconut.isinstance(stepped, Yielded):  #220 (line in Coconut source)
            _coconut_case_x_1 = _coconut.data_fields_tuple(_coconut.fields_of(Yielded)(stepped))[0]  #220 (line in Coconut source)
            _coconut_case_resume_1 = _coconut.data_fields_tuple(_coconut.fields_of(Yielded)(stepped))[1]  #220 (line in Coconut source)
            return on_respond(_coconut_case_x_1, lambda y: fromProxy(_coconut_case_resume_1(y), on_request, on_respond))  #221 (line in Coconut source)


        raise _coconut.NotImplementedError  #211 (line in Coconut source)
else:  #211 (line in Coconut source)
    @_coconut_tco  #211 (line in Coconut source)
    @_coconut_match_params('3 on_request, on_respond, stepped', {"on_request": '_coconut.typing.Callable[[T.Any, _coconut.typing.Callable[[T.Any], T.Any]], T.Any]', "on_respond": '_coconut.typing.Callable[[T.Any, _coconut.typing.Callable[[T.Any], T.Any]], T.Any]', "stepped": 'Stepped[T.Any, T.Any, T.Any]', "return": 'T.Any'})  #211 (line in Coconut source)
    def _use_step(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #211 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #211 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #211 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #211 (line in Coconut source)
        if not _coconut_match_check_0:  #217 (line in Coconut source)
            if _coconut_match_args_len == 3:  #217 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[2]  #217 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Finished if TYPE_CHECKING or _coconut_type(Finished) is _coconut_type else _coconut_checkable(Finished)):  #217 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Finished, 'Finished', 1)  # type: _coconut_matched_fields  #217 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #217 (line in Coconut source)
                        _coconut_match_set_name_r = _coconut_match_temp_1[0]  #217 (line in Coconut source)
                        if not _coconut_match_kwargs:  #217 (line in Coconut source)
                            _coconut_match_check_0 = True  #217 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #217 (line in Coconut source)
                        _coconut_match_check_0 = None  #217 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Finished, 'Finished', 1, ())  #217 (line in Coconut source)
            if _coconut_match_check_0:  #217 (line in Coconut source)
                r = _coconut_match_set_name_r  #217 (line in Coconut source)

                return _coconut_tail_call_of(pure)(r)  #217 (line in Coconut source)

        if not _coconut_match_check_0:  #218 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("on_request" not in _coconut_match_kwargs) and ("on_respond" not in _coconut_match_kwargs):  #218 (line in Coconut source)
                _coconut_match_set_name_on_request = _coconut_match_args[0]  #218 (line in Coconut source)
                _coconut_match_set_name_on_respond = _coconut_match_args[1]  #218 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[2]  #218 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Awaited if TYPE_CHECKING or _coconut_type(Awaited) is _coconut_type else _coconut_checkable(Awaited)):  #218 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Awaited, 'Awaited', 2)  # type: _coconut_matched_fields  #218 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #218 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_3[0]  #218 (line in Coconut source)
                        _coconut_match_set_name_resume = _coconut_match_temp_3[1]  #218 (line in Coconut source)
                        if not _coconut_match_kwargs:  #218 (line in Coconut source)
                            _coconut_match_check_0 = True  #218 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #218 (line in Coconut source)
                        _coconut_match_check_0 = None  #218 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, Awaited, 'Awaited', 2, ())  #218 (line in Coconut source)
            if _coconut_match_check_0:  #218 (line in Coconut source)
                on_request = _coconut_match_set_name_on_request  #218 (line in Coconut source)
                on_respond = _coconut_match_set_name_on_respond  #218 (line in Coconut source)
                x = _coconut_match_set_name_x  #218 (line in Coconut source)
                resume = _coconut_match_set_name_resume  #218 (line in Coconut source)

                return _coconut_tail_call_of(on_request)(x, lambda y: fromProxy(resume(y), on_request, on_respond))  #219 (line in Coconut source)

        if not _coconut_match_check_0:  #220 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("on_request" not in _coconut_match_kwargs) and ("on_respond" not in _coconut_match_kwargs):  #220 (line in Coconut source)
                _coconut_match_set_name_on_request = _coconut_match_args[0]  #220 (line in Coconut source)
                _coconut_match_set_name_on_respond = _coconut_match_args[1]  #220 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[2]  #220 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Yielded if TYPE_CHECKING or _coconut_type(Yielded) is _coconut_type else _coconut_checkable(Yielded)):  #220 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Yielded, 'Yielded', 2)  # type: _coconut_matched_fields  #220 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #220 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_5[0]  #220 (line in Coconut source)
                        _coconut_match_set_name_resume = _coconut_match_temp_5[1]  #220 (line in Coconut source)
                        if not _coconut_match_kwargs:  #220 (line in Coconut source)
                            _coconut_match_check_0 = True  #220 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #220 (line in Coconut source)
                        _coconut_match_check_0 = None  #220 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_4, Yielded, 'Yielded', 2, ())  #220 (line in Coconut source)
            if _coconut_match_check_0:  #220 (line in Coconut source)
                on_request = _coconut_match_set_name_on_request  #220 (line in Coconut source)
                on_respond = _coconut_match_set_name_on_respond  #220 (line in Coconut source)
                x = _coconut_match_set_name_x  #220 (line in Coconut source)
                resume = _coconut_match_set_name_resume  #220 (line in Coconut source)

                return _coconut_tail_call_of(on_respond)(x, lambda y: fromProxy(resume(y), on_request, on_respond))  #221 (line in Coconut source)



        if not _coconut_match_check_0:  #211 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _use_step', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #211 (line in Coconut source)




__all__ = [  #224 (line in Coconut source)
    "arr",  #225 (line in Coconut source)
    "left",  #226 (line in Coconut source)
    "right",  #227 (line in Coconut source)
    "splitPipes",  #228 (line in Coconut source)
    "select",  #229 (line in Coconut source)
    "input",  #230 (line in Coconut source)
    "output",  #231 (line in Coconut source)
    "select_",  #232 (line in Coconut source)
    "check",  #233 (line in Coconut source)
    "delay",  #234 (line in Coconut source)
    "progress",  #235 (line in Coconut source)
    "fold",  #236 (line in Coconut source)
    "foldM",  #237 (line in Coconut source)
    "scan",  #238 (line in Coconut source)
    "scanM",  #239 (line in Coconut source)
    "scan1",  #240 (line in Coconut source)
    "scan1M",  #241 (line in Coconut source)
    "scan1i",  #242 (line in Coconut source)
    "scan1iM",  #243 (line in Coconut source)
    "toProxy",  #244 (line in Coconut source)
    "fromProxy"]  #245 (line in Coconut source)
