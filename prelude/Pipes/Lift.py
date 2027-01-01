#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x919fa955

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../prelude-source/Pipes/Lift.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Pipes.Lift: running a monad transformer that's inside of a proxy, leaving a
proxy over the monad inside of that, so that a stage of a pipeline can have
its own state (or environment, or errors) while the pipeline goes on:

    @do
    async def numbered() -> Pipe[T.Any, T.Any, T.Never]:
        x = await await_
        n = await lift(get)
        await lift(put(n + 1))
        await yield_((n, x))
        return numbered()

    runEffect(each("ab") >-> evalStateP(0, numbered()) >-> P.print)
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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

from prelude.base.classes import bind  #19 (line in Coconut source)
from prelude.base.classes import pure  #19 (line in Coconut source)
from prelude.base.classes import lift  #19 (line in Coconut source)
from prelude.base.classes import mempty  #19 (line in Coconut source)
from prelude.base.classes import mappend  #19 (line in Coconut source)
from prelude.base.types import Maybe  #20 (line in Coconut source)
from prelude.base.types import Just  #20 (line in Coconut source)
from prelude.base.types import Nothing  #20 (line in Coconut source)
from prelude.base.types import nothing  #20 (line in Coconut source)
from prelude.base.types import Either  #20 (line in Coconut source)
from prelude.base.types import Left  #20 (line in Coconut source)
from prelude.base.types import Right  #20 (line in Coconut source)
from prelude.Control.Monad.Except import catchError as _catchError  #21 (line in Coconut source)
from prelude.Control.Monad.Except import throwError  #21 (line in Coconut source)
from prelude.Control.Monad.Morph import hoist  #22 (line in Coconut source)
from prelude.Control.Monad.Reader.Class import ask  #23 (line in Coconut source)
from prelude.Control.Monad.State.Class import get  #24 (line in Coconut source)
from prelude.Control.Monad.State.Class import put  #24 (line in Coconut source)
from prelude.Control.Monad.Trans.Except import runExceptT  #25 (line in Coconut source)
from prelude.Control.Monad.Trans.Maybe import MaybeT  #26 (line in Coconut source)
from prelude.Control.Monad.Trans.Maybe import runMaybeT  #26 (line in Coconut source)
from prelude.Control.Monad.Trans.RWS import runRWST  #27 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import runReaderT  #28 (line in Coconut source)
from prelude.Control.Monad.Trans.State import runStateT  #29 (line in Coconut source)
from prelude.Control.Monad.Trans.Writer import runWriterT  #30 (line in Coconut source)
from prelude.Control.Monad.Writer.Class import tell  #31 (line in Coconut source)
from prelude.Pipes import Proxy  #32 (line in Coconut source)
from prelude.Pipes import asProxy  #32 (line in Coconut source)
from prelude.Pipes import through  #32 (line in Coconut source)
from prelude.Pipes import proceed  #32 (line in Coconut source)
from prelude.Pipes import _Return  #32 (line in Coconut source)
from prelude.Pipes import _Action  #32 (line in Coconut source)


if TYPE_CHECKING:  #35 (line in Coconut source)
    _P = _coconut.TypeAliasType("_P", 'Proxy[T.Any, T.Any, T.Any]')  # type: _coconut.typing.TypeAlias  #35 (line in Coconut source)
else:  #35 (line in Coconut source)
    _P = _coconut_type_alias('_P', 'Proxy[T.Any, T.Any, T.Any]', _coconut.globals())  #35 (line in Coconut source)



@_coconut_tco  #38 (line in Coconut source)
def _lifted(p: _P) -> _P:  #38 (line in Coconut source)
    """p, over a transformer of its monad."""  #39 (line in Coconut source)
    return _coconut_tail_call_of(hoist)(lift, asProxy(p))  #40 (line in Coconut source)


# StateT:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lifted)  #38 (line in Coconut source)


