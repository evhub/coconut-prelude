#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4fc748b5

# Compiled with Coconut version 3.4.0-post_dev39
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
    _coconut_header_info = ('3.4.0-post_dev39', '39', True)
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
            _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
            if _coconut_module_name and _coconut_module_name[0].isalpha() and all(c.isalpha() or c.isdigit() for c in _coconut_module_name) and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py")):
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #18 (line in Coconut source)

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
            _coconut_match_check_0 = False  #52 (line in Coconut source)
            if TYPE_CHECKING:  #52 (line in Coconut source)
                _coconut_match_set_name_stepped = _coconut_sentinel  #52 (line in Coconut source)
                _coconut_match_set_name_s2 = _coconut_sentinel  #52 (line in Coconut source)
                stepped = _coconut_sentinel  #52 (line in Coconut source)
                s2 = _coconut_sentinel  #52 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #54 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #52 (line in Coconut source)
            if _coconut_match_args_len == 1:  #52 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #52 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2):  #52 (line in Coconut source)
                    _coconut_match_set_name_stepped = _coconut_match_temp_0[0]  #52 (line in Coconut source)
                    _coconut_match_set_name_s2 = _coconut_match_temp_0[1]  #52 (line in Coconut source)
                    if not _coconut_match_kwargs:  #52 (line in Coconut source)
                        _coconut_match_check_0 = True  #52 (line in Coconut source)
            if _coconut_match_check_0:  #52 (line in Coconut source)
                stepped = _coconut_match_set_name_stepped  #52 (line in Coconut source)
                s2 = _coconut_match_set_name_s2  #52 (line in Coconut source)
            if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #52 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'(def ((stepped, s2)) => proceed(r => (r, s2), runStateC$(s2), stepped)),\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #52 (line in Coconut source)
            if _coconut_match_check_0 is False:  #52 (line in Coconut source)
                raise _coconut_FunctionMatchError('(def ((stepped, s2)) => proceed(r => (r, s2), runStateC$(s2), stepped)),', _coconut_match_args, _coconut_match_kwargs)  #52 (line in Coconut source)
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
            _coconut_match_check_1 = False  #78 (line in Coconut source)
            if TYPE_CHECKING:  #78 (line in Coconut source)
                _coconut_match_set_name_r = _coconut_sentinel  #78 (line in Coconut source)
                _coconut_match_set_name_s2 = _coconut_sentinel  #78 (line in Coconut source)
                r = _coconut_sentinel  #78 (line in Coconut source)
                s2 = _coconut_sentinel  #78 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #79 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #78 (line in Coconut source)
            if _coconut_match_args_len == 1:  #78 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #78 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 2):  #78 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_match_temp_1[0]  #78 (line in Coconut source)
                    _coconut_match_set_name_s2 = _coconut_match_temp_1[1]  #78 (line in Coconut source)
                    if not _coconut_match_kwargs:  #78 (line in Coconut source)
                        _coconut_match_check_1 = True  #78 (line in Coconut source)
            if _coconut_match_check_1:  #78 (line in Coconut source)
                r = _coconut_match_set_name_r  #78 (line in Coconut source)
                s2 = _coconut_match_set_name_s2  #78 (line in Coconut source)
            if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #78 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'_lifted(func(s)) `bind` (def ((r, s2)) => _Action(put(s2)) `bind` const(_Return(r)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #78 (line in Coconut source)
            if _coconut_match_check_1 is False:  #78 (line in Coconut source)
                raise _coconut_FunctionMatchError('_lifted(func(s)) `bind` (def ((r, s2)) => _Action(put(s2)) `bind` const(_Return(r)))', _coconut_match_args, _coconut_match_kwargs)  #78 (line in Coconut source)
            return _coconut_tail_call_of((bind))(_Action(put(s2)), const(_Return(r)))  #79 (line in Coconut source)

        return _coconut_lambda_1  #78 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_Action(get), (lambda s: (bind)(  #78 (line in Coconut source)
        _lifted(func(s)), (_coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: s, )))))))  #79 (line in Coconut source)


# ReaderT:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stateC)  #73 (line in Coconut source)


@_coconut_tco  #86 (line in Coconut source)
def runReaderC(env: T.Any, p: _C) -> _C:  #86 (line in Coconut source)
    """
    runReaderC :: Monad m => i -> ConduitT i o (ReaderT i m) r -> ConduitT i o m r
    """  #89 (line in Coconut source)
    return _coconut_tail_call_of(transPipe)(_coconut_complex_partial(runReaderT, {1: env}, 2, ()), p)  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runReaderC)  #86 (line in Coconut source)


