#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2bba5785

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Data/Conduit/Lift.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Conduit.Lift: running a monad transformer that's inside of a conduit,
leaving a conduit over the monad inside of that, so that a stage of a pipeline
can have its own state (or environment, or errors) while the pipeline goes on:

    @do
    async def number(x: T.Any) -> Conduit[T.Any, (int; T.Any)]:
        n = await lift(get)
        await lift(put(n + 1))
        return yield_((n, x))

    yieldMany("ab") .| evalStateC(0, awaitForever(number)) .| sinkList

(transPipe(evalStateT$(?, 0), ...) would start again from 0 each time.) The
functions for the lazy transformers (stateLC, runStateLC, ...) are the same.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



if TYPE_CHECKING:  #18 (line in Coconut source)
    import typing as T  #18 (line in Coconut source)
else:  #18 (line in Coconut source)
    try:  #18 (line in Coconut source)
        T = _coconut.typing  #18 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #18 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #18 (line in Coconut source)

from prelude.base.classes import bind  #20 (line in Coconut source)
from prelude.base.classes import pure  #20 (line in Coconut source)
from prelude.base.classes import fmap  #20 (line in Coconut source)
from prelude.base.classes import mempty  #20 (line in Coconut source)
from prelude.base.classes import mappend  #20 (line in Coconut source)
from prelude.base.types import Maybe  #21 (line in Coconut source)
from prelude.base.types import Just  #21 (line in Coconut source)
from prelude.base.types import Nothing  #21 (line in Coconut source)
from prelude.base.types import nothing  #21 (line in Coconut source)
from prelude.base.types import Either  #21 (line in Coconut source)
from prelude.base.types import Left  #21 (line in Coconut source)
from prelude.base.types import Right  #21 (line in Coconut source)
from prelude.Control.Monad.Except import catchError  #22 (line in Coconut source)
from prelude.Control.Monad.Except import throwError  #22 (line in Coconut source)
from prelude.Control.Monad.Catch.Pure import runCatchT  #23 (line in Coconut source)
from prelude.Control.Monad.Reader.Class import ask  #24 (line in Coconut source)
from prelude.Control.Monad.State.Class import get  #25 (line in Coconut source)
from prelude.Control.Monad.State.Class import put  #25 (line in Coconut source)
from prelude.Control.Monad.Trans.Class import lift  #26 (line in Coconut source)
from prelude.Control.Monad.Trans.Except import runExceptT  #27 (line in Coconut source)
from prelude.Control.Monad.Trans.Maybe import MaybeT  #28 (line in Coconut source)
from prelude.Control.Monad.Trans.Maybe import runMaybeT  #28 (line in Coconut source)
from prelude.Control.Monad.Trans.RWS import runRWST  #29 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import runReaderT  #30 (line in Coconut source)
from prelude.Control.Monad.Trans.State import runStateT  #31 (line in Coconut source)
from prelude.Control.Monad.Trans.Writer import runWriterT  #32 (line in Coconut source)
from prelude.Control.Monad.Writer.Class import tell  #33 (line in Coconut source)
from prelude.Data.Conduit import ConduitT  #34 (line in Coconut source)
from prelude.Data.Conduit import proceed  #34 (line in Coconut source)
from prelude.Data.Conduit import through  #34 (line in Coconut source)
from prelude.Data.Conduit import transPipe  #34 (line in Coconut source)
from prelude.Data.Conduit import _Return  #34 (line in Coconut source)
from prelude.Data.Conduit import _Action  #34 (line in Coconut source)


if TYPE_CHECKING:  #37 (line in Coconut source)
    _C = _coconut.TypeAliasType("_C", 'ConduitT[T.Any, T.Any, T.Any]')  # type: _coconut.typing.TypeAlias  #37 (line in Coconut source)
else:  #37 (line in Coconut source)
    _C = _coconut_type_alias('_C', 'ConduitT[T.Any, T.Any, T.Any]', _coconut.globals())  #37 (line in Coconut source)



@_coconut_tco  #40 (line in Coconut source)
def _lifted(p: _C) -> _C:  #40 (line in Coconut source)
    """p, over a transformer of its monad."""  #41 (line in Coconut source)
    return _coconut_tail_call_of(transPipe)(lift, p)  #42 (line in Coconut source)


# StateT:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lifted)  #40 (line in Coconut source)


