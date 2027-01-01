#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xfc4000f7

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../../prelude-source/System/IO/Streams/Concurrent.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
System.IO.Streams.Concurrent (the io-streams package): streams between threads.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

from prelude.base.foldable import mapM_  #7 (line in Coconut source)
from prelude.base.io import IO  #8 (line in Coconut source)
from prelude.base.types import Either  #9 (line in Coconut source)
from prelude.base.types import Just  #9 (line in Coconut source)
from prelude.base.types import Left  #9 (line in Coconut source)
from prelude.base.types import Maybe  #9 (line in Coconut source)
from prelude.base.types import Right  #9 (line in Coconut source)
from prelude.base.types import Unit  #9 (line in Coconut source)
from prelude.base.types import nothing  #9 (line in Coconut source)
from prelude.Control.Concurrent import forkIO  #10 (line in Coconut source)
from prelude.Control.Concurrent.Chan import Chan  #11 (line in Coconut source)
from prelude.Control.Concurrent.Chan import newChan  #11 (line in Coconut source)
from prelude.Control.Concurrent.Chan import readChan  #11 (line in Coconut source)
from prelude.Control.Concurrent.Chan import writeChan  #11 (line in Coconut source)
from prelude.Control.Concurrent.MVar import MVar  #12 (line in Coconut source)
from prelude.Control.Concurrent.MVar import newEmptyMVar  #12 (line in Coconut source)
from prelude.Control.Concurrent.MVar import putMVar  #12 (line in Coconut source)
from prelude.Control.Concurrent.MVar import takeMVar  #12 (line in Coconut source)
from prelude.Control.Exception import mask  #13 (line in Coconut source)
from prelude.Control.Exception import throwIO  #13 (line in Coconut source)
from prelude.Control.Exception import try_  #13 (line in Coconut source)
from prelude.Control.Monad import when  #14 (line in Coconut source)
from prelude.Data.IORef import IORef  #15 (line in Coconut source)
from prelude.Data.IORef import atomicModifyIORef  #15 (line in Coconut source)
from prelude.Data.IORef import newIORef  #15 (line in Coconut source)
from prelude.System.IO.Streams.Internal import InputStream  #16 (line in Coconut source)
from prelude.System.IO.Streams.Internal import OutputStream  #16 (line in Coconut source)
from prelude.System.IO.Streams.Internal import makeInputStream  #16 (line in Coconut source)
from prelude.System.IO.Streams.Internal import makeOutputStream  #16 (line in Coconut source)
from prelude.System.IO.Streams.Internal import nullInput  #16 (line in Coconut source)
from prelude.System.IO.Streams.Internal import read  #16 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #21 (line in Coconut source)

@_coconut_tco  #25 (line in Coconut source)
def inputToChan(stream: InputStream[_coconut_typevar_A_0], chan: Chan[Maybe[_coconut_typevar_A_0]]) -> IO[Unit]:  #21 (line in Coconut source)
    """
    inputToChan :: InputStream a -> Chan (Maybe a) -> IO ()
    -- writes all of a stream to a channel, and its end
    """  #25 (line in Coconut source)
    return _coconut_tail_call_of(read(stream).__bind__)(lambda x: writeChan(chan, x).__bind__(  #26 (line in Coconut source)
        lambda _: when(x != nothing, inputToChan(stream, chan))))  #27 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inputToChan)  #21 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #31 (line in Coconut source)

@_coconut_tco  #34 (line in Coconut source)
def chanToInput(chan: Chan[Maybe[_coconut_typevar_A_1]]) -> IO[InputStream[_coconut_typevar_A_1]]:  #31 (line in Coconut source)
    """
    chanToInput :: Chan (Maybe a) -> IO (InputStream a)
    """  #34 (line in Coconut source)
    return _coconut_tail_call_of(makeInputStream)(readChan(chan))  #35 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chanToInput)  #31 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #38 (line in Coconut source)

@_coconut_tco  #41 (line in Coconut source)
def chanToOutput(chan: Chan[Maybe[_coconut_typevar_A_2]]) -> IO[OutputStream[_coconut_typevar_A_2]]:  #38 (line in Coconut source)
    """
    chanToOutput :: Chan (Maybe a) -> IO (OutputStream a)
    """  #41 (line in Coconut source)
    return _coconut_tail_call_of(makeOutputStream)(_coconut_partial(writeChan, chan))  #42 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chanToOutput)  #38 (line in Coconut source)


