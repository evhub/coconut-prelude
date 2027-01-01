#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf4b10519

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../../../prelude-source/Control/Distributed/Process/Internal/CQueue.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Distributed.Process.Internal.CQueue: the mailbox of a process.

Messages that a process doesn't want yet stay where they are, in the order
they came in, until it asks for something else.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-4])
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



if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #8 (line in Coconut source)

from prelude.base.classes import pure  #10 (line in Coconut source)
from prelude.base.do_notation import do  #11 (line in Coconut source)
from prelude.base.io import IO  #12 (line in Coconut source)
from prelude.base.types import Just  #13 (line in Coconut source)
from prelude.base.types import Left  #13 (line in Coconut source)
from prelude.base.types import Maybe  #13 (line in Coconut source)
from prelude.base.types import nothing  #13 (line in Coconut source)
from prelude.base.types import Right  #13 (line in Coconut source)
from prelude.base.types import Unit  #13 (line in Coconut source)
from prelude.Control.Concurrent.STM.Delay import cancelDelay  #14 (line in Coconut source)
from prelude.Control.Concurrent.STM.Delay import newDelay  #14 (line in Coconut source)
from prelude.Control.Concurrent.STM.Delay import waitDelay  #14 (line in Coconut source)
from prelude.Control.Concurrent.STM.TQueue import flushTQueue  #15 (line in Coconut source)
from prelude.Control.Concurrent.STM.TQueue import readTQueue  #15 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import LocalProcess  #16 (line in Coconut source)
from prelude.Control.Distributed.Process.Internal.Types import Message  #16 (line in Coconut source)
from prelude.Control.Exception import finally_  #17 (line in Coconut source)
from prelude.Control.Exception import mask_  #17 (line in Coconut source)
from prelude.Control.Monad.STM import atomically  #18 (line in Coconut source)
from prelude.Control.Monad.STM import STM  #18 (line in Coconut source)