@_coconut_tco  #46 (line in Coconut source)
def runStateP(s: T.Any, p: _P) -> _P:  #46 (line in Coconut source)
    """
    runStateP :: Monad m => s -> Proxy a' a b' b (StateT s m) r -> Proxy a' a b' b m (r, s)
    """  #49 (line in Coconut source)
    if TYPE_CHECKING:  #50 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(proceed(lambda r: (r, s2), _coconut_partial(runStateP, s2), stepped)) for [stepped, s2] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #52 (line in Coconut source)
    else:  #50 (line in Coconut source)
        @_coconut_tco  #50 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #50 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #50 (line in Coconut source)
            if TYPE_CHECKING:  #50 (line in Coconut source)
                _coconut_match_set_name_stepped = _coconut.unmatched  #50 (line in Coconut source)
                _coconut_match_set_name_s2 = _coconut.unmatched  #50 (line in Coconut source)
                stepped = _coconut.unmatched  #52 (line in Coconut source)
                s2 = _coconut.unmatched  #52 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #52 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #50 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #50 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((stepped, s2))', _coconut_match_args, _coconut_match_kwargs)  #50 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #50 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #50 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((stepped, s2))', _coconut_match_args, _coconut_match_kwargs)  #50 (line in Coconut source)
            _coconut_match_set_name_stepped = _coconut_match_temp_0[0]  #50 (line in Coconut source)
            _coconut_match_set_name_s2 = _coconut_match_temp_0[1]  #50 (line in Coconut source)
            if _coconut_match_kwargs:  #50 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((stepped, s2))', _coconut_match_args, _coconut_match_kwargs)  #50 (line in Coconut source)
            stepped = _coconut_match_set_name_stepped  #50 (line in Coconut source)
            s2 = _coconut_match_set_name_s2  #50 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #50 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((stepped, s2))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #50 (line in Coconut source)
            return _coconut_tail_call_of(proceed)(lambda r: (r, s2), _coconut_partial(runStateP, s2), stepped)  #52 (line in Coconut source)

    return _coconut_tail_call_of(through)(_coconut_complex_partial(  #50 (line in Coconut source)
        runStateT, {1: s}, 2, ()),  #51 (line in Coconut source)
        (((lambda _coconut_lambda_arg_0: ([(proceed(lambda r: (r, s2), _coconut_partial(runStateP, s2), stepped)) for [stepped, s2] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)),  #52 (line in Coconut source)
        p)  #53 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runStateP)  #46 (line in Coconut source)


def evalStateP(s: T.Any, p: _P) -> _P:  #57 (line in Coconut source)
    """
    evalStateP :: Monad m => s -> Proxy a' a b' b (StateT s m) r -> Proxy a' a b' b m r
    """  #60 (line in Coconut source)
    return (fmap)(_coconut.operator.itemgetter((0)), runStateP(s, p))  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(evalStateP)  #57 (line in Coconut source)


def execStateP(s: T.Any, p: _P) -> _P:  #64 (line in Coconut source)
    """
    execStateP :: Monad m => s -> Proxy a' a b' b (StateT s m) r -> Proxy a' a b' b m s
    """  #67 (line in Coconut source)
    return (fmap)(_coconut.operator.itemgetter((1)), runStateP(s, p))  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(execStateP)  #64 (line in Coconut source)


@_coconut_tco  #71 (line in Coconut source)
def stateP(func: _coconut.typing.Callable[[T.Any], _P]) -> _P:  #71 (line in Coconut source)
    """
    stateP :: Monad m => (s -> Proxy a' a b' b m (r, s)) -> Proxy a' a b' b (StateT s m) r
    -- the opposite of runStateP
    """  #75 (line in Coconut source)
    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #76 (line in Coconut source)
        if TYPE_CHECKING:  #76 (line in Coconut source)
            s = _coconut.typing.cast(_coconut.typing.Any, None)  #76 (line in Coconut source)
        else:  #76 (line in Coconut source)
            try: s = _coconut_lambda_locals_0['s'] if 's' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #76 (line in Coconut source)
            except _coconut.NameError: pass  #76 (line in Coconut source)
        @_coconut_tco  #76 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #76 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #76 (line in Coconut source)
            if TYPE_CHECKING:  #76 (line in Coconut source)
                _coconut_match_set_name_r = _coconut.unmatched  #76 (line in Coconut source)
                _coconut_match_set_name_s2 = _coconut.unmatched  #76 (line in Coconut source)
                r = _coconut.unmatched  #78 (line in Coconut source)
                s2 = _coconut.unmatched  #78 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #78 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #76 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #76 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((r, s2))', _coconut_match_args, _coconut_match_kwargs)  #76 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_args[0]  #76 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 2)):  #76 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((r, s2))', _coconut_match_args, _coconut_match_kwargs)  #76 (line in Coconut source)
            _coconut_match_set_name_r = _coconut_match_temp_1[0]  #76 (line in Coconut source)
            _coconut_match_set_name_s2 = _coconut_match_temp_1[1]  #76 (line in Coconut source)
            if _coconut_match_kwargs:  #76 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((r, s2))', _coconut_match_args, _coconut_match_kwargs)  #76 (line in Coconut source)
            r = _coconut_match_set_name_r  #76 (line in Coconut source)
            s2 = _coconut_match_set_name_s2  #76 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #76 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((r, s2))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #76 (line in Coconut source)
            return _coconut_tail_call_of((bind))(_Action(put(s2)), const(_Return(r)))  #78 (line in Coconut source)

        return _coconut_lambda_1  #76 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_Action(get), (lambda s: (bind)(  #76 (line in Coconut source)
        _lifted(func(s)), (_coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: s, )))))))  #77 (line in Coconut source)