@_coconut_tco  #45 (line in Coconut source)
def makeChanPipe() -> IO[(_coconut.typing.Tuple[InputStream[T.Any], OutputStream[T.Any]])]:  #45 (line in Coconut source)
    """
    makeChanPipe :: IO (InputStream a, OutputStream a)
    -- what's written to one can be read from the other
    """  #49 (line in Coconut source)
    return _coconut_tail_call_of(newChan.__bind__)(lambda chan: chanToInput(chan).__bind__(  #50 (line in Coconut source)
        lambda source: chanToOutput(chan).__fmap__(lambda sink: (source, sink))))  #51 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeChanPipe)  #45 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #55 (line in Coconut source)

@_coconut_tco  #62 (line in Coconut source)
def concurrentMerge(streams: _coconut.typing.Iterable[InputStream[_coconut_typevar_A_3]]) -> IO[InputStream[_coconut_typevar_A_3]]:  #55 (line in Coconut source)
    """
    concurrentMerge :: [InputStream a] -> IO (InputStream a)
    -- reads streams in a thread for each, and gives whatever comes first. An
    --  exception from one of them is thrown to what reads the result, after
    --  which there are only the others. (Haskell's goes on reading the one
    --  that failed, for as long as it does.)
    """  #62 (line in Coconut source)
    return _coconut_tail_call_of(_merged)(tuple(streams))  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(concurrentMerge)  #55 (line in Coconut source)


if TYPE_CHECKING:  #66 (line in Coconut source)
    @_coconut_tco  #66 (line in Coconut source)
    def _merged(streams: T.Tuple[InputStream[T.Any], ...]) -> IO[InputStream[T.Any]]:  #66 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((streams,)))  #68 (line in Coconut source)
        if _coconut.isinstance(streams, _coconut.abc.Sequence) and _coconut.len(streams) == 0:  #68 (line in Coconut source)
            return nullInput()  #68 (line in Coconut source)
        return newEmptyMVar.__bind__(lambda results: newIORef(len(streams)).__bind__(  #69 (line in Coconut source)
            lambda left: mask(lambda restore: (  #70 (line in Coconut source)
                mapM_((lambda stream: forkIO(_produce(restore, results, stream))), streams)  #71 (line in Coconut source)
            )).__bind__(lambda _: makeInputStream(_next_of(results, left)))))  #72 (line in Coconut source)


else:  #66 (line in Coconut source)
    @_coconut_tco  #66 (line in Coconut source)
    @_coconut_match_params('0 streams', {"streams": 'T.Tuple[InputStream[T.Any], ...]', "return": 'IO[InputStream[T.Any]]'})  #66 (line in Coconut source)
    def _merged(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #66 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #66 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #66 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #66 (line in Coconut source)
        if not _coconut_match_check_0:  #68 (line in Coconut source)
            if _coconut_match_args_len == 1:  #68 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #68 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 0):  #68 (line in Coconut source)
                    if not _coconut_match_kwargs:  #68 (line in Coconut source)
                        _coconut_match_check_0 = True  #68 (line in Coconut source)
            if _coconut_match_check_0:  #68 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #68 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(())\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #68 (line in Coconut source)

                return _coconut_tail_call_of(nullInput)()  #68 (line in Coconut source)

        if not _coconut_match_check_0:  #69 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("streams" in _coconut_match_kwargs)):  #69 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("streams")  #69 (line in Coconut source)
                _coconut_match_set_name_streams = _coconut_match_temp_1  #69 (line in Coconut source)
                if not _coconut_match_kwargs:  #69 (line in Coconut source)
                    _coconut_match_check_0 = True  #69 (line in Coconut source)
            if _coconut_match_check_0:  #69 (line in Coconut source)
                streams = _coconut_match_set_name_streams  #69 (line in Coconut source)

                return _coconut_tail_call_of(newEmptyMVar.__bind__)(lambda results: newIORef(len(streams)).__bind__(  #69 (line in Coconut source)
                    lambda left: mask(lambda restore: (  #70 (line in Coconut source)
                        mapM_((lambda stream: forkIO(_produce(restore, results, stream))), streams)  #71 (line in Coconut source)
                    )).__bind__(lambda _: makeInputStream(_next_of(results, left)))))  #72 (line in Coconut source)



        if _coconut_match_check_0 is False:  #66 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _merged', _coconut_match_args, _coconut_match_kwargs)  #66 (line in Coconut source)




@_coconut_tco  #76 (line in Coconut source)
def _produce(  #76 (line in Coconut source)
    restore: T.Any,  #77 (line in Coconut source)
    results: MVar[T.Any],  #78 (line in Coconut source)
    stream: InputStream[T.Any]  #79 (line in Coconut source)
    ) -> IO[Unit]:  #80 (line in Coconut source)
    return _coconut_tail_call_of(try_(restore(read(stream)), BaseException).__bind__)(  #81 (line in Coconut source)
        lambda x: putMVar(results, x).__bind__(lambda _: _go_on(restore, results, stream, x)))  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_produce)  #76 (line in Coconut source)