@_coconut_tco  #48 (line in Coconut source)
def runStateC(s: T.Any, p: _C) -> _C:  #48 (line in Coconut source)
    """
    runStateC :: Monad m => s -> ConduitT i o (StateT s m) r -> ConduitT i o m (r, s)
    """  #51 (line in Coconut source)
    if TYPE_CHECKING:  #52 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(proceed(lambda r: (r, s2), _coconut_partial(runStateC, s2), stepped)) for [stepped, s2] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #54 (line in Coconut source)
    else:  #52 (line in Coconut source)
        @_coconut_tco  #52 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #52 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #52 (line in Coconut source)
            if TYPE_CHECKING:  #52 (line in Coconut source)
                _coconut_match_set_name_stepped = _coconut.unmatched  #52 (line in Coconut source)
                _coconut_match_set_name_s2 = _coconut.unmatched  #52 (line in Coconut source)
                stepped = _coconut.unmatched  #54 (line in Coconut source)
                s2 = _coconut.unmatched  #54 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #54 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #52 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #52 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((stepped, s2))', _coconut_match_args, _coconut_match_kwargs)  #52 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #52 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #52 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((stepped, s2))', _coconut_match_args, _coconut_match_kwargs)  #52 (line in Coconut source)
            _coconut_match_set_name_stepped = _coconut_match_temp_0[0]  #52 (line in Coconut source)
            _coconut_match_set_name_s2 = _coconut_match_temp_0[1]  #52 (line in Coconut source)
            if _coconut_match_kwargs:  #52 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((stepped, s2))', _coconut_match_args, _coconut_match_kwargs)  #52 (line in Coconut source)
            stepped = _coconut_match_set_name_stepped  #52 (line in Coconut source)
            s2 = _coconut_match_set_name_s2  #52 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #52 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((stepped, s2))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #52 (line in Coconut source)
            return _coconut_tail_call_of(proceed)(lambda r: (r, s2), _coconut_partial(runStateC, s2), stepped)  #54 (line in Coconut source)

    return _coconut_tail_call_of(through)(_coconut_complex_partial(  #52 (line in Coconut source)
        runStateT, {1: s}, 2, ()),  #53 (line in Coconut source)
        (((lambda _coconut_lambda_arg_0: ([(proceed(lambda r: (r, s2), _coconut_partial(runStateC, s2), stepped)) for [stepped, s2] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)),  #54 (line in Coconut source)
        p)  #55 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runStateC)  #48 (line in Coconut source)


@_coconut_tco  #59 (line in Coconut source)
def evalStateC(s: T.Any, p: _C) -> _C:  #59 (line in Coconut source)
    """
    evalStateC :: Monad m => s -> ConduitT i o (StateT s m) r -> ConduitT i o m r
    """  #62 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_coconut.operator.itemgetter((0)), runStateC(s, p))  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(evalStateC)  #59 (line in Coconut source)


@_coconut_tco  #66 (line in Coconut source)
def execStateC(s: T.Any, p: _C) -> _C:  #66 (line in Coconut source)
    """
    execStateC :: Monad m => s -> ConduitT i o (StateT s m) r -> ConduitT i o m s
    """  #69 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_coconut.operator.itemgetter((1)), runStateC(s, p))  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(execStateC)  #66 (line in Coconut source)


@_coconut_tco  #73 (line in Coconut source)
def stateC(func: _coconut.typing.Callable[[T.Any], _C]) -> _C:  #73 (line in Coconut source)
    """
    stateC :: Monad m => (s -> ConduitT i o m (r, s)) -> ConduitT i o (StateT s m) r
    -- the opposite of runStateC
    """  #77 (line in Coconut source)
    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #78 (line in Coconut source)
        if TYPE_CHECKING:  #78 (line in Coconut source)
            s = _coconut.typing.cast(_coconut.typing.Any, None)  #78 (line in Coconut source)
        else:  #78 (line in Coconut source)
            try: s = _coconut_lambda_locals_0['s'] if 's' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #78 (line in Coconut source)
            except _coconut.NameError: pass  #78 (line in Coconut source)
        @_coconut_tco  #78 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #78 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #78 (line in Coconut source)
            if TYPE_CHECKING:  #78 (line in Coconut source)
                _coconut_match_set_name_r = _coconut.unmatched  #78 (line in Coconut source)
                _coconut_match_set_name_s2 = _coconut.unmatched  #78 (line in Coconut source)
                r = _coconut.unmatched  #80 (line in Coconut source)
                s2 = _coconut.unmatched  #80 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #80 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #78 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #78 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((r, s2))', _coconut_match_args, _coconut_match_kwargs)  #78 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_args[0]  #78 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 2)):  #78 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((r, s2))', _coconut_match_args, _coconut_match_kwargs)  #78 (line in Coconut source)
            _coconut_match_set_name_r = _coconut_match_temp_1[0]  #78 (line in Coconut source)
            _coconut_match_set_name_s2 = _coconut_match_temp_1[1]  #78 (line in Coconut source)
            if _coconut_match_kwargs:  #78 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((r, s2))', _coconut_match_args, _coconut_match_kwargs)  #78 (line in Coconut source)
            r = _coconut_match_set_name_r  #78 (line in Coconut source)
            s2 = _coconut_match_set_name_s2  #78 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #78 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((r, s2))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #78 (line in Coconut source)
            return _coconut_tail_call_of((bind))(_Action(put(s2)), const(_Return(r)))  #80 (line in Coconut source)

        return _coconut_lambda_1  #78 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_Action(get), (lambda s: (bind)(  #78 (line in Coconut source)
        _lifted(func(s)), (_coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: s, )))))))  #79 (line in Coconut source)


# ReaderT:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stateC)  #73 (line in Coconut source)


@_coconut_tco  #88 (line in Coconut source)
def runReaderC(env: T.Any, p: _C) -> _C:  #88 (line in Coconut source)
    """
    runReaderC :: Monad m => i -> ConduitT i o (ReaderT i m) r -> ConduitT i o m r
    """  #91 (line in Coconut source)
    return _coconut_tail_call_of(transPipe)(_coconut_complex_partial(runReaderT, {1: env}, 2, ()), p)  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runReaderC)  #88 (line in Coconut source)