# ReaderT:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stateP)  #71 (line in Coconut source)


@_coconut_tco  #86 (line in Coconut source)
def runReaderP(env: T.Any, p: _P) -> _P:  #86 (line in Coconut source)
    """
    runReaderP :: Monad m => i -> Proxy a' a b' b (ReaderT i m) r -> Proxy a' a b' b m r
    """  #89 (line in Coconut source)
    return _coconut_tail_call_of(hoist)(_coconut_complex_partial(runReaderT, {1: env}, 2, ()), asProxy(p))  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runReaderP)  #86 (line in Coconut source)


@_coconut_tco  #93 (line in Coconut source)
def readerP(func: _coconut.typing.Callable[[T.Any], _P]) -> _P:  #93 (line in Coconut source)
    """
    readerP :: Monad m => (i -> Proxy a' a b' b m r) -> Proxy a' a b' b (ReaderT i m) r
    """  #96 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_Action(ask), (lambda env: _lifted(func(env))))  #97 (line in Coconut source)


# WriterT:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readerP)  #93 (line in Coconut source)


@_coconut_tco  #103 (line in Coconut source)
def _run_writer(told: T.Any, p: _P) -> _P:  #103 (line in Coconut source)
    if TYPE_CHECKING:  #104 (line in Coconut source)
        _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([(proceed(  #107 (line in Coconut source)
                    lambda r: (r, (mappend)(told, w)), _coconut_partial(_run_writer, (mappend)(told, w)), stepped)) for  #108 (line in Coconut source)
                [stepped, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #107 (line in Coconut source)
    else:  #104 (line in Coconut source)
        @_coconut_tco  #104 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #104 (line in Coconut source)
        def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #104 (line in Coconut source)
            if TYPE_CHECKING:  #104 (line in Coconut source)
                _coconut_match_set_name_stepped = _coconut.unmatched  #104 (line in Coconut source)
                _coconut_match_set_name_w = _coconut.unmatched  #104 (line in Coconut source)
                stepped = _coconut.unmatched  #104 (line in Coconut source)
                w = _coconut.unmatched  #104 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #107 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #104 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #104 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((stepped, w))', _coconut_match_args, _coconut_match_kwargs)  #104 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_args[0]  #104 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 2)):  #104 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((stepped, w))', _coconut_match_args, _coconut_match_kwargs)  #104 (line in Coconut source)
            _coconut_match_set_name_stepped = _coconut_match_temp_2[0]  #104 (line in Coconut source)
            _coconut_match_set_name_w = _coconut_match_temp_2[1]  #104 (line in Coconut source)
            if _coconut_match_kwargs:  #104 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((stepped, w))', _coconut_match_args, _coconut_match_kwargs)  #104 (line in Coconut source)
            stepped = _coconut_match_set_name_stepped  #104 (line in Coconut source)
            w = _coconut_match_set_name_w  #104 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #104 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((stepped, w))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #104 (line in Coconut source)
            return _coconut_tail_call_of(proceed)(  #107 (line in Coconut source)
                        lambda r: (r, (mappend)(told, w)), _coconut_partial(_run_writer, (mappend)(told, w)), stepped)  #108 (line in Coconut source)

    return _coconut_tail_call_of(through)(  #104 (line in Coconut source)
        runWriterT, (  #105 (line in Coconut source)
            ((lambda _coconut_lambda_arg_0: ([(proceed(  #107 (line in Coconut source)
                lambda r: (r, (mappend)(told, w)), _coconut_partial(_run_writer, (mappend)(told, w)), stepped)) for  #108 (line in Coconut source)
            [stepped, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2)),  #107 (line in Coconut source)
        p)  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_writer)  #103 (line in Coconut source)


@_coconut_tco  #115 (line in Coconut source)
def runWriterP(p: _P) -> _P:  #115 (line in Coconut source)
    """
    runWriterP :: (Monad m, Monoid w) => Proxy a' a b' b (WriterT w m) r -> Proxy a' a b' b m (r, w)
    """  #118 (line in Coconut source)
    return _coconut_tail_call_of(_run_writer)(mempty, p)  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runWriterP)  #115 (line in Coconut source)


def execWriterP(p: _P) -> _P:  #122 (line in Coconut source)
    """
    execWriterP :: (Monad m, Monoid w) => Proxy a' a b' b (WriterT w m) r -> Proxy a' a b' b m w
    """  #125 (line in Coconut source)
    return (fmap)(_coconut.operator.itemgetter((1)), runWriterP(p))  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(execWriterP)  #122 (line in Coconut source)


@_coconut_tco  #129 (line in Coconut source)
def writerP(p: _P) -> _P:  #129 (line in Coconut source)
    """
    writerP :: (Monad m, Monoid w) => Proxy a' a b' b m (r, w) -> Proxy a' a b' b (WriterT w m) r
    """  #132 (line in Coconut source)
    @_coconut_tco  #133 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #133 (line in Coconut source)
    def _coconut_lambda_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #133 (line in Coconut source)
        if TYPE_CHECKING:  #133 (line in Coconut source)
            _coconut_match_set_name_r = _coconut.unmatched  #133 (line in Coconut source)
            _coconut_match_set_name_w = _coconut.unmatched  #133 (line in Coconut source)
            r = _coconut.unmatched  #133 (line in Coconut source)
            w = _coconut.unmatched  #133 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #133 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #133 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #133 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((r, w))', _coconut_match_args, _coconut_match_kwargs)  #133 (line in Coconut source)
        _coconut_match_temp_3 = _coconut_match_args[0]  #133 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_3, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_3) == 2)):  #133 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((r, w))', _coconut_match_args, _coconut_match_kwargs)  #133 (line in Coconut source)
        _coconut_match_set_name_r = _coconut_match_temp_3[0]  #133 (line in Coconut source)
        _coconut_match_set_name_w = _coconut_match_temp_3[1]  #133 (line in Coconut source)
        if _coconut_match_kwargs:  #133 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((r, w))', _coconut_match_args, _coconut_match_kwargs)  #133 (line in Coconut source)
        r = _coconut_match_set_name_r  #133 (line in Coconut source)
        w = _coconut_match_set_name_w  #133 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #133 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((r, w))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #133 (line in Coconut source)
        return _coconut_tail_call_of((bind))(_Action(tell(w)), const(_Return(r)))  #133 (line in Coconut source)

    return _coconut_tail_call_of((bind))(_lifted(p), (_coconut_lambda_3))  #133 (line in Coconut source)


# RWST:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writerP)  #129 (line in Coconut source)


@_coconut_tco  #139 (line in Coconut source)
def _run_rws(env: T.Any, s: T.Any, told: T.Any, p: _P) -> _P:  #139 (line in Coconut source)
    if TYPE_CHECKING:  #140 (line in Coconut source)
        _coconut_lambda_4 = (lambda _coconut_lambda_arg_0: ([(proceed(  #144 (line in Coconut source)
                    lambda r: (r, s2, (mappend)(told, w)),  #145 (line in Coconut source)
                    _coconut_partial(_run_rws, env, s2, (mappend)(told, w)),  #146 (line in Coconut source)
                    stepped)) for  #147 (line in Coconut source)
                [stepped, s2, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #143 (line in Coconut source)
    else:  #140 (line in Coconut source)
        @_coconut_tco  #140 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #140 (line in Coconut source)
        def _coconut_lambda_4(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #140 (line in Coconut source)
            if TYPE_CHECKING:  #140 (line in Coconut source)
                _coconut_match_set_name_stepped = _coconut.unmatched  #140 (line in Coconut source)
                _coconut_match_set_name_s2 = _coconut.unmatched  #140 (line in Coconut source)
                _coconut_match_set_name_w = _coconut.unmatched  #140 (line in Coconut source)
                stepped = _coconut.unmatched  #140 (line in Coconut source)
                s2 = _coconut.unmatched  #140 (line in Coconut source)
                w = _coconut.unmatched  #140 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #140 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #140 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #140 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((stepped, s2, w))', _coconut_match_args, _coconut_match_kwargs)  #140 (line in Coconut source)
            _coconut_match_temp_4 = _coconut_match_args[0]  #140 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_4, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_4) == 3)):  #140 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((stepped, s2, w))', _coconut_match_args, _coconut_match_kwargs)  #140 (line in Coconut source)
            _coconut_match_set_name_stepped = _coconut_match_temp_4[0]  #140 (line in Coconut source)
            _coconut_match_set_name_s2 = _coconut_match_temp_4[1]  #140 (line in Coconut source)
            _coconut_match_set_name_w = _coconut_match_temp_4[2]  #140 (line in Coconut source)
            if _coconut_match_kwargs:  #140 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((stepped, s2, w))', _coconut_match_args, _coconut_match_kwargs)  #140 (line in Coconut source)
            stepped = _coconut_match_set_name_stepped  #140 (line in Coconut source)
            s2 = _coconut_match_set_name_s2  #140 (line in Coconut source)
            w = _coconut_match_set_name_w  #140 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #140 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((stepped, s2, w))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #140 (line in Coconut source)
            return _coconut_tail_call_of(proceed)(  #144 (line in Coconut source)
                        lambda r: (r, s2, (mappend)(told, w)),  #145 (line in Coconut source)
                        _coconut_partial(_run_rws, env, s2, (mappend)(told, w)),  #146 (line in Coconut source)
                        stepped)  #147 (line in Coconut source)

    return _coconut_tail_call_of(through)(_coconut_complex_partial(  #140 (line in Coconut source)
        runRWST, {1: env, 2: s}, 3, ()),  #141 (line in Coconut source)
            (((lambda _coconut_lambda_arg_0: ([(proceed(  #144 (line in Coconut source)
                lambda r: (r, s2, (mappend)(told, w)),  #145 (line in Coconut source)
                _coconut_partial(_run_rws, env, s2, (mappend)(told, w)),  #146 (line in Coconut source)
                stepped)) for  #147 (line in Coconut source)
            [stepped, s2, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_4)),  #143 (line in Coconut source)
        p)  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_rws)  #139 (line in Coconut source)


@_coconut_tco  #154 (line in Coconut source)
def runRWSP(env: T.Any, s: T.Any, p: _P) -> _P:  #154 (line in Coconut source)
    """
    runRWSP :: (Monad m, Monoid w) => r -> s -> Proxy a' a b' b (RWST r w s m) d -> Proxy a' a b' b m (d, s, w)
    """  #157 (line in Coconut source)
    return _coconut_tail_call_of(_run_rws)(env, s, mempty, p)  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runRWSP)  #154 (line in Coconut source)


def evalRWSP(env: T.Any, s: T.Any, p: _P) -> _P:  #161 (line in Coconut source)
    """
    evalRWSP :: (Monad m, Monoid w) => r -> s -> Proxy a' a b' b (RWST r w s m) d -> Proxy a' a b' b m (d, w)
    """  #164 (line in Coconut source)
    if TYPE_CHECKING:  #165 (line in Coconut source)
        _coconut_lambda_5 = (lambda _coconut_lambda_arg_0: ([((r, w)) for [r, _coconut_wildcard, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #165 (line in Coconut source)
    else:  #165 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #165 (line in Coconut source)
        def _coconut_lambda_5(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #165 (line in Coconut source)
            if TYPE_CHECKING:  #165 (line in Coconut source)
                _coconut_match_set_name_r = _coconut.unmatched  #165 (line in Coconut source)
                _coconut_match_set_name_w = _coconut.unmatched  #165 (line in Coconut source)
                r = _coconut.unmatched  #165 (line in Coconut source)
                w = _coconut.unmatched  #165 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #165 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #165 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #165 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((r, _, w))', _coconut_match_args, _coconut_match_kwargs)  #165 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_match_args[0]  #165 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_5, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_5) == 3)):  #165 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((r, _, w))', _coconut_match_args, _coconut_match_kwargs)  #165 (line in Coconut source)
            _coconut_match_set_name_r = _coconut_match_temp_5[0]  #165 (line in Coconut source)
            _coconut_match_set_name_w = _coconut_match_temp_5[2]  #165 (line in Coconut source)
            if _coconut_match_kwargs:  #165 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((r, _, w))', _coconut_match_args, _coconut_match_kwargs)  #165 (line in Coconut source)
            r = _coconut_match_set_name_r  #165 (line in Coconut source)
            w = _coconut_match_set_name_w  #165 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #165 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((r, _, w))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #165 (line in Coconut source)
            return (r, w)  #165 (line in Coconut source)

    return (fmap)(((lambda _coconut_lambda_arg_0: ([((r, w)) for [r, _coconut_wildcard, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_5), runRWSP(env, s, p))  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(evalRWSP)  #161 (line in Coconut source)


def execRWSP(env: T.Any, s: T.Any, p: _P) -> _P:  #168 (line in Coconut source)
    """
    execRWSP :: (Monad m, Monoid w) => r -> s -> Proxy a' a b' b (RWST r w s m) d -> Proxy a' a b' b m (s, w)
    """  #171 (line in Coconut source)
    if TYPE_CHECKING:  #172 (line in Coconut source)
        _coconut_lambda_6 = (lambda _coconut_lambda_arg_0: ([((s2, w)) for [_coconut_wildcard, s2, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #172 (line in Coconut source)
    else:  #172 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #172 (line in Coconut source)
        def _coconut_lambda_6(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #172 (line in Coconut source)
            if TYPE_CHECKING:  #172 (line in Coconut source)
                _coconut_match_set_name_s2 = _coconut.unmatched  #172 (line in Coconut source)
                _coconut_match_set_name_w = _coconut.unmatched  #172 (line in Coconut source)
                s2 = _coconut.unmatched  #172 (line in Coconut source)
                w = _coconut.unmatched  #172 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #172 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #172 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #172 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, s2, w))', _coconut_match_args, _coconut_match_kwargs)  #172 (line in Coconut source)
            _coconut_match_temp_6 = _coconut_match_args[0]  #172 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_6, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_6) == 3)):  #172 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, s2, w))', _coconut_match_args, _coconut_match_kwargs)  #172 (line in Coconut source)
            _coconut_match_set_name_s2 = _coconut_match_temp_6[1]  #172 (line in Coconut source)
            _coconut_match_set_name_w = _coconut_match_temp_6[2]  #172 (line in Coconut source)
            if _coconut_match_kwargs:  #172 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, s2, w))', _coconut_match_args, _coconut_match_kwargs)  #172 (line in Coconut source)
            s2 = _coconut_match_set_name_s2  #172 (line in Coconut source)
            w = _coconut_match_set_name_w  #172 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #172 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((_, s2, w))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #172 (line in Coconut source)
            return (s2, w)  #172 (line in Coconut source)

    return (fmap)(((lambda _coconut_lambda_arg_0: ([((s2, w)) for [_coconut_wildcard, s2, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_6), runRWSP(env, s, p))  #172 (line in Coconut source)


# MaybeT and ExceptT:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(execRWSP)  #168 (line in Coconut source)


if TYPE_CHECKING:  #178 (line in Coconut source)
    @_coconut_tco  #178 (line in Coconut source)
    def _after_maybe(stepped: Maybe[T.Any]) -> _P:  #178 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #178 (line in Coconut source)
            if _coconut.isinstance(stepped, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(stepped, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #178 (line in Coconut source)
                pass  #178 (line in Coconut source)
            else:  #178 (line in Coconut source)
                _coconut.match_must_be_total(stepped)  #178 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #180 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #181 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #180 (line in Coconut source)
        if _coconut.is_instance(stepped, _coconut_case_instance_0):  #180 (line in Coconut source)
            return _Return(nothing)  #180 (line in Coconut source)
        if _coconut.isinstance(stepped, Just):  #181 (line in Coconut source)
            _coconut_case_stepped_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(stepped))[0]  #181 (line in Coconut source)
            return proceed(Just, runMaybeP, _coconut_case_stepped_0)  #181 (line in Coconut source)


        raise _coconut.NotImplementedError  #178 (line in Coconut source)
else:  #178 (line in Coconut source)
    @_coconut_tco  #178 (line in Coconut source)
    @_coconut_match_params('1 stepped', {"stepped": 'Maybe[T.Any]', "return": '_P'})  #178 (line in Coconut source)
    def _after_maybe(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #178 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #178 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #178 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #178 (line in Coconut source)
        if not _coconut_match_check_0:  #180 (line in Coconut source)
            if _coconut_match_args_len == 1:  #180 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0]  #180 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #180 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_7, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #180 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #180 (line in Coconut source)
                        if not _coconut_match_kwargs:  #180 (line in Coconut source)
                            _coconut_match_check_0 = True  #180 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_8 is None:  #180 (line in Coconut source)
                        _coconut_match_check_0 = None  #180 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_7, Nothing, 'Nothing', 0, ())  #180 (line in Coconut source)
            if _coconut_match_check_0:  #180 (line in Coconut source)

                return _coconut_tail_call_of(_Return)(nothing)  #180 (line in Coconut source)

        if not _coconut_match_check_0:  #181 (line in Coconut source)
            if _coconut_match_args_len == 1:  #181 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #181 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #181 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, Just, 'Just', 1)  # type: _coconut_matched_fields  #181 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #181 (line in Coconut source)
                        _coconut_match_set_name_stepped = _coconut_match_temp_10[0]  #181 (line in Coconut source)
                        if not _coconut_match_kwargs:  #181 (line in Coconut source)
                            _coconut_match_check_0 = True  #181 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_10 is None:  #181 (line in Coconut source)
                        _coconut_match_check_0 = None  #181 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_9, Just, 'Just', 1, ())  #181 (line in Coconut source)
            if _coconut_match_check_0:  #181 (line in Coconut source)
                stepped = _coconut_match_set_name_stepped  #181 (line in Coconut source)

                return _coconut_tail_call_of(proceed)(Just, runMaybeP, stepped)  #181 (line in Coconut source)



        if not _coconut_match_check_0:  #178 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _after_maybe', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #178 (line in Coconut source)




@_coconut_tco  #184 (line in Coconut source)
def runMaybeP(p: _P) -> _P:  #184 (line in Coconut source)
    """
    runMaybeP :: Monad m => Proxy a' a b' b (MaybeT m) r -> Proxy a' a b' b m (Maybe r)
    """  #187 (line in Coconut source)
    return _coconut_tail_call_of(through)(runMaybeT, _after_maybe, p)  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runMaybeP)  #184 (line in Coconut source)


@_coconut_tco  #191 (line in Coconut source)
def maybeP(p: _P) -> _P:  #191 (line in Coconut source)
    """
    maybeP :: Monad m => Proxy a' a b' b m (Maybe r) -> Proxy a' a b' b (MaybeT m) r
    """  #194 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_lifted(p), (lambda m: _Action(MaybeT(pure(m)))))  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maybeP)  #191 (line in Coconut source)


if TYPE_CHECKING:  #198 (line in Coconut source)
    @_coconut_tco  #198 (line in Coconut source)
    def _after_except(stepped: Either[T.Any, T.Any]) -> _P:  #198 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #198 (line in Coconut source)
            if _coconut.isinstance(stepped, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(stepped, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #198 (line in Coconut source)
                pass  #198 (line in Coconut source)
            else:  #198 (line in Coconut source)
                _coconut.match_must_be_total(stepped)  #198 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #200 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #201 (line in Coconut source)
        if _coconut.isinstance(stepped, Left):  #200 (line in Coconut source)
            err = _coconut.data_fields_tuple(_coconut.fields_of(Left)(stepped))[0]  #200 (line in Coconut source)
            return _Return(Left(err))  #200 (line in Coconut source)
        if _coconut.isinstance(stepped, Right):  #201 (line in Coconut source)
            _coconut_case_stepped_1 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(stepped))[0]  #201 (line in Coconut source)
            return proceed(Right, runExceptP, _coconut_case_stepped_1)  #201 (line in Coconut source)


        raise _coconut.NotImplementedError  #198 (line in Coconut source)
else:  #198 (line in Coconut source)
    @_coconut_tco  #198 (line in Coconut source)
    @_coconut_match_params('1 stepped', {"stepped": 'Either[T.Any, T.Any]', "return": '_P'})  #198 (line in Coconut source)
    def _after_except(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #198 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #198 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #198 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #198 (line in Coconut source)
        if not _coconut_match_check_1:  #200 (line in Coconut source)
            if _coconut_match_args_len == 1:  #200 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #200 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #200 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_11, Left, 'Left', 1)  # type: _coconut_matched_fields  #200 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #200 (line in Coconut source)
                        _coconut_match_set_name_err = _coconut_match_temp_12[0]  #200 (line in Coconut source)
                        if not _coconut_match_kwargs:  #200 (line in Coconut source)
                            _coconut_match_check_1 = True  #200 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_12 is None:  #200 (line in Coconut source)
                        _coconut_match_check_1 = None  #200 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_11, Left, 'Left', 1, ())  #200 (line in Coconut source)
            if _coconut_match_check_1:  #200 (line in Coconut source)
                err = _coconut_match_set_name_err  #200 (line in Coconut source)

                return _coconut_tail_call_of(_Return)(Left(err))  #200 (line in Coconut source)

        if not _coconut_match_check_1:  #201 (line in Coconut source)
            if _coconut_match_args_len == 1:  #201 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0]  #201 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #201 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, Right, 'Right', 1)  # type: _coconut_matched_fields  #201 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #201 (line in Coconut source)
                        _coconut_match_set_name_stepped = _coconut_match_temp_14[0]  #201 (line in Coconut source)
                        if not _coconut_match_kwargs:  #201 (line in Coconut source)
                            _coconut_match_check_1 = True  #201 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_14 is None:  #201 (line in Coconut source)
                        _coconut_match_check_1 = None  #201 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_13, Right, 'Right', 1, ())  #201 (line in Coconut source)
            if _coconut_match_check_1:  #201 (line in Coconut source)
                stepped = _coconut_match_set_name_stepped  #201 (line in Coconut source)

                return _coconut_tail_call_of(proceed)(Right, runExceptP, stepped)  #201 (line in Coconut source)



        if not _coconut_match_check_1:  #198 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _after_except', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #198 (line in Coconut source)




@_coconut_tco  #204 (line in Coconut source)
def runExceptP(p: _P) -> _P:  #204 (line in Coconut source)
    """
    runExceptP :: Monad m => Proxy a' a b' b (ExceptT e m) r -> Proxy a' a b' b m (Either e r)
    """  #207 (line in Coconut source)
    return _coconut_tail_call_of(through)(runExceptT, _after_except, p)  #208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runExceptP)  #204 (line in Coconut source)


@_coconut_tco  #211 (line in Coconut source)
def exceptP(p: _P) -> _P:  #211 (line in Coconut source)
    """
    exceptP :: Monad m => Proxy a' a b' b m (Either e r) -> Proxy a' a b' b (ExceptT e m) r
    """  #214 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_lifted(p),  #215 (line in Coconut source)
        (lambda r: _Return(r.x) if (isinstance)(r, Right) else _Action(throwError(r.x))))  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(exceptP)  #211 (line in Coconut source)


@_coconut_tco  #220 (line in Coconut source)
def catchError(p: _P, handler: _coconut.typing.Callable[[T.Any], _P]) -> _P:  #220 (line in Coconut source)
    """
    catchError :: Monad m => Proxy a' a b' b (ExceptT e m) r -> (e -> Proxy a' a b' b (ExceptT e m) r) -> Proxy a' a b' b (ExceptT e m) r
    -- handles an error anywhere in p, including after it has yielded
    """  #224 (line in Coconut source)
    if TYPE_CHECKING:  #225 (line in Coconut source)
        _coconut_lambda_7 = (lambda r: (handler(r.x) if (isinstance)(r, Left)  #230 (line in Coconut source)
                else proceed(ident, _coconut_complex_partial(catchError, {1: handler}, 2, ()), r.x)))  #231 (line in Coconut source)
    else:  #225 (line in Coconut source)
        @_coconut_tco  #225 (line in Coconut source)
        def _coconut_lambda_7(r):  #230 (line in Coconut source)
            if (isinstance)(r, Left):  #230 (line in Coconut source)
                return _coconut_tail_call_of(handler)(r.x)  #230 (line in Coconut source)
            return _coconut_tail_call_of(proceed)(ident, _coconut_complex_partial(catchError, {1: handler}, 2, ()), r.x)  #231 (line in Coconut source)

    return _coconut_tail_call_of(through)(  #225 (line in Coconut source)
        lambda m: _catchError(  #226 (line in Coconut source)
            (bind)(m, (lambda stepped: pure(Right(stepped)))), lambda err: pure(Left(err))), (  #227 (line in Coconut source)
            ((lambda r: (handler(r.x) if (isinstance)(r, Left)  #230 (line in Coconut source)
            else proceed(ident, _coconut_complex_partial(catchError, {1: handler}, 2, ()), r.x))) if TYPE_CHECKING else _coconut_lambda_7)),  #231 (line in Coconut source)
        p)  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catchError)  #220 (line in Coconut source)


__all__ = [  #237 (line in Coconut source)
    "runStateP",  #238 (line in Coconut source)
    "evalStateP",  #239 (line in Coconut source)
    "execStateP",  #240 (line in Coconut source)
    "stateP",  #241 (line in Coconut source)
    "runReaderP",  #242 (line in Coconut source)
    "readerP",  #243 (line in Coconut source)
    "runWriterP",  #244 (line in Coconut source)
    "execWriterP",  #245 (line in Coconut source)
    "writerP",  #246 (line in Coconut source)
    "runRWSP",  #247 (line in Coconut source)
    "evalRWSP",  #248 (line in Coconut source)
    "execRWSP",  #249 (line in Coconut source)
    "runMaybeP",  #250 (line in Coconut source)
    "maybeP",  #251 (line in Coconut source)
    "runExceptP",  #252 (line in Coconut source)
    "exceptP",  #253 (line in Coconut source)
    "catchError"]  #254 (line in Coconut source)