if TYPE_CHECKING:  #86 (line in Coconut source)
    @_coconut_tco  #86 (line in Coconut source)
    def _go_on(restore: T.Any, results: MVar[T.Any], stream: InputStream[T.Any], x: Either[BaseException, Maybe[T.Any]]) -> IO[Unit]:  #86 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #93 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #93 (line in Coconut source)
        if _coconut.isinstance(x, Right) and _coconut.bool():  #93 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(x))[0]  #93 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Just)  #93 (line in Coconut source)
            return _produce(restore, results, stream)  #93 (line in Coconut source)
        return IO(lambda: ())  #94 (line in Coconut source)


else:  #86 (line in Coconut source)
    @_coconut_tco  #86 (line in Coconut source)
    @_coconut_match_params('4 restore, results, stream, x', {"restore": 'T.Any', "results": 'MVar[T.Any]', "stream": 'InputStream[T.Any]', "x": 'Either[BaseException, Maybe[T.Any]]', "return": 'IO[Unit]'})  #86 (line in Coconut source)
    def _go_on(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #86 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #86 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #86 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #86 (line in Coconut source)
        if not _coconut_match_check_1:  #93 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("restore" not in _coconut_match_kwargs) and ("results" not in _coconut_match_kwargs) and ("stream" not in _coconut_match_kwargs):  #93 (line in Coconut source)
                _coconut_match_set_name_restore = _coconut_match_args[0]  #93 (line in Coconut source)
                _coconut_match_set_name_results = _coconut_match_args[1]  #93 (line in Coconut source)
                _coconut_match_set_name_stream = _coconut_match_args[2]  #93 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[3]  #93 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #93 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Right, 'Right', 1)  # type: _coconut_matched_fields  #93 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #93 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_temp_3[0]  #93 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_4, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #93 (line in Coconut source)
                            _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Just, 'Just', 1)  # type: _coconut_matched_fields  #93 (line in Coconut source)
                            if _coconut_match_temp_5 is not None:  #93 (line in Coconut source)
                                if not _coconut_match_kwargs:  #93 (line in Coconut source)
                                    _coconut_match_check_1 = True  #93 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #93 (line in Coconut source)
                                _coconut_match_check_1 = None  #93 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_4, Just, 'Just', 1, ())  #93 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #93 (line in Coconut source)
                        _coconut_match_check_1 = None  #93 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, Right, 'Right', 1, ())  #93 (line in Coconut source)
            if _coconut_match_check_1:  #93 (line in Coconut source)
                restore = _coconut_match_set_name_restore  #93 (line in Coconut source)
                results = _coconut_match_set_name_results  #93 (line in Coconut source)
                stream = _coconut_match_set_name_stream  #93 (line in Coconut source)

                return _coconut_tail_call_of(_produce)(restore, results, stream)  #93 (line in Coconut source)

        if not _coconut_match_check_1:  #94 (line in Coconut source)
            if _coconut_match_args_len == 4:  #94 (line in Coconut source)
                if not _coconut_match_kwargs:  #94 (line in Coconut source)
                    _coconut_match_check_1 = True  #94 (line in Coconut source)
            if _coconut_match_check_1:  #94 (line in Coconut source)

                return _coconut_tail_call_of(IO)(lambda: ())  #94 (line in Coconut source)



        if not _coconut_match_check_1:  #86 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _go_on', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_0)  #86 (line in Coconut source)