#: what a match does with a message, if it wants it, or an STM action that has
#: something once it stops retrying
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #22 (line in Coconut source)
if TYPE_CHECKING:  #22 (line in Coconut source)
    MatchOn = _coconut.TypeAliasType("MatchOn", '_coconut.typing.Union[(_coconut.typing.Callable[[Message], Maybe[_coconut_typevar_A_0]]), STM[_coconut_typevar_A_0]]', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    MatchOn = _coconut_type_alias('MatchOn', '_coconut.typing.Union[(_coconut.typing.Callable[[Message], Maybe[_coconut_typevar_A_0]]), STM[_coconut_typevar_A_0]]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #22 (line in Coconut source)



_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #25 (line in Coconut source)

def _first(matches: _coconut.typing.Iterable[MatchOn[_coconut_typevar_A_1]], msg: Message) -> Maybe[_coconut_typevar_A_1]:  #25 (line in Coconut source)
    """What the first match that wants a message does with it."""  #26 (line in Coconut source)
    return next(  #27 (line in Coconut source)
        (found for m in matches if not (isinstance)(m, STM)  #28 (line in Coconut source)
         for found in (m(msg),) if (isinstance)(found, Just)),  #29 (line in Coconut source)
        nothing)  #30 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first)  #25 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #34 (line in Coconut source)

def _from_old(old: T.List[Message], matches: _coconut.typing.Sequence[MatchOn[_coconut_typevar_A_2]]) -> Maybe[_coconut_typevar_A_2]:  #34 (line in Coconut source)
    """The oldest message that some match wants, taken out."""  #35 (line in Coconut source)
    found = next(  #36 (line in Coconut source)
        ((i, got) for i, msg in enumerate(old) for got in (_first(matches, msg),)  #37 (line in Coconut source)
         if (isinstance)(got, Just)),  #38 (line in Coconut source)
        None)  #39 (line in Coconut source)
    if found is None:  #41 (line in Coconut source)
        return nothing  #42 (line in Coconut source)
    old.pop(found[0])  # NOQA (only this process has it)  #43 (line in Coconut source)
    return found[1]  #44 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_old)  #34 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #47 (line in Coconut source)

def _chunks(matches: _coconut.typing.Sequence[MatchOn[_coconut_typevar_A_3]]) -> T.List[_coconut.typing.Sequence[MatchOn[_coconut_typevar_A_3]]]:  #47 (line in Coconut source)
    """Neighbouring matches of messages together, and each of the others by itself."""  #48 (line in Coconut source)
    return reduce((lambda chunks, m: (  #49 (line in Coconut source)
        chunks[:-1] + [[*chunks[-1], m],] if  #50 (line in Coconut source)
        chunks and not (isinstance)(m, STM) and not (isinstance)(chunks[-1][0], STM)  #51 (line in Coconut source)
        else chunks + [[m,],]))  #52 (line in Coconut source)
        , matches, [])  #53 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_chunks)  #47 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #56 (line in Coconut source)

@_coconut_tco  #65 (line in Coconut source)
def dequeue(  #56 (line in Coconut source)
    lproc: LocalProcess,  #57 (line in Coconut source)
    limit: Maybe[int],  #58 (line in Coconut source)
    matches: _coconut.typing.Sequence[MatchOn[_coconut_typevar_A_4]]  #59 (line in Coconut source)
    ) -> IO[Maybe[_coconut_typevar_A_4]]:  #60 (line in Coconut source)
    """
    dequeue :: CQueue m -> BlockSpec -> [MatchOn m a] -> IO (Maybe a)
    -- waits for something that one of the matches wants (or for some
    --  microseconds, at most). If several do, the first of them has it
    """  #65 (line in Coconut source)
    return _coconut_tail_call_of(mask_)(_dequeue(lproc, limit, matches, _chunks(matches)))  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dequeue)  #56 (line in Coconut source)


@do  #69 (line in Coconut source)
@_coconut_lazy_annotated  #70 (line in Coconut source)
async def _dequeue(  #70 (line in Coconut source)
    lproc: LocalProcess,  #71 (line in Coconut source)
    limit: Maybe[int],  #72 (line in Coconut source)
    matches: T.Any,  #73 (line in Coconut source)
    chunks: T.Any  #74 (line in Coconut source)
    ) -> IO[Maybe[T.Any]]:  #75 (line in Coconut source)
    found = await _at_hand(lproc, chunks)  #76 (line in Coconut source)
    if (isinstance)(found, Just) or limit == Just(0):  #77 (line in Coconut source)
        return pure(found)  #78 (line in Coconut source)
    if (isinstance)(limit, Just):  #79 (line in Coconut source)
        delay = await newDelay(limit.x)  #80 (line in Coconut source)
        return (finally_)(_wait(lproc, matches, chunks, [waitDelay(delay),]), cancelDelay(  #81 (line in Coconut source)
            delay))  #82 (line in Coconut source)
    return _wait(lproc, matches, chunks, [])  #84 (line in Coconut source)



@do  #87 (line in Coconut source)
@_coconut_lazy_annotated  #88 (line in Coconut source)
async def _at_hand(lproc: LocalProcess, chunks: T.Any) -> IO[Maybe[T.Any]]:  #88 (line in Coconut source)
    """What there is already, chunk by chunk."""  #89 (line in Coconut source)
    arrived = await atomically(flushTQueue(lproc.processQueue))  #90 (line in Coconut source)
    lproc.processOld.extend(arrived)  # NOQA (only this process has it)  #91 (line in Coconut source)
    return _try_chunks(lproc, chunks)  #92 (line in Coconut source)



if TYPE_CHECKING:  #95 (line in Coconut source)
    @_coconut_tco  #95 (line in Coconut source)
    def _try_chunks(lproc: LocalProcess, chunks: T.Any) -> IO[Maybe[T.Any]]:  #95 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((chunks,)))  #97 (line in Coconut source)
        if _coconut.isinstance(chunks, _coconut.abc.Sequence) and not _coconut.isinstance(chunks, (_coconut.str, _coconut.bytes)) and _coconut.len(chunks) == 0:  #97 (line in Coconut source)
            return pure(nothing)  #97 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((chunks,)))  #98 (line in Coconut source)
        if _coconut.isinstance(chunks, _coconut.abc.Sequence) and not _coconut.isinstance(chunks, (_coconut.str, _coconut.bytes)) and _coconut.len(chunks) >= 1:  #98 (line in Coconut source)
            chunk = chunks[0]  # pyright: ignore[reportGeneralTypeIssues]  #98 (line in Coconut source)
            rest = _coconut.list(chunks)[1:]  #99 (line in Coconut source)
            return (atomically(chunk[0].__fmap__(Just).__alt__(STM.__pure__(nothing)))  #99 (line in Coconut source)
                if (isinstance)(chunk[0], STM)  #100 (line in Coconut source)
                else IO(lambda: _from_old(lproc.processOld, chunk))  #101 (line in Coconut source)
                ).__bind__(lambda found: pure(found) if (isinstance)(found, Just) else _try_chunks(lproc, rest))  #102 (line in Coconut source)


        raise _coconut.NotImplementedError  #95 (line in Coconut source)
else:  #95 (line in Coconut source)
    @_coconut_tco  #95 (line in Coconut source)
    @_coconut_match_params('2 lproc, chunks', {"lproc": 'LocalProcess', "chunks": 'T.Any', "return": 'IO[Maybe[T.Any]]'})  #95 (line in Coconut source)
    def _try_chunks(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #95 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #95 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #95 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #95 (line in Coconut source)
        if not _coconut_match_check_0:  #97 (line in Coconut source)
            if not TYPE_CHECKING:  #97 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[1]) if (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[1], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 2 else -1  #97 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 0:  #97 (line in Coconut source)
                if _coconut_match_args_len == 2:  #97 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[1]  #97 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 0):  #97 (line in Coconut source)
                        if not _coconut_match_kwargs:  #97 (line in Coconut source)
                            _coconut_match_check_0 = True  #97 (line in Coconut source)
                if _coconut_match_check_0:  #97 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #97 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, [])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #97 (line in Coconut source)

                    return _coconut_tail_call_of(pure)(nothing)  #97 (line in Coconut source)

        if not _coconut_match_check_0:  #98 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 >= 1:  #99 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("lproc" not in _coconut_match_kwargs):  #98 (line in Coconut source)
                    _coconut_match_set_name_lproc = _coconut_match_args[0]  #98 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1]  #98 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) >= 1):  #98 (line in Coconut source)
                        _coconut_match_set_name_chunk = _coconut_match_temp_1[0]  #98 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut.list(_coconut_match_temp_1)[1:]  #98 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_2  #98 (line in Coconut source)
                        if not _coconut_match_kwargs:  #98 (line in Coconut source)
                            _coconut_match_check_0 = True  #98 (line in Coconut source)
                if _coconut_match_check_0:  #98 (line in Coconut source)
                    lproc = _coconut_match_set_name_lproc  #98 (line in Coconut source)
                    chunk = _coconut_match_set_name_chunk  #98 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #98 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #98 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(lproc, [chunk] + rest)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #98 (line in Coconut source)

                    return _coconut_tail_call_of((atomically(chunk[0].__fmap__(Just).__alt__(STM.__pure__(nothing)))  #99 (line in Coconut source)
                        if (isinstance)(chunk[0], STM)  #100 (line in Coconut source)
                        else IO(lambda: _from_old(lproc.processOld, chunk))  #101 (line in Coconut source)
                        ).__bind__)(lambda found: pure(found) if (isinstance)(found, Just) else _try_chunks(lproc, rest))  #102 (line in Coconut source)



        if _coconut_match_check_0 is False:  #95 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _try_chunks', _coconut_match_args, _coconut_match_kwargs)  #95 (line in Coconut source)




@do  #105 (line in Coconut source)
@_coconut_lazy_annotated  #106 (line in Coconut source)
async def _wait(  #106 (line in Coconut source)
    lproc: LocalProcess,  #107 (line in Coconut source)
    matches: T.Any,  #108 (line in Coconut source)
    chunks: T.Any,  #109 (line in Coconut source)
    late: _coconut.typing.Sequence[STM[Unit]]  #110 (line in Coconut source)
    ) -> IO[Maybe[T.Any]]:  #111 (line in Coconut source)
    """What comes next, given that nothing that's here already is wanted."""  #112 (line in Coconut source)
    came = await atomically(reduce((lambda acc, x: acc.__alt__(x)), [*(  #113 (line in Coconut source)
            chunk[0].__fmap__(_coconut_base_compose(Just, (Right, 0, False))) if (isinstance)(chunk[0], STM)  #115 (line in Coconut source)
            else readTQueue(lproc.processQueue).__fmap__(Left)  #116 (line in Coconut source)
            for chunk in chunks),  #117 (line in Coconut source)
        *(stop.__fmap__(const(Right(nothing))) for stop in late)]  #119 (line in Coconut source)
        , STM.__empty__()))  #120 (line in Coconut source)
    return _look_at(lproc, matches, chunks, late, came)  #121 (line in Coconut source)



if TYPE_CHECKING:  #124 (line in Coconut source)
    @_coconut_tco  #124 (line in Coconut source)
    def _look_at(lproc: LocalProcess, matches: T.Any, chunks: T.Any, late: _coconut.typing.Sequence[STM[Unit]], came: T.Any) -> IO[Maybe[T.Any]]:  #124 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #124 (line in Coconut source)
            if _coconut.isinstance(came, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(came, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #124 (line in Coconut source)
                pass  #124 (line in Coconut source)
            else:  #124 (line in Coconut source)
                _coconut.match_must_be_total(came)  #124 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #132 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #133 (line in Coconut source)
        if _coconut.isinstance(came, Right):  #132 (line in Coconut source)
            _coconut_case_found_0 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(came))[0]  #132 (line in Coconut source)
            return pure(_coconut_case_found_0)  #132 (line in Coconut source)
        if _coconut.isinstance(came, Left):  #133 (line in Coconut source)
            msg = _coconut.data_fields_tuple(_coconut.fields_of(Left)(came))[0]  #133 (line in Coconut source)
            _coconut_case_found_1 = _first(matches, msg)  #134 (line in Coconut source)
            if (isinstance)(_coconut_case_found_1, Just):  #135 (line in Coconut source)
                return pure(_coconut_case_found_1)  #136 (line in Coconut source)
            lproc.processOld.append(msg)  # NOQA (only this process has it)  #137 (line in Coconut source)
            return _wait(lproc, matches, chunks, late)  #138 (line in Coconut source)


        raise _coconut.NotImplementedError  #124 (line in Coconut source)
else:  #124 (line in Coconut source)
    @_coconut_tco  #124 (line in Coconut source)
    @_coconut_match_params('5 lproc, matches, chunks, late, came', {"lproc": 'LocalProcess', "matches": 'T.Any', "chunks": 'T.Any', "late": '_coconut.typing.Sequence[STM[Unit]]', "came": 'T.Any', "return": 'IO[Maybe[T.Any]]'})  #124 (line in Coconut source)
    def _look_at(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #124 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #124 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #124 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #124 (line in Coconut source)
        if not _coconut_match_check_1:  #132 (line in Coconut source)
            if _coconut_match_args_len == 5:  #132 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[4]  #132 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #132 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, Right, 'Right', 1)  # type: _coconut_matched_fields  #132 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #132 (line in Coconut source)
                        _coconut_match_set_name_found = _coconut_match_temp_4[0]  #132 (line in Coconut source)
                        if not _coconut_match_kwargs:  #132 (line in Coconut source)
                            _coconut_match_check_1 = True  #132 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_4 is None:  #132 (line in Coconut source)
                        _coconut_match_check_1 = None  #132 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_3, Right, 'Right', 1, ())  #132 (line in Coconut source)
            if _coconut_match_check_1:  #132 (line in Coconut source)
                found = _coconut_match_set_name_found  #132 (line in Coconut source)

                return _coconut_tail_call_of(pure)(found)  #132 (line in Coconut source)

        if not _coconut_match_check_1:  #133 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("lproc" not in _coconut_match_kwargs) and ("matches" not in _coconut_match_kwargs) and ("chunks" not in _coconut_match_kwargs) and ("late" not in _coconut_match_kwargs):  #133 (line in Coconut source)
                _coconut_match_set_name_lproc = _coconut_match_args[0]  #133 (line in Coconut source)
                _coconut_match_set_name_matches = _coconut_match_args[1]  #133 (line in Coconut source)
                _coconut_match_set_name_chunks = _coconut_match_args[2]  #133 (line in Coconut source)
                _coconut_match_set_name_late = _coconut_match_args[3]  #133 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[4]  #133 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #133 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, Left, 'Left', 1)  # type: _coconut_matched_fields  #133 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #133 (line in Coconut source)
                        _coconut_match_set_name_msg = _coconut_match_temp_6[0]  #133 (line in Coconut source)
                        if not _coconut_match_kwargs:  #133 (line in Coconut source)
                            _coconut_match_check_1 = True  #133 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_6 is None:  #133 (line in Coconut source)
                        _coconut_match_check_1 = None  #133 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_5, Left, 'Left', 1, ())  #133 (line in Coconut source)
            if _coconut_match_check_1:  #133 (line in Coconut source)
                lproc = _coconut_match_set_name_lproc  #133 (line in Coconut source)
                matches = _coconut_match_set_name_matches  #133 (line in Coconut source)
                chunks = _coconut_match_set_name_chunks  #133 (line in Coconut source)
                late = _coconut_match_set_name_late  #133 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #133 (line in Coconut source)

                found = _first(matches, msg)  #134 (line in Coconut source)
                if (isinstance)(found, Just):  #135 (line in Coconut source)
                    return _coconut_tail_call_of(pure)(found)  #136 (line in Coconut source)
                lproc.processOld.append(msg)  # NOQA (only this process has it)  #137 (line in Coconut source)
                return _coconut_tail_call_of(_wait)(lproc, matches, chunks, late)  #138 (line in Coconut source)



        if not _coconut_match_check_1:  #124 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _look_at', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_0)  #124 (line in Coconut source)




__all__ = ["dequeue", "MatchOn"]  #141 (line in Coconut source)