@_coconut_tco  #93 (line in Coconut source)
def readerC(func: _coconut.typing.Callable[[T.Any], _C]) -> _C:  #93 (line in Coconut source)
    """
    readerC :: Monad m => (i -> ConduitT i o m r) -> ConduitT i o (ReaderT i m) r
    """  #96 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_Action(ask), (lambda env: _lifted(func(env))))  #97 (line in Coconut source)


# WriterT:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readerC)  #93 (line in Coconut source)


@_coconut_tco  #103 (line in Coconut source)
def _run_writer(told: T.Any, p: _C) -> _C:  #103 (line in Coconut source)
    if TYPE_CHECKING:  #104 (line in Coconut source)
        _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([(proceed(lambda r: (r, (mappend)(told, w)), _coconut_partial(_run_writer, (mappend)(told, w)), stepped)) for [stepped, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #106 (line in Coconut source)
    else:  #104 (line in Coconut source)
        @_coconut_tco  #104 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #104 (line in Coconut source)
        def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #104 (line in Coconut source)
            _coconut_match_check_2 = False  #104 (line in Coconut source)
            if TYPE_CHECKING:  #104 (line in Coconut source)
                _coconut_match_set_name_stepped = _coconut_sentinel  #104 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_sentinel  #104 (line in Coconut source)
                stepped = _coconut_sentinel  #104 (line in Coconut source)
                w = _coconut_sentinel  #104 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #106 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #104 (line in Coconut source)
            if _coconut_match_args_len == 1:  #104 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #104 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_2) == 2):  #104 (line in Coconut source)
                    _coconut_match_set_name_stepped = _coconut_match_temp_2[0]  #104 (line in Coconut source)
                    _coconut_match_set_name_w = _coconut_match_temp_2[1]  #104 (line in Coconut source)
                    if not _coconut_match_kwargs:  #104 (line in Coconut source)
                        _coconut_match_check_2 = True  #104 (line in Coconut source)
            if _coconut_match_check_2:  #104 (line in Coconut source)
                stepped = _coconut_match_set_name_stepped  #104 (line in Coconut source)
                w = _coconut_match_set_name_w  #104 (line in Coconut source)
            if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #104 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'(def ((stepped, w)) => proceed(r => (r, told `mappend` w), _run_writer$(told `mappend` w), stepped)),\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #104 (line in Coconut source)
            if _coconut_match_check_2 is False:  #104 (line in Coconut source)
                raise _coconut_FunctionMatchError('(def ((stepped, w)) => proceed(r => (r, told `mappend` w), _run_writer$(told `mappend` w), stepped)),', _coconut_match_args, _coconut_match_kwargs)  #104 (line in Coconut source)
            return _coconut_tail_call_of(proceed)(lambda r: (r, (mappend)(told, w)), _coconut_partial(_run_writer, (mappend)(told, w)), stepped)  #106 (line in Coconut source)

    return _coconut_tail_call_of(through)(  #104 (line in Coconut source)
        runWriterT,  #105 (line in Coconut source)
        (((lambda _coconut_lambda_arg_0: ([(proceed(lambda r: (r, (mappend)(told, w)), _coconut_partial(_run_writer, (mappend)(told, w)), stepped)) for [stepped, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2)),  #106 (line in Coconut source)
        p)  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_writer)  #103 (line in Coconut source)


@_coconut_tco  #111 (line in Coconut source)
def runWriterC(p: _C) -> _C:  #111 (line in Coconut source)
    """
    runWriterC :: (Monad m, Monoid w) => ConduitT i o (WriterT w m) r -> ConduitT i o m (r, w)
    """  #114 (line in Coconut source)
    return _coconut_tail_call_of(_run_writer)(mempty, p)  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runWriterC)  #111 (line in Coconut source)


@_coconut_tco  #118 (line in Coconut source)
def execWriterC(p: _C) -> _C:  #118 (line in Coconut source)
    """
    execWriterC :: (Monad m, Monoid w) => ConduitT i o (WriterT w m) r -> ConduitT i o m w
    """  #121 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_coconut.operator.itemgetter((1)), runWriterC(p))  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(execWriterC)  #118 (line in Coconut source)


@_coconut_tco  #125 (line in Coconut source)
def writerC(p: _C) -> _C:  #125 (line in Coconut source)
    """
    writerC :: (Monad m, Monoid w) => ConduitT i o m (r, w) -> ConduitT i o (WriterT w m) r
    """  #128 (line in Coconut source)
    @_coconut_tco  #129 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #129 (line in Coconut source)
    def _coconut_lambda_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #129 (line in Coconut source)
        _coconut_match_check_3 = False  #129 (line in Coconut source)
        if TYPE_CHECKING:  #129 (line in Coconut source)
            _coconut_match_set_name_r = _coconut_sentinel  #129 (line in Coconut source)
            _coconut_match_set_name_w = _coconut_sentinel  #129 (line in Coconut source)
            r = _coconut_sentinel  #129 (line in Coconut source)
            w = _coconut_sentinel  #129 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #129 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #129 (line in Coconut source)
        if _coconut_match_args_len == 1:  #129 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_args[0]  #129 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_3) == 2):  #129 (line in Coconut source)
                _coconut_match_set_name_r = _coconut_match_temp_3[0]  #129 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_match_temp_3[1]  #129 (line in Coconut source)
                if not _coconut_match_kwargs:  #129 (line in Coconut source)
                    _coconut_match_check_3 = True  #129 (line in Coconut source)
        if _coconut_match_check_3:  #129 (line in Coconut source)
            r = _coconut_match_set_name_r  #129 (line in Coconut source)
            w = _coconut_match_set_name_w  #129 (line in Coconut source)
        if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #129 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'_lifted(p) `bind` (def ((r, w)) => _Action(tell(w)) `bind` const(_Return(r)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #129 (line in Coconut source)
        if _coconut_match_check_3 is False:  #129 (line in Coconut source)
            raise _coconut_FunctionMatchError('_lifted(p) `bind` (def ((r, w)) => _Action(tell(w)) `bind` const(_Return(r)))', _coconut_match_args, _coconut_match_kwargs)  #129 (line in Coconut source)
        return _coconut_tail_call_of((bind))(_Action(tell(w)), const(_Return(r)))  #129 (line in Coconut source)

    return _coconut_tail_call_of((bind))(_lifted(p), (_coconut_lambda_3))  #129 (line in Coconut source)


# RWST:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writerC)  #125 (line in Coconut source)


@_coconut_tco  #135 (line in Coconut source)
def _run_rws(env: T.Any, s: T.Any, told: T.Any, p: _C) -> _C:  #135 (line in Coconut source)
    if TYPE_CHECKING:  #136 (line in Coconut source)
        _coconut_lambda_4 = (lambda _coconut_lambda_arg_0: ([(proceed(lambda r: (r, s2, (mappend)(told, w)), _coconut_partial(_run_rws, env, s2, (mappend)(told, w)), stepped)) for  #140 (line in Coconut source)
                [stepped, s2, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #139 (line in Coconut source)
    else:  #136 (line in Coconut source)
        @_coconut_tco  #136 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #136 (line in Coconut source)
        def _coconut_lambda_4(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #136 (line in Coconut source)
            _coconut_match_check_4 = False  #136 (line in Coconut source)
            if TYPE_CHECKING:  #136 (line in Coconut source)
                _coconut_match_set_name_stepped = _coconut_sentinel  #136 (line in Coconut source)
                _coconut_match_set_name_s2 = _coconut_sentinel  #136 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_sentinel  #136 (line in Coconut source)
                stepped = _coconut_sentinel  #136 (line in Coconut source)
                s2 = _coconut_sentinel  #136 (line in Coconut source)
                w = _coconut_sentinel  #136 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #136 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #136 (line in Coconut source)
            if _coconut_match_args_len == 1:  #136 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #136 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_4) == 3):  #136 (line in Coconut source)
                    _coconut_match_set_name_stepped = _coconut_match_temp_4[0]  #136 (line in Coconut source)
                    _coconut_match_set_name_s2 = _coconut_match_temp_4[1]  #136 (line in Coconut source)
                    _coconut_match_set_name_w = _coconut_match_temp_4[2]  #136 (line in Coconut source)
                    if not _coconut_match_kwargs:  #136 (line in Coconut source)
                        _coconut_match_check_4 = True  #136 (line in Coconut source)
            if _coconut_match_check_4:  #136 (line in Coconut source)
                stepped = _coconut_match_set_name_stepped  #136 (line in Coconut source)
                s2 = _coconut_match_set_name_s2  #136 (line in Coconut source)
                w = _coconut_match_set_name_w  #136 (line in Coconut source)
            if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #136 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((stepped, s2, w)) =>\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #136 (line in Coconut source)
            if _coconut_match_check_4 is False:  #136 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((stepped, s2, w)) =>', _coconut_match_args, _coconut_match_kwargs)  #136 (line in Coconut source)
            return _coconut_tail_call_of(proceed)(lambda r: (r, s2, (mappend)(told, w)), _coconut_partial(_run_rws, env, s2, (mappend)(told, w)), stepped)  #140 (line in Coconut source)

    return _coconut_tail_call_of(through)(_coconut_complex_partial(  #136 (line in Coconut source)
        runRWST, {1: env, 2: s}, 3, ()),  #137 (line in Coconut source)
            (((lambda _coconut_lambda_arg_0: ([(proceed(lambda r: (r, s2, (mappend)(told, w)), _coconut_partial(_run_rws, env, s2, (mappend)(told, w)), stepped)) for  #140 (line in Coconut source)
            [stepped, s2, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_4)),  #139 (line in Coconut source)
        p)  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_rws)  #135 (line in Coconut source)


@_coconut_tco  #146 (line in Coconut source)
def runRWSC(env: T.Any, s: T.Any, p: _C) -> _C:  #146 (line in Coconut source)
    """
    runRWSC :: (Monad m, Monoid w) => r -> s -> ConduitT i o (RWST r w s m) d -> ConduitT i o m (d, s, w)
    """  #149 (line in Coconut source)
    return _coconut_tail_call_of(_run_rws)(env, s, mempty, p)  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runRWSC)  #146 (line in Coconut source)


@_coconut_tco  #153 (line in Coconut source)
def evalRWSC(env: T.Any, s: T.Any, p: _C) -> _C:  #153 (line in Coconut source)
    """
    evalRWSC :: (Monad m, Monoid w) => r -> s -> ConduitT i o (RWST r w s m) d -> ConduitT i o m (d, w)
    """  #156 (line in Coconut source)
    if TYPE_CHECKING:  #157 (line in Coconut source)
        _coconut_lambda_5 = (lambda _coconut_lambda_arg_0: ([((r, w)) for [r, _coconut_wildcard, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #157 (line in Coconut source)
    else:  #157 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #157 (line in Coconut source)
        def _coconut_lambda_5(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #157 (line in Coconut source)
            _coconut_match_check_5 = False  #157 (line in Coconut source)
            if TYPE_CHECKING:  #157 (line in Coconut source)
                _coconut_match_set_name_r = _coconut_sentinel  #157 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_sentinel  #157 (line in Coconut source)
                r = _coconut_sentinel  #157 (line in Coconut source)
                w = _coconut_sentinel  #157 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #157 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #157 (line in Coconut source)
            if _coconut_match_args_len == 1:  #157 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #157 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_5) == 3):  #157 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_match_temp_5[0]  #157 (line in Coconut source)
                    _coconut_match_set_name_w = _coconut_match_temp_5[2]  #157 (line in Coconut source)
                    if not _coconut_match_kwargs:  #157 (line in Coconut source)
                        _coconut_match_check_5 = True  #157 (line in Coconut source)
            if _coconut_match_check_5:  #157 (line in Coconut source)
                r = _coconut_match_set_name_r  #157 (line in Coconut source)
                w = _coconut_match_set_name_w  #157 (line in Coconut source)
            if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #157 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'runRWSC(env, s, p) |> fmap$(def ((r, _, w)) => (r, w))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #157 (line in Coconut source)
            if _coconut_match_check_5 is False:  #157 (line in Coconut source)
                raise _coconut_FunctionMatchError('runRWSC(env, s, p) |> fmap$(def ((r, _, w)) => (r, w))', _coconut_match_args, _coconut_match_kwargs)  #157 (line in Coconut source)
            return (r, w)  #157 (line in Coconut source)

    return _coconut_tail_call_of((fmap))(((lambda _coconut_lambda_arg_0: ([((r, w)) for [r, _coconut_wildcard, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_5), runRWSC(env, s, p))  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(evalRWSC)  #153 (line in Coconut source)


@_coconut_tco  #160 (line in Coconut source)
def execRWSC(env: T.Any, s: T.Any, p: _C) -> _C:  #160 (line in Coconut source)
    """
    execRWSC :: (Monad m, Monoid w) => r -> s -> ConduitT i o (RWST r w s m) d -> ConduitT i o m (s, w)
    """  #163 (line in Coconut source)
    if TYPE_CHECKING:  #164 (line in Coconut source)
        _coconut_lambda_6 = (lambda _coconut_lambda_arg_0: ([((s2, w)) for [_coconut_wildcard, s2, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #164 (line in Coconut source)
    else:  #164 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #164 (line in Coconut source)
        def _coconut_lambda_6(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #164 (line in Coconut source)
            _coconut_match_check_6 = False  #164 (line in Coconut source)
            if TYPE_CHECKING:  #164 (line in Coconut source)
                _coconut_match_set_name_s2 = _coconut_sentinel  #164 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_sentinel  #164 (line in Coconut source)
                s2 = _coconut_sentinel  #164 (line in Coconut source)
                w = _coconut_sentinel  #164 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #164 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #164 (line in Coconut source)
            if _coconut_match_args_len == 1:  #164 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #164 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_6) == 3):  #164 (line in Coconut source)
                    _coconut_match_set_name_s2 = _coconut_match_temp_6[1]  #164 (line in Coconut source)
                    _coconut_match_set_name_w = _coconut_match_temp_6[2]  #164 (line in Coconut source)
                    if not _coconut_match_kwargs:  #164 (line in Coconut source)
                        _coconut_match_check_6 = True  #164 (line in Coconut source)
            if _coconut_match_check_6:  #164 (line in Coconut source)
                s2 = _coconut_match_set_name_s2  #164 (line in Coconut source)
                w = _coconut_match_set_name_w  #164 (line in Coconut source)
            if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #164 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'runRWSC(env, s, p) |> fmap$(def ((_, s2, w)) => (s2, w))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #164 (line in Coconut source)
            if _coconut_match_check_6 is False:  #164 (line in Coconut source)
                raise _coconut_FunctionMatchError('runRWSC(env, s, p) |> fmap$(def ((_, s2, w)) => (s2, w))', _coconut_match_args, _coconut_match_kwargs)  #164 (line in Coconut source)
            return (s2, w)  #164 (line in Coconut source)

    return _coconut_tail_call_of((fmap))(((lambda _coconut_lambda_arg_0: ([((s2, w)) for [_coconut_wildcard, s2, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_6), runRWSC(env, s, p))  #164 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(execRWSC)  #160 (line in Coconut source)


@_coconut_tco  #167 (line in Coconut source)
def rwsC(func: _coconut.typing.Callable[[T.Any, T.Any], _C]) -> _C:  #167 (line in Coconut source)
    """
    rwsC :: (Monad m, Monoid w) => (r -> s -> ConduitT i o m (a, s, w)) -> ConduitT i o (RWST r w s m) a
    """  #170 (line in Coconut source)
    def _coconut_lambda_builder_1(_coconut_lambda_locals_1, _coconut_lambda_refs_1):  #171 (line in Coconut source)
        if TYPE_CHECKING:  #171 (line in Coconut source)
            env = s = _coconut.typing.cast(_coconut.typing.Any, None)  #171 (line in Coconut source)
        else:  #171 (line in Coconut source)
            try: env = _coconut_lambda_locals_1['env'] if 'env' in _coconut_lambda_locals_1 else _coconut_lambda_refs_1()[0]()  #171 (line in Coconut source)
            except _coconut.NameError: pass  #171 (line in Coconut source)
            try: s = _coconut_lambda_locals_1['s'] if 's' in _coconut_lambda_locals_1 else _coconut_lambda_refs_1()[1]()  #171 (line in Coconut source)
            except _coconut.NameError: pass  #171 (line in Coconut source)
        @_coconut_tco  #171 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #171 (line in Coconut source)
        def _coconut_lambda_7(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #171 (line in Coconut source)
            _coconut_match_check_7 = False  #171 (line in Coconut source)
            if TYPE_CHECKING:  #171 (line in Coconut source)
                _coconut_match_set_name_r = _coconut_sentinel  #171 (line in Coconut source)
                _coconut_match_set_name_s2 = _coconut_sentinel  #171 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_sentinel  #171 (line in Coconut source)
                r = _coconut_sentinel  #171 (line in Coconut source)
                s2 = _coconut_sentinel  #171 (line in Coconut source)
                w = _coconut_sentinel  #171 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #171 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #171 (line in Coconut source)
            if _coconut_match_args_len == 1:  #171 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0]  #171 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_7) == 3):  #171 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_match_temp_7[0]  #171 (line in Coconut source)
                    _coconut_match_set_name_s2 = _coconut_match_temp_7[1]  #171 (line in Coconut source)
                    _coconut_match_set_name_w = _coconut_match_temp_7[2]  #171 (line in Coconut source)
                    if not _coconut_match_kwargs:  #171 (line in Coconut source)
                        _coconut_match_check_7 = True  #171 (line in Coconut source)
            if _coconut_match_check_7:  #171 (line in Coconut source)
                r = _coconut_match_set_name_r  #171 (line in Coconut source)
                s2 = _coconut_match_set_name_s2  #171 (line in Coconut source)
                w = _coconut_match_set_name_w  #171 (line in Coconut source)
            if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #171 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'_lifted(func(env, s)) `bind` (def ((r, s2, w)) => (\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #171 (line in Coconut source)
            if _coconut_match_check_7 is False:  #171 (line in Coconut source)
                raise _coconut_FunctionMatchError('_lifted(func(env, s)) `bind` (def ((r, s2, w)) => (', _coconut_match_args, _coconut_match_kwargs)  #171 (line in Coconut source)
            return _coconut_tail_call_of((bind))(_Action(put(s2)), (lambda _: (bind)(_Action(tell(w)), const(_Return(r)))))  #173 (line in Coconut source)

        return _coconut_lambda_7  #171 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_Action(ask), (lambda env: (bind)(_Action(get), (lambda s: (bind)(  #171 (line in Coconut source)
        _lifted(func(env, s)), (_coconut_lambda_builder_1(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: env, lambda: s, )))))))))  #172 (line in Coconut source)


# MaybeT and ExceptT:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rwsC)  #167 (line in Coconut source)


if TYPE_CHECKING:  #181 (line in Coconut source)
    @_coconut_tco  #181 (line in Coconut source)
    def _after_maybe(stepped: Maybe[T.Any]) -> _C:  #181 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #181 (line in Coconut source)
            if _coconut.isinstance(stepped, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(stepped, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #181 (line in Coconut source)
                pass  #181 (line in Coconut source)
            else:  #181 (line in Coconut source)
                _coconut.match_must_be_total(stepped)  #181 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #183 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #184 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #183 (line in Coconut source)
        if _coconut.is_instance(stepped, _coconut_case_instance_0):  #183 (line in Coconut source)
            return _Return(nothing)  #183 (line in Coconut source)
        if _coconut.isinstance(stepped, Just):  #184 (line in Coconut source)
            _coconut_case_stepped_0 = _coconut.fields_of(Just)(stepped)[0]  #184 (line in Coconut source)
            return proceed(Just, runMaybeC, _coconut_case_stepped_0)  #184 (line in Coconut source)


        raise _coconut.NotImplementedError  #181 (line in Coconut source)
else:  #181 (line in Coconut source)
    @_coconut_tco  #181 (line in Coconut source)
    @_coconut_match_params('1 stepped', {"stepped": 'Maybe[T.Any]', "return": '_C'})  #182 (line in Coconut source)
    def _after_maybe(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #181 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #181 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #181 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #181 (line in Coconut source)
        if not _coconut_match_check_8:  #183 (line in Coconut source)
            if _coconut_match_args_len == 1:  #183 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #183 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, Nothing):  #183 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #183 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #183 (line in Coconut source)
                        if not _coconut_match_kwargs:  #183 (line in Coconut source)
                            _coconut_match_check_8 = True  #183 (line in Coconut source)
            if _coconut_match_check_8:  #183 (line in Coconut source)

                return _coconut_tail_call_of(_Return)(nothing)  #183 (line in Coconut source)

        if not _coconut_match_check_8:  #184 (line in Coconut source)
            if _coconut_match_args_len == 1:  #184 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #184 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, Just):  #184 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, Just, 'Just', 1)  # type: _coconut_matched_fields  #184 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #184 (line in Coconut source)
                        _coconut_match_set_name_stepped = _coconut_match_temp_11[0]  #184 (line in Coconut source)
                        if not _coconut_match_kwargs:  #184 (line in Coconut source)
                            _coconut_match_check_8 = True  #184 (line in Coconut source)
            if _coconut_match_check_8:  #184 (line in Coconut source)
                stepped = _coconut_match_set_name_stepped  #184 (line in Coconut source)

                return _coconut_tail_call_of(proceed)(Just, runMaybeC, stepped)  #184 (line in Coconut source)



        if _coconut_match_check_8 is False:  #181 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _after_maybe:', _coconut_match_args, _coconut_match_kwargs)  #181 (line in Coconut source)




@_coconut_tco  #187 (line in Coconut source)
def runMaybeC(p: _C) -> _C:  #187 (line in Coconut source)
    """
    runMaybeC :: Monad m => ConduitT i o (MaybeT m) r -> ConduitT i o m (Maybe r)
    """  #190 (line in Coconut source)
    return _coconut_tail_call_of(through)(runMaybeT, _after_maybe, p)  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runMaybeC)  #187 (line in Coconut source)


@_coconut_tco  #194 (line in Coconut source)
def maybeC(p: _C) -> _C:  #194 (line in Coconut source)
    """
    maybeC :: Monad m => ConduitT i o m (Maybe r) -> ConduitT i o (MaybeT m) r
    """  #197 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_lifted(p), (lambda m: _Action(MaybeT(pure(m)))))  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maybeC)  #194 (line in Coconut source)


if TYPE_CHECKING:  #201 (line in Coconut source)
    @_coconut_tco  #201 (line in Coconut source)
    def _after_except(stepped: Either[T.Any, T.Any]) -> _C:  #201 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #201 (line in Coconut source)
            if _coconut.isinstance(stepped, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(stepped, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #201 (line in Coconut source)
                pass  #201 (line in Coconut source)
            else:  #201 (line in Coconut source)
                _coconut.match_must_be_total(stepped)  #201 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #203 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #204 (line in Coconut source)
        if _coconut.isinstance(stepped, Left):  #203 (line in Coconut source)
            err = _coconut.fields_of(Left)(stepped)[0]  #203 (line in Coconut source)
            return _Return(Left(err))  #203 (line in Coconut source)
        if _coconut.isinstance(stepped, Right):  #204 (line in Coconut source)
            _coconut_case_stepped_1 = _coconut.fields_of(Right)(stepped)[0]  #204 (line in Coconut source)
            return proceed(Right, runExceptC, _coconut_case_stepped_1)  #204 (line in Coconut source)


        raise _coconut.NotImplementedError  #201 (line in Coconut source)
else:  #201 (line in Coconut source)
    @_coconut_tco  #201 (line in Coconut source)
    @_coconut_match_params('1 stepped', {"stepped": 'Either[T.Any, T.Any]', "return": '_C'})  #202 (line in Coconut source)
    def _after_except(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #201 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #201 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #201 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #201 (line in Coconut source)
        if not _coconut_match_check_9:  #203 (line in Coconut source)
            if _coconut_match_args_len == 1:  #203 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #203 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, Left):  #203 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, Left, 'Left', 1)  # type: _coconut_matched_fields  #203 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #203 (line in Coconut source)
                        _coconut_match_set_name_err = _coconut_match_temp_13[0]  #203 (line in Coconut source)
                        if not _coconut_match_kwargs:  #203 (line in Coconut source)
                            _coconut_match_check_9 = True  #203 (line in Coconut source)
            if _coconut_match_check_9:  #203 (line in Coconut source)
                err = _coconut_match_set_name_err  #203 (line in Coconut source)

                return _coconut_tail_call_of(_Return)(Left(err))  #203 (line in Coconut source)

        if not _coconut_match_check_9:  #204 (line in Coconut source)
            if _coconut_match_args_len == 1:  #204 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0]  #204 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, Right):  #204 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, Right, 'Right', 1)  # type: _coconut_matched_fields  #204 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #204 (line in Coconut source)
                        _coconut_match_set_name_stepped = _coconut_match_temp_15[0]  #204 (line in Coconut source)
                        if not _coconut_match_kwargs:  #204 (line in Coconut source)
                            _coconut_match_check_9 = True  #204 (line in Coconut source)
            if _coconut_match_check_9:  #204 (line in Coconut source)
                stepped = _coconut_match_set_name_stepped  #204 (line in Coconut source)

                return _coconut_tail_call_of(proceed)(Right, runExceptC, stepped)  #204 (line in Coconut source)



        if _coconut_match_check_9 is False:  #201 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _after_except:', _coconut_match_args, _coconut_match_kwargs)  #201 (line in Coconut source)




@_coconut_tco  #207 (line in Coconut source)
def runExceptC(p: _C) -> _C:  #207 (line in Coconut source)
    """
    runExceptC :: Monad m => ConduitT i o (ExceptT e m) r -> ConduitT i o m (Either e r)
    """  #210 (line in Coconut source)
    return _coconut_tail_call_of(through)(runExceptT, _after_except, p)  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runExceptC)  #207 (line in Coconut source)


@_coconut_tco  #214 (line in Coconut source)
def exceptC(p: _C) -> _C:  #214 (line in Coconut source)
    """
    exceptC :: Monad m => ConduitT i o m (Either e r) -> ConduitT i o (ExceptT e m) r
    """  #217 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_lifted(p),  #218 (line in Coconut source)
        (lambda r: _Return(r.x) if (isinstance)(r, Right) else _Action(throwError(r.x))))  #219 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(exceptC)  #214 (line in Coconut source)


@_coconut_tco  #223 (line in Coconut source)
def catchExceptC(p: _C, handler: _coconut.typing.Callable[[T.Any], _C]) -> _C:  #223 (line in Coconut source)
    """
    catchExceptC :: Monad m => ConduitT i o (ExceptT e m) r -> (e -> ConduitT i o (ExceptT e m) r) -> ConduitT i o (ExceptT e m) r
    -- handles an error anywhere in p, including after it has yielded
    """  #227 (line in Coconut source)
    if TYPE_CHECKING:  #228 (line in Coconut source)
        _coconut_lambda_8 = (lambda r: (handler(r.x) if (isinstance)(r, Left)  #233 (line in Coconut source)
                else proceed(ident, _coconut_complex_partial(catchExceptC, {1: handler}, 2, ()), r.x)))  #234 (line in Coconut source)
    else:  #228 (line in Coconut source)
        @_coconut_tco  #228 (line in Coconut source)
        def _coconut_lambda_8(r):  #233 (line in Coconut source)
            if (isinstance)(r, Left):  #233 (line in Coconut source)
                return _coconut_tail_call_of(handler)(r.x)  #233 (line in Coconut source)
            return _coconut_tail_call_of(proceed)(ident, _coconut_complex_partial(catchExceptC, {1: handler}, 2, ()), r.x)  #234 (line in Coconut source)

    return _coconut_tail_call_of(through)(  #228 (line in Coconut source)
        lambda m: catchError(  #229 (line in Coconut source)
            (bind)(m, (lambda stepped: pure(Right(stepped)))), lambda err: pure(Left(err))), (  #230 (line in Coconut source)
            ((lambda r: (handler(r.x) if (isinstance)(r, Left)  #233 (line in Coconut source)
            else proceed(ident, _coconut_complex_partial(catchExceptC, {1: handler}, 2, ()), r.x))) if TYPE_CHECKING else _coconut_lambda_8)),  #234 (line in Coconut source)
        p)  #236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catchExceptC)  #223 (line in Coconut source)


@_coconut_tco  #240 (line in Coconut source)
def runCatchC(p: _C) -> _C:  #240 (line in Coconut source)
    """
    runCatchC :: Monad m => ConduitT i o (CatchT m) r -> ConduitT i o m (Either SomeException r)
    """  #243 (line in Coconut source)
    return _coconut_tail_call_of(through)(  #244 (line in Coconut source)
        runCatchT,  #245 (line in Coconut source)
        lambda tried: _Return(tried) if (isinstance)(tried, Left) else proceed(  #246 (line in Coconut source)
            Right, runCatchC, tried.x),  #247 (line in Coconut source)
        p)  #249 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runCatchC)  #240 (line in Coconut source)


@_coconut_tco  #253 (line in Coconut source)
def catchCatchC(p: _C, handler: _coconut.typing.Callable[[BaseException], _C]) -> _C:  #253 (line in Coconut source)
    """
    catchCatchC :: Monad m => ConduitT i o (CatchT m) r -> (SomeException -> ConduitT i o (CatchT m) r) -> ConduitT i o (CatchT m) r
    """  #256 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_lifted(runCatchC(p)),  #257 (line in Coconut source)
        (lambda tried: handler(tried.x) if (isinstance)(tried, Left) else _Return(tried.x)))  #258 (line in Coconut source)


# The lazy transformers are the same ones:

if not TYPE_CHECKING: _coconut_lazy_annotate_def(catchCatchC)  #253 (line in Coconut source)


stateLC = stateC  #264 (line in Coconut source)
runStateLC = runStateC  #265 (line in Coconut source)
evalStateLC = evalStateC  #266 (line in Coconut source)
execStateLC = execStateC  #267 (line in Coconut source)
writerLC = writerC  #268 (line in Coconut source)
runWriterLC = runWriterC  #269 (line in Coconut source)
execWriterLC = execWriterC  #270 (line in Coconut source)
rwsLC = rwsC  #271 (line in Coconut source)
runRWSLC = runRWSC  #272 (line in Coconut source)
evalRWSLC = evalRWSC  #273 (line in Coconut source)
execRWSLC = execRWSC  #274 (line in Coconut source)


__all__ = [  #277 (line in Coconut source)
    "runStateC",  #278 (line in Coconut source)
    "evalStateC",  #279 (line in Coconut source)
    "execStateC",  #280 (line in Coconut source)
    "stateC",  #281 (line in Coconut source)
    "runReaderC",  #282 (line in Coconut source)
    "readerC",  #283 (line in Coconut source)
    "runWriterC",  #284 (line in Coconut source)
    "execWriterC",  #285 (line in Coconut source)
    "writerC",  #286 (line in Coconut source)
    "runRWSC",  #287 (line in Coconut source)
    "evalRWSC",  #288 (line in Coconut source)
    "execRWSC",  #289 (line in Coconut source)
    "rwsC",  #290 (line in Coconut source)
    "runMaybeC",  #291 (line in Coconut source)
    "maybeC",  #292 (line in Coconut source)
    "runExceptC",  #293 (line in Coconut source)
    "exceptC",  #294 (line in Coconut source)
    "catchExceptC",  #295 (line in Coconut source)
    "runCatchC",  #296 (line in Coconut source)
    "catchCatchC",  #297 (line in Coconut source)
    "stateLC",  #298 (line in Coconut source)
    "runStateLC",  #299 (line in Coconut source)
    "evalStateLC",  #300 (line in Coconut source)
    "execStateLC",  #301 (line in Coconut source)
    "writerLC",  #302 (line in Coconut source)
    "runWriterLC",  #303 (line in Coconut source)
    "execWriterLC",  #304 (line in Coconut source)
    "rwsLC",  #305 (line in Coconut source)
    "runRWSLC",  #306 (line in Coconut source)
    "evalRWSLC",  #307 (line in Coconut source)
    "execRWSLC"]  #308 (line in Coconut source)