@_coconut_tco  #97 (line in Coconut source)
def _next_of(results: MVar[T.Any], left: IORef[int]) -> IO[Maybe[T.Any]]:  #97 (line in Coconut source)
    return _coconut_tail_call_of(takeMVar(results).__bind__)(_coconut_partial(_received, results, left))  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_next_of)  #97 (line in Coconut source)


if TYPE_CHECKING:  #101 (line in Coconut source)
    @_coconut_tco  #101 (line in Coconut source)
    def _received(results: MVar[T.Any], left: IORef[int], x: Either[BaseException, Maybe[T.Any]]) -> IO[Maybe[T.Any]]:  #101 (line in Coconut source)

        _coconut_case_fields_2 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #107 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #107 (line in Coconut source)
        if _coconut.isinstance(x, Right) and _coconut.bool():  #107 (line in Coconut source)
            _coconut_case_item_1 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(x))[0]  #107 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, Just)  #107 (line in Coconut source)
            _coconut_case_x_0 = _coconut_case_item_1  #107 (line in Coconut source)
            return IO(lambda: _coconut_case_x_0)  #107 (line in Coconut source)
        _coconut_case_x_1 = _coconut_sentinel  #108 (line in Coconut source)
        return atomicModifyIORef(left, lambda n: (n - 1, n - 1)).__bind__(  #108 (line in Coconut source)
            lambda n: _after_one(results, left, _coconut_case_x_1, n))  #109 (line in Coconut source)


else:  #101 (line in Coconut source)
    @_coconut_tco  #101 (line in Coconut source)
    @_coconut_match_params('0 results, left, x', {"results": 'MVar[T.Any]', "left": 'IORef[int]', "x": 'Either[BaseException, Maybe[T.Any]]', "return": 'IO[Maybe[T.Any]]'})  #101 (line in Coconut source)
    def _received(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #101 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #101 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #101 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #101 (line in Coconut source)
        if not _coconut_match_check_2:  #107 (line in Coconut source)
            if _coconut_match_args_len == 3:  #107 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[2]  #107 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #107 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Right, 'Right', 1)  # type: _coconut_matched_fields  #107 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #107 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_7[0]  #107 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_temp_7[0]  #107 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_8, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #107 (line in Coconut source)
                            _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, Just, 'Just', 1)  # type: _coconut_matched_fields  #107 (line in Coconut source)
                            if _coconut_match_temp_9 is not None:  #107 (line in Coconut source)
                                if not _coconut_match_kwargs:  #107 (line in Coconut source)
                                    _coconut_match_check_2 = True  #107 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #107 (line in Coconut source)
                                _coconut_match_check_2 = None  #107 (line in Coconut source)
                                _coconut_match_left_out_1 = (_coconut_match_temp_8, Just, 'Just', 1, ())  #107 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #107 (line in Coconut source)
                        _coconut_match_check_2 = None  #107 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_6, Right, 'Right', 1, ())  #107 (line in Coconut source)
            if _coconut_match_check_2:  #107 (line in Coconut source)
                x = _coconut_match_set_name_x  #107 (line in Coconut source)

                return _coconut_tail_call_of(IO)(lambda: x)  #107 (line in Coconut source)

        if not _coconut_match_check_2:  #108 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("results" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("left" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #108 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("results")  #108 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("left")  #108 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #108 (line in Coconut source)
                _coconut_match_set_name_results = _coconut_match_temp_10  #108 (line in Coconut source)
                _coconut_match_set_name_left = _coconut_match_temp_11  #108 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_12  #108 (line in Coconut source)
                if not _coconut_match_kwargs:  #108 (line in Coconut source)
                    _coconut_match_check_2 = True  #108 (line in Coconut source)
            if _coconut_match_check_2:  #108 (line in Coconut source)
                results = _coconut_match_set_name_results  #108 (line in Coconut source)
                left = _coconut_match_set_name_left  #108 (line in Coconut source)
                x = _coconut_match_set_name_x  #108 (line in Coconut source)

                return _coconut_tail_call_of(atomicModifyIORef(left, lambda n: (n - 1, n - 1)).__bind__)(  #108 (line in Coconut source)
                    lambda n: _after_one(results, left, x, n))  #109 (line in Coconut source)



        if not _coconut_match_check_2:  #101 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _received', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_1)  #101 (line in Coconut source)