@_coconut_tco  #95 (line in Coconut source)
def readerC(func: _coconut.typing.Callable[[T.Any], _C]) -> _C:  #95 (line in Coconut source)
    """
    readerC :: Monad m => (i -> ConduitT i o m r) -> ConduitT i o (ReaderT i m) r
    """  #98 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_Action(ask), (lambda env: _lifted(func(env))))  #99 (line in Coconut source)


# WriterT:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readerC)  #95 (line in Coconut source)


@_coconut_tco  #105 (line in Coconut source)
def _run_writer(told: T.Any, p: _C) -> _C:  #105 (line in Coconut source)
    if TYPE_CHECKING:  #106 (line in Coconut source)
        _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([(proceed(  #109 (line in Coconut source)
                    lambda r: (r, (mappend)(told, w)), _coconut_partial(_run_writer, (mappend)(told, w)), stepped)) for  #110 (line in Coconut source)
                [stepped, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #109 (line in Coconut source)
    else:  #106 (line in Coconut source)
        @_coconut_tco  #106 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #106 (line in Coconut source)
        def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #106 (line in Coconut source)
            if TYPE_CHECKING:  #106 (line in Coconut source)
                _coconut_match_set_name_stepped = _coconut.unmatched  #106 (line in Coconut source)
                _coconut_match_set_name_w = _coconut.unmatched  #106 (line in Coconut source)
                stepped = _coconut.unmatched  #106 (line in Coconut source)
                w = _coconut.unmatched  #106 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #109 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #106 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #106 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((stepped, w))', _coconut_match_args, _coconut_match_kwargs)  #106 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_args[0]  #106 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 2)):  #106 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((stepped, w))', _coconut_match_args, _coconut_match_kwargs)  #106 (line in Coconut source)
            _coconut_match_set_name_stepped = _coconut_match_temp_2[0]  #106 (line in Coconut source)
            _coconut_match_set_name_w = _coconut_match_temp_2[1]  #106 (line in Coconut source)
            if _coconut_match_kwargs:  #106 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((stepped, w))', _coconut_match_args, _coconut_match_kwargs)  #106 (line in Coconut source)
            stepped = _coconut_match_set_name_stepped  #106 (line in Coconut source)
            w = _coconut_match_set_name_w  #106 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #106 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((stepped, w))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #106 (line in Coconut source)
            return _coconut_tail_call_of(proceed)(  #109 (line in Coconut source)
                        lambda r: (r, (mappend)(told, w)), _coconut_partial(_run_writer, (mappend)(told, w)), stepped)  #110 (line in Coconut source)

    return _coconut_tail_call_of(through)(  #106 (line in Coconut source)
        runWriterT, (  #107 (line in Coconut source)
            ((lambda _coconut_lambda_arg_0: ([(proceed(  #109 (line in Coconut source)
                lambda r: (r, (mappend)(told, w)), _coconut_partial(_run_writer, (mappend)(told, w)), stepped)) for  #110 (line in Coconut source)
            [stepped, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2)),  #109 (line in Coconut source)
        p)  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_writer)  #105 (line in Coconut source)


@_coconut_tco  #117 (line in Coconut source)
def runWriterC(p: _C) -> _C:  #117 (line in Coconut source)
    """
    runWriterC :: (Monad m, Monoid w) => ConduitT i o (WriterT w m) r -> ConduitT i o m (r, w)
    """  #120 (line in Coconut source)
    return _coconut_tail_call_of(_run_writer)(mempty, p)  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runWriterC)  #117 (line in Coconut source)


@_coconut_tco  #124 (line in Coconut source)
def execWriterC(p: _C) -> _C:  #124 (line in Coconut source)
    """
    execWriterC :: (Monad m, Monoid w) => ConduitT i o (WriterT w m) r -> ConduitT i o m w
    """  #127 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_coconut.operator.itemgetter((1)), runWriterC(p))  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(execWriterC)  #124 (line in Coconut source)


@_coconut_tco  #131 (line in Coconut source)
def writerC(p: _C) -> _C:  #131 (line in Coconut source)
    """
    writerC :: (Monad m, Monoid w) => ConduitT i o m (r, w) -> ConduitT i o (WriterT w m) r
    """  #134 (line in Coconut source)
    @_coconut_tco  #135 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #135 (line in Coconut source)
    def _coconut_lambda_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #135 (line in Coconut source)
        if TYPE_CHECKING:  #135 (line in Coconut source)
            _coconut_match_set_name_r = _coconut.unmatched  #135 (line in Coconut source)
            _coconut_match_set_name_w = _coconut.unmatched  #135 (line in Coconut source)
            r = _coconut.unmatched  #135 (line in Coconut source)
            w = _coconut.unmatched  #135 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #135 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #135 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #135 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((r, w))', _coconut_match_args, _coconut_match_kwargs)  #135 (line in Coconut source)
        _coconut_match_temp_3 = _coconut_match_args[0]  #135 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_3, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_3) == 2)):  #135 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((r, w))', _coconut_match_args, _coconut_match_kwargs)  #135 (line in Coconut source)
        _coconut_match_set_name_r = _coconut_match_temp_3[0]  #135 (line in Coconut source)
        _coconut_match_set_name_w = _coconut_match_temp_3[1]  #135 (line in Coconut source)
        if _coconut_match_kwargs:  #135 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((r, w))', _coconut_match_args, _coconut_match_kwargs)  #135 (line in Coconut source)
        r = _coconut_match_set_name_r  #135 (line in Coconut source)
        w = _coconut_match_set_name_w  #135 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #135 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((r, w))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #135 (line in Coconut source)
        return _coconut_tail_call_of((bind))(_Action(tell(w)), const(_Return(r)))  #135 (line in Coconut source)

    return _coconut_tail_call_of((bind))(_lifted(p), (_coconut_lambda_3))  #135 (line in Coconut source)


# RWST:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writerC)  #131 (line in Coconut source)


@_coconut_tco  #141 (line in Coconut source)
def _run_rws(env: T.Any, s: T.Any, told: T.Any, p: _C) -> _C:  #141 (line in Coconut source)
    if TYPE_CHECKING:  #142 (line in Coconut source)
        _coconut_lambda_4 = (lambda _coconut_lambda_arg_0: ([(proceed(  #146 (line in Coconut source)
                    lambda r: (r, s2, (mappend)(told, w)),  #147 (line in Coconut source)
                    _coconut_partial(_run_rws, env, s2, (mappend)(told, w)),  #148 (line in Coconut source)
                    stepped)) for  #149 (line in Coconut source)
                [stepped, s2, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #145 (line in Coconut source)
    else:  #142 (line in Coconut source)
        @_coconut_tco  #142 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #142 (line in Coconut source)
        def _coconut_lambda_4(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #142 (line in Coconut source)
            if TYPE_CHECKING:  #142 (line in Coconut source)
                _coconut_match_set_name_stepped = _coconut.unmatched  #142 (line in Coconut source)
                _coconut_match_set_name_s2 = _coconut.unmatched  #142 (line in Coconut source)
                _coconut_match_set_name_w = _coconut.unmatched  #142 (line in Coconut source)
                stepped = _coconut.unmatched  #142 (line in Coconut source)
                s2 = _coconut.unmatched  #142 (line in Coconut source)
                w = _coconut.unmatched  #142 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #142 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #142 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #142 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((stepped, s2, w))', _coconut_match_args, _coconut_match_kwargs)  #142 (line in Coconut source)
            _coconut_match_temp_4 = _coconut_match_args[0]  #142 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_4, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_4) == 3)):  #142 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((stepped, s2, w))', _coconut_match_args, _coconut_match_kwargs)  #142 (line in Coconut source)
            _coconut_match_set_name_stepped = _coconut_match_temp_4[0]  #142 (line in Coconut source)
            _coconut_match_set_name_s2 = _coconut_match_temp_4[1]  #142 (line in Coconut source)
            _coconut_match_set_name_w = _coconut_match_temp_4[2]  #142 (line in Coconut source)
            if _coconut_match_kwargs:  #142 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((stepped, s2, w))', _coconut_match_args, _coconut_match_kwargs)  #142 (line in Coconut source)
            stepped = _coconut_match_set_name_stepped  #142 (line in Coconut source)
            s2 = _coconut_match_set_name_s2  #142 (line in Coconut source)
            w = _coconut_match_set_name_w  #142 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #142 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((stepped, s2, w))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #142 (line in Coconut source)
            return _coconut_tail_call_of(proceed)(  #146 (line in Coconut source)
                        lambda r: (r, s2, (mappend)(told, w)),  #147 (line in Coconut source)
                        _coconut_partial(_run_rws, env, s2, (mappend)(told, w)),  #148 (line in Coconut source)
                        stepped)  #149 (line in Coconut source)

    return _coconut_tail_call_of(through)(_coconut_complex_partial(  #142 (line in Coconut source)
        runRWST, {1: env, 2: s}, 3, ()),  #143 (line in Coconut source)
            (((lambda _coconut_lambda_arg_0: ([(proceed(  #146 (line in Coconut source)
                lambda r: (r, s2, (mappend)(told, w)),  #147 (line in Coconut source)
                _coconut_partial(_run_rws, env, s2, (mappend)(told, w)),  #148 (line in Coconut source)
                stepped)) for  #149 (line in Coconut source)
            [stepped, s2, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_4)),  #145 (line in Coconut source)
        p)  #152 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_rws)  #141 (line in Coconut source)


@_coconut_tco  #156 (line in Coconut source)
def runRWSC(env: T.Any, s: T.Any, p: _C) -> _C:  #156 (line in Coconut source)
    """
    runRWSC :: (Monad m, Monoid w) => r -> s -> ConduitT i o (RWST r w s m) d -> ConduitT i o m (d, s, w)
    """  #159 (line in Coconut source)
    return _coconut_tail_call_of(_run_rws)(env, s, mempty, p)  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runRWSC)  #156 (line in Coconut source)


@_coconut_tco  #163 (line in Coconut source)
def evalRWSC(env: T.Any, s: T.Any, p: _C) -> _C:  #163 (line in Coconut source)
    """
    evalRWSC :: (Monad m, Monoid w) => r -> s -> ConduitT i o (RWST r w s m) d -> ConduitT i o m (d, w)
    """  #166 (line in Coconut source)
    if TYPE_CHECKING:  #167 (line in Coconut source)
        _coconut_lambda_5 = (lambda _coconut_lambda_arg_0: ([((r, w)) for [r, _coconut_wildcard, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #167 (line in Coconut source)
    else:  #167 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #167 (line in Coconut source)
        def _coconut_lambda_5(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #167 (line in Coconut source)
            if TYPE_CHECKING:  #167 (line in Coconut source)
                _coconut_match_set_name_r = _coconut.unmatched  #167 (line in Coconut source)
                _coconut_match_set_name_w = _coconut.unmatched  #167 (line in Coconut source)
                r = _coconut.unmatched  #167 (line in Coconut source)
                w = _coconut.unmatched  #167 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #167 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #167 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #167 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((r, _, w))', _coconut_match_args, _coconut_match_kwargs)  #167 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_match_args[0]  #167 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_5, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_5) == 3)):  #167 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((r, _, w))', _coconut_match_args, _coconut_match_kwargs)  #167 (line in Coconut source)
            _coconut_match_set_name_r = _coconut_match_temp_5[0]  #167 (line in Coconut source)
            _coconut_match_set_name_w = _coconut_match_temp_5[2]  #167 (line in Coconut source)
            if _coconut_match_kwargs:  #167 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((r, _, w))', _coconut_match_args, _coconut_match_kwargs)  #167 (line in Coconut source)
            r = _coconut_match_set_name_r  #167 (line in Coconut source)
            w = _coconut_match_set_name_w  #167 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #167 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((r, _, w))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #167 (line in Coconut source)
            return (r, w)  #167 (line in Coconut source)

    return _coconut_tail_call_of((fmap))(((lambda _coconut_lambda_arg_0: ([((r, w)) for [r, _coconut_wildcard, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_5), runRWSC(env, s, p))  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(evalRWSC)  #163 (line in Coconut source)


@_coconut_tco  #170 (line in Coconut source)
def execRWSC(env: T.Any, s: T.Any, p: _C) -> _C:  #170 (line in Coconut source)
    """
    execRWSC :: (Monad m, Monoid w) => r -> s -> ConduitT i o (RWST r w s m) d -> ConduitT i o m (s, w)
    """  #173 (line in Coconut source)
    if TYPE_CHECKING:  #174 (line in Coconut source)
        _coconut_lambda_6 = (lambda _coconut_lambda_arg_0: ([((s2, w)) for [_coconut_wildcard, s2, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #174 (line in Coconut source)
    else:  #174 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #174 (line in Coconut source)
        def _coconut_lambda_6(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #174 (line in Coconut source)
            if TYPE_CHECKING:  #174 (line in Coconut source)
                _coconut_match_set_name_s2 = _coconut.unmatched  #174 (line in Coconut source)
                _coconut_match_set_name_w = _coconut.unmatched  #174 (line in Coconut source)
                s2 = _coconut.unmatched  #174 (line in Coconut source)
                w = _coconut.unmatched  #174 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #174 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #174 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #174 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, s2, w))', _coconut_match_args, _coconut_match_kwargs)  #174 (line in Coconut source)
            _coconut_match_temp_6 = _coconut_match_args[0]  #174 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_6, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_6) == 3)):  #174 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, s2, w))', _coconut_match_args, _coconut_match_kwargs)  #174 (line in Coconut source)
            _coconut_match_set_name_s2 = _coconut_match_temp_6[1]  #174 (line in Coconut source)
            _coconut_match_set_name_w = _coconut_match_temp_6[2]  #174 (line in Coconut source)
            if _coconut_match_kwargs:  #174 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, s2, w))', _coconut_match_args, _coconut_match_kwargs)  #174 (line in Coconut source)
            s2 = _coconut_match_set_name_s2  #174 (line in Coconut source)
            w = _coconut_match_set_name_w  #174 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #174 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((_, s2, w))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #174 (line in Coconut source)
            return (s2, w)  #174 (line in Coconut source)

    return _coconut_tail_call_of((fmap))(((lambda _coconut_lambda_arg_0: ([((s2, w)) for [_coconut_wildcard, s2, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_6), runRWSC(env, s, p))  #174 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(execRWSC)  #170 (line in Coconut source)


@_coconut_tco  #177 (line in Coconut source)
def rwsC(func: _coconut.typing.Callable[[T.Any, T.Any], _C]) -> _C:  #177 (line in Coconut source)
    """
    rwsC :: (Monad m, Monoid w) => (r -> s -> ConduitT i o m (a, s, w)) -> ConduitT i o (RWST r w s m) a
    """  #180 (line in Coconut source)
    def _coconut_lambda_builder_1(_coconut_lambda_locals_1, _coconut_lambda_refs_1):  #181 (line in Coconut source)
        if TYPE_CHECKING:  #181 (line in Coconut source)
            env = s = _coconut.typing.cast(_coconut.typing.Any, None)  #181 (line in Coconut source)
        else:  #181 (line in Coconut source)
            try: env = _coconut_lambda_locals_1['env'] if 'env' in _coconut_lambda_locals_1 else _coconut_lambda_refs_1()[0]()  #181 (line in Coconut source)
            except _coconut.NameError: pass  #181 (line in Coconut source)
            try: s = _coconut_lambda_locals_1['s'] if 's' in _coconut_lambda_locals_1 else _coconut_lambda_refs_1()[1]()  #181 (line in Coconut source)
            except _coconut.NameError: pass  #181 (line in Coconut source)
        @_coconut_tco  #181 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #181 (line in Coconut source)
        def _coconut_lambda_7(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #181 (line in Coconut source)
            if TYPE_CHECKING:  #181 (line in Coconut source)
                _coconut_match_set_name_r = _coconut.unmatched  #181 (line in Coconut source)
                _coconut_match_set_name_s2 = _coconut.unmatched  #181 (line in Coconut source)
                _coconut_match_set_name_w = _coconut.unmatched  #181 (line in Coconut source)
                r = _coconut.unmatched  #181 (line in Coconut source)
                s2 = _coconut.unmatched  #181 (line in Coconut source)
                w = _coconut.unmatched  #181 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #181 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #181 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #181 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((r, s2, w))', _coconut_match_args, _coconut_match_kwargs)  #181 (line in Coconut source)
            _coconut_match_temp_7 = _coconut_match_args[0]  #181 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_7, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_7) == 3)):  #181 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((r, s2, w))', _coconut_match_args, _coconut_match_kwargs)  #181 (line in Coconut source)
            _coconut_match_set_name_r = _coconut_match_temp_7[0]  #181 (line in Coconut source)
            _coconut_match_set_name_s2 = _coconut_match_temp_7[1]  #181 (line in Coconut source)
            _coconut_match_set_name_w = _coconut_match_temp_7[2]  #181 (line in Coconut source)
            if _coconut_match_kwargs:  #181 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((r, s2, w))', _coconut_match_args, _coconut_match_kwargs)  #181 (line in Coconut source)
            r = _coconut_match_set_name_r  #181 (line in Coconut source)
            s2 = _coconut_match_set_name_s2  #181 (line in Coconut source)
            w = _coconut_match_set_name_w  #181 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #181 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((r, s2, w))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #181 (line in Coconut source)
            return _coconut_tail_call_of((bind))(_Action(put(s2)), (lambda _: (bind)(_Action(tell(w)), const(_Return(r)))))  #183 (line in Coconut source)

        return _coconut_lambda_7  #181 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_Action(ask), (lambda env: (bind)(_Action(get), (lambda s: (bind)(  #181 (line in Coconut source)
        _lifted(func(env, s)), (_coconut_lambda_builder_1(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: env, lambda: s, )))))))))  #182 (line in Coconut source)


# MaybeT and ExceptT:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rwsC)  #177 (line in Coconut source)


if TYPE_CHECKING:  #191 (line in Coconut source)
    @_coconut_tco  #191 (line in Coconut source)
    def _after_maybe(stepped: Maybe[T.Any]) -> _C:  #191 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #191 (line in Coconut source)
            if _coconut.isinstance(stepped, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(stepped, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #191 (line in Coconut source)
                pass  #191 (line in Coconut source)
            else:  #191 (line in Coconut source)
                _coconut.match_must_be_total(stepped)  #191 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #193 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #194 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #193 (line in Coconut source)
        if _coconut.is_instance(stepped, _coconut_case_instance_0):  #193 (line in Coconut source)
            return _Return(nothing)  #193 (line in Coconut source)
        if _coconut.isinstance(stepped, Just):  #194 (line in Coconut source)
            _coconut_case_stepped_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(stepped))[0]  #194 (line in Coconut source)
            return proceed(Just, runMaybeC, _coconut_case_stepped_0)  #194 (line in Coconut source)


        raise _coconut.NotImplementedError  #191 (line in Coconut source)
else:  #191 (line in Coconut source)
    @_coconut_tco  #191 (line in Coconut source)
    @_coconut_match_params('1 stepped', {"stepped": 'Maybe[T.Any]', "return": '_C'})  #191 (line in Coconut source)
    def _after_maybe(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #191 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #191 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #191 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #191 (line in Coconut source)
        if not _coconut_match_check_0:  #193 (line in Coconut source)
            if _coconut_match_args_len == 1:  #193 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #193 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #193 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #193 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #193 (line in Coconut source)
                        if not _coconut_match_kwargs:  #193 (line in Coconut source)
                            _coconut_match_check_0 = True  #193 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #193 (line in Coconut source)
                        _coconut_match_check_0 = None  #193 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_8, Nothing, 'Nothing', 0, ())  #193 (line in Coconut source)
            if _coconut_match_check_0:  #193 (line in Coconut source)

                return _coconut_tail_call_of(_Return)(nothing)  #193 (line in Coconut source)

        if not _coconut_match_check_0:  #194 (line in Coconut source)
            if _coconut_match_args_len == 1:  #194 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #194 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #194 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, Just, 'Just', 1)  # type: _coconut_matched_fields  #194 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #194 (line in Coconut source)
                        _coconut_match_set_name_stepped = _coconut_match_temp_11[0]  #194 (line in Coconut source)
                        if not _coconut_match_kwargs:  #194 (line in Coconut source)
                            _coconut_match_check_0 = True  #194 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #194 (line in Coconut source)
                        _coconut_match_check_0 = None  #194 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_10, Just, 'Just', 1, ())  #194 (line in Coconut source)
            if _coconut_match_check_0:  #194 (line in Coconut source)
                stepped = _coconut_match_set_name_stepped  #194 (line in Coconut source)

                return _coconut_tail_call_of(proceed)(Just, runMaybeC, stepped)  #194 (line in Coconut source)



        if not _coconut_match_check_0:  #191 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _after_maybe', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #191 (line in Coconut source)




@_coconut_tco  #197 (line in Coconut source)
def runMaybeC(p: _C) -> _C:  #197 (line in Coconut source)
    """
    runMaybeC :: Monad m => ConduitT i o (MaybeT m) r -> ConduitT i o m (Maybe r)
    """  #200 (line in Coconut source)
    return _coconut_tail_call_of(through)(runMaybeT, _after_maybe, p)  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runMaybeC)  #197 (line in Coconut source)


@_coconut_tco  #204 (line in Coconut source)
def maybeC(p: _C) -> _C:  #204 (line in Coconut source)
    """
    maybeC :: Monad m => ConduitT i o m (Maybe r) -> ConduitT i o (MaybeT m) r
    """  #207 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_lifted(p), (lambda m: _Action(MaybeT(pure(m)))))  #208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maybeC)  #204 (line in Coconut source)


if TYPE_CHECKING:  #211 (line in Coconut source)
    @_coconut_tco  #211 (line in Coconut source)
    def _after_except(stepped: Either[T.Any, T.Any]) -> _C:  #211 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #211 (line in Coconut source)
            if _coconut.isinstance(stepped, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(stepped, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #211 (line in Coconut source)
                pass  #211 (line in Coconut source)
            else:  #211 (line in Coconut source)
                _coconut.match_must_be_total(stepped)  #211 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #213 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #214 (line in Coconut source)
        if _coconut.isinstance(stepped, Left):  #213 (line in Coconut source)
            err = _coconut.data_fields_tuple(_coconut.fields_of(Left)(stepped))[0]  #213 (line in Coconut source)
            return _Return(Left(err))  #213 (line in Coconut source)
        if _coconut.isinstance(stepped, Right):  #214 (line in Coconut source)
            _coconut_case_stepped_1 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(stepped))[0]  #214 (line in Coconut source)
            return proceed(Right, runExceptC, _coconut_case_stepped_1)  #214 (line in Coconut source)


        raise _coconut.NotImplementedError  #211 (line in Coconut source)
else:  #211 (line in Coconut source)
    @_coconut_tco  #211 (line in Coconut source)
    @_coconut_match_params('1 stepped', {"stepped": 'Either[T.Any, T.Any]', "return": '_C'})  #211 (line in Coconut source)
    def _after_except(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #211 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #211 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #211 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #211 (line in Coconut source)
        if not _coconut_match_check_1:  #213 (line in Coconut source)
            if _coconut_match_args_len == 1:  #213 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #213 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #213 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, Left, 'Left', 1)  # type: _coconut_matched_fields  #213 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #213 (line in Coconut source)
                        _coconut_match_set_name_err = _coconut_match_temp_13[0]  #213 (line in Coconut source)
                        if not _coconut_match_kwargs:  #213 (line in Coconut source)
                            _coconut_match_check_1 = True  #213 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_13 is None:  #213 (line in Coconut source)
                        _coconut_match_check_1 = None  #213 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_12, Left, 'Left', 1, ())  #213 (line in Coconut source)
            if _coconut_match_check_1:  #213 (line in Coconut source)
                err = _coconut_match_set_name_err  #213 (line in Coconut source)

                return _coconut_tail_call_of(_Return)(Left(err))  #213 (line in Coconut source)

        if not _coconut_match_check_1:  #214 (line in Coconut source)
            if _coconut_match_args_len == 1:  #214 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0]  #214 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #214 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, Right, 'Right', 1)  # type: _coconut_matched_fields  #214 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #214 (line in Coconut source)
                        _coconut_match_set_name_stepped = _coconut_match_temp_15[0]  #214 (line in Coconut source)
                        if not _coconut_match_kwargs:  #214 (line in Coconut source)
                            _coconut_match_check_1 = True  #214 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_15 is None:  #214 (line in Coconut source)
                        _coconut_match_check_1 = None  #214 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_14, Right, 'Right', 1, ())  #214 (line in Coconut source)
            if _coconut_match_check_1:  #214 (line in Coconut source)
                stepped = _coconut_match_set_name_stepped  #214 (line in Coconut source)

                return _coconut_tail_call_of(proceed)(Right, runExceptC, stepped)  #214 (line in Coconut source)



        if not _coconut_match_check_1:  #211 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _after_except', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #211 (line in Coconut source)




@_coconut_tco  #217 (line in Coconut source)
def runExceptC(p: _C) -> _C:  #217 (line in Coconut source)
    """
    runExceptC :: Monad m => ConduitT i o (ExceptT e m) r -> ConduitT i o m (Either e r)
    """  #220 (line in Coconut source)
    return _coconut_tail_call_of(through)(runExceptT, _after_except, p)  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runExceptC)  #217 (line in Coconut source)


@_coconut_tco  #224 (line in Coconut source)
def exceptC(p: _C) -> _C:  #224 (line in Coconut source)
    """
    exceptC :: Monad m => ConduitT i o m (Either e r) -> ConduitT i o (ExceptT e m) r
    """  #227 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_lifted(p),  #228 (line in Coconut source)
        (lambda r: _Return(r.x) if (isinstance)(r, Right) else _Action(throwError(r.x))))  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(exceptC)  #224 (line in Coconut source)


@_coconut_tco  #233 (line in Coconut source)
def catchExceptC(p: _C, handler: _coconut.typing.Callable[[T.Any], _C]) -> _C:  #233 (line in Coconut source)
    """
    catchExceptC :: Monad m => ConduitT i o (ExceptT e m) r -> (e -> ConduitT i o (ExceptT e m) r) -> ConduitT i o (ExceptT e m) r
    -- handles an error anywhere in p, including after it has yielded
    """  #237 (line in Coconut source)
    if TYPE_CHECKING:  #238 (line in Coconut source)
        _coconut_lambda_8 = (lambda r: (handler(r.x) if (isinstance)(r, Left)  #243 (line in Coconut source)
                else proceed(ident, _coconut_complex_partial(catchExceptC, {1: handler}, 2, ()), r.x)))  #244 (line in Coconut source)
    else:  #238 (line in Coconut source)
        @_coconut_tco  #238 (line in Coconut source)
        def _coconut_lambda_8(r):  #243 (line in Coconut source)
            if (isinstance)(r, Left):  #243 (line in Coconut source)
                return _coconut_tail_call_of(handler)(r.x)  #243 (line in Coconut source)
            return _coconut_tail_call_of(proceed)(ident, _coconut_complex_partial(catchExceptC, {1: handler}, 2, ()), r.x)  #244 (line in Coconut source)

    return _coconut_tail_call_of(through)(  #238 (line in Coconut source)
        lambda m: catchError(  #239 (line in Coconut source)
            (bind)(m, (lambda stepped: pure(Right(stepped)))), lambda err: pure(Left(err))), (  #240 (line in Coconut source)
            ((lambda r: (handler(r.x) if (isinstance)(r, Left)  #243 (line in Coconut source)
            else proceed(ident, _coconut_complex_partial(catchExceptC, {1: handler}, 2, ()), r.x))) if TYPE_CHECKING else _coconut_lambda_8)),  #244 (line in Coconut source)
        p)  #246 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catchExceptC)  #233 (line in Coconut source)


@_coconut_tco  #250 (line in Coconut source)
def runCatchC(p: _C) -> _C:  #250 (line in Coconut source)
    """
    runCatchC :: Monad m => ConduitT i o (CatchT m) r -> ConduitT i o m (Either SomeException r)
    """  #253 (line in Coconut source)
    return _coconut_tail_call_of(through)(  #254 (line in Coconut source)
        runCatchT,  #255 (line in Coconut source)
        lambda tried: _Return(tried) if (isinstance)(tried, Left) else proceed(  #256 (line in Coconut source)
            Right, runCatchC, tried.x),  #257 (line in Coconut source)
        p)  #259 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runCatchC)  #250 (line in Coconut source)


@_coconut_tco  #263 (line in Coconut source)
def catchCatchC(p: _C, handler: _coconut.typing.Callable[[BaseException], _C]) -> _C:  #263 (line in Coconut source)
    """
    catchCatchC :: Monad m => ConduitT i o (CatchT m) r -> (SomeException -> ConduitT i o (CatchT m) r) -> ConduitT i o (CatchT m) r
    """  #266 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_lifted(runCatchC(p)),  #267 (line in Coconut source)
        (lambda tried: handler(tried.x) if (isinstance)(tried, Left) else _Return(tried.x)))  #268 (line in Coconut source)


# The lazy transformers are the same ones:

if not TYPE_CHECKING: _coconut_lazy_annotate_def(catchCatchC)  #263 (line in Coconut source)


stateLC = stateC  #274 (line in Coconut source)
runStateLC = runStateC  #275 (line in Coconut source)
evalStateLC = evalStateC  #276 (line in Coconut source)
execStateLC = execStateC  #277 (line in Coconut source)
writerLC = writerC  #278 (line in Coconut source)
runWriterLC = runWriterC  #279 (line in Coconut source)
execWriterLC = execWriterC  #280 (line in Coconut source)
rwsLC = rwsC  #281 (line in Coconut source)
runRWSLC = runRWSC  #282 (line in Coconut source)
evalRWSLC = evalRWSC  #283 (line in Coconut source)
execRWSLC = execRWSC  #284 (line in Coconut source)


__all__ = [  #287 (line in Coconut source)
    "runStateC",  #288 (line in Coconut source)
    "evalStateC",  #289 (line in Coconut source)
    "execStateC",  #290 (line in Coconut source)
    "stateC",  #291 (line in Coconut source)
    "runReaderC",  #292 (line in Coconut source)
    "readerC",  #293 (line in Coconut source)
    "runWriterC",  #294 (line in Coconut source)
    "execWriterC",  #295 (line in Coconut source)
    "writerC",  #296 (line in Coconut source)
    "runRWSC",  #297 (line in Coconut source)
    "evalRWSC",  #298 (line in Coconut source)
    "execRWSC",  #299 (line in Coconut source)
    "rwsC",  #300 (line in Coconut source)
    "runMaybeC",  #301 (line in Coconut source)
    "maybeC",  #302 (line in Coconut source)
    "runExceptC",  #303 (line in Coconut source)
    "exceptC",  #304 (line in Coconut source)
    "catchExceptC",  #305 (line in Coconut source)
    "runCatchC",  #306 (line in Coconut source)
    "catchCatchC",  #307 (line in Coconut source)
    "stateLC",  #308 (line in Coconut source)
    "runStateLC",  #309 (line in Coconut source)
    "evalStateLC",  #310 (line in Coconut source)
    "execStateLC",  #311 (line in Coconut source)
    "writerLC",  #312 (line in Coconut source)
    "runWriterLC",  #313 (line in Coconut source)
    "execWriterLC",  #314 (line in Coconut source)
    "rwsLC",  #315 (line in Coconut source)
    "runRWSLC",  #316 (line in Coconut source)
    "evalRWSLC",  #317 (line in Coconut source)
    "execRWSLC"]  #318 (line in Coconut source)