if TYPE_CHECKING:  #113 (line in Coconut source)
    @_coconut_tco  #113 (line in Coconut source)
    def _after_one(results: MVar[T.Any], left: IORef[int], x: Either[BaseException, Maybe[T.Any]], n: int) -> IO[Maybe[T.Any]]:  #113 (line in Coconut source)

        _coconut_case_fields_4 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #120 (line in Coconut source)
        if _coconut.isinstance(x, Left):  #120 (line in Coconut source)
            err = _coconut.data_fields_tuple(_coconut.fields_of(Left)(x))[0]  #120 (line in Coconut source)
            return throwIO(err)  #120 (line in Coconut source)
        if n == 0:  #121 (line in Coconut source)
            return IO(lambda: nothing)  #121 (line in Coconut source)
        return _next_of(results, left)  #122 (line in Coconut source)


else:  #113 (line in Coconut source)
    @_coconut_tco  #113 (line in Coconut source)
    @_coconut_match_params('4 results, left, x, n', {"results": 'MVar[T.Any]', "left": 'IORef[int]', "x": 'Either[BaseException, Maybe[T.Any]]', "n": 'int', "return": 'IO[Maybe[T.Any]]'})  #113 (line in Coconut source)
    def _after_one(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #113 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #113 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #113 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #113 (line in Coconut source)
        if not _coconut_match_check_3:  #120 (line in Coconut source)
            if _coconut_match_args_len == 4:  #120 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[2]  #120 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #120 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, Left, 'Left', 1)  # type: _coconut_matched_fields  #120 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #120 (line in Coconut source)
                        _coconut_match_set_name_err = _coconut_match_temp_14[0]  #120 (line in Coconut source)
                        if not _coconut_match_kwargs:  #120 (line in Coconut source)
                            _coconut_match_check_3 = True  #120 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_14 is None:  #120 (line in Coconut source)
                        _coconut_match_check_3 = None  #120 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_13, Left, 'Left', 1, ())  #120 (line in Coconut source)
            if _coconut_match_check_3:  #120 (line in Coconut source)
                err = _coconut_match_set_name_err  #120 (line in Coconut source)

                return _coconut_tail_call_of(throwIO)(err)  #120 (line in Coconut source)

        if not _coconut_match_check_3:  #121 (line in Coconut source)
            if _coconut_match_args_len == 4:  #121 (line in Coconut source)
                if _coconut_match_args[3] == 0:  #121 (line in Coconut source)
                    if not _coconut_match_kwargs:  #121 (line in Coconut source)
                        _coconut_match_check_3 = True  #121 (line in Coconut source)
            if _coconut_match_check_3:  #121 (line in Coconut source)

                return _coconut_tail_call_of(IO)(lambda: nothing)  #121 (line in Coconut source)

        if not _coconut_match_check_3:  #122 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("results" not in _coconut_match_kwargs) and ("left" not in _coconut_match_kwargs):  #122 (line in Coconut source)
                _coconut_match_set_name_results = _coconut_match_args[0]  #122 (line in Coconut source)
                _coconut_match_set_name_left = _coconut_match_args[1]  #122 (line in Coconut source)
                if not _coconut_match_kwargs:  #122 (line in Coconut source)
                    _coconut_match_check_3 = True  #122 (line in Coconut source)
            if _coconut_match_check_3:  #122 (line in Coconut source)
                results = _coconut_match_set_name_results  #122 (line in Coconut source)
                left = _coconut_match_set_name_left  #122 (line in Coconut source)

                return _coconut_tail_call_of(_next_of)(results, left)  #122 (line in Coconut source)



        if not _coconut_match_check_3:  #113 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _after_one', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_2)  #113 (line in Coconut source)




__all__ = [  #125 (line in Coconut source)
    "inputToChan",  #126 (line in Coconut source)
    "chanToInput",  #127 (line in Coconut source)
    "chanToOutput",  #128 (line in Coconut source)
    "concurrentMerge",  #129 (line in Coconut source)
    "makeChanPipe"]  #130 (line in Coconut source)
