#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb002f0aa

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/Data/Acid/Memory/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Acid.Memory: a state that's only in memory, for tests, or for trying out
what a program does without changing its real state.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.io import IO  #8 (line in Coconut source)
from prelude.base.types import Right  #9 (line in Coconut source)
from prelude.base.types import Unit  #9 (line in Coconut source)
from prelude.Data.Acid.Abstract import AcidState  #10 (line in Coconut source)
from prelude.Data.Acid.Abstract import Outcome  #10 (line in Coconut source)
from prelude.Data.Acid.Common import Tagged  #11 (line in Coconut source)
from prelude.Data.Acid.Common import Update  #11 (line in Coconut source)
from prelude.Data.Acid.Common import _event_of  #11 (line in Coconut source)
from prelude.Data.Acid.Common import _step  #11 (line in Coconut source)
from prelude.Data.Acid.Common import acidEvents  #11 (line in Coconut source)
from prelude.Data.Acid.Common import runUpdate  #11 (line in Coconut source)
from prelude.Data.Acid.Core import Core  #19 (line in Coconut source)
from prelude.Data.Acid.Core import closeCore  #19 (line in Coconut source)
from prelude.Data.Acid.Core import mkCore  #19 (line in Coconut source)
from prelude.Data.Acid.Core import modifyCoreState  #19 (line in Coconut source)
from prelude.Data.Acid.Local import _encoding  #20 (line in Coconut source)
from prelude.Data.Acid.Local import _known  #20 (line in Coconut source)
from prelude.Data.Acid.Local import _query_cold  #20 (line in Coconut source)
from prelude.Data.Acid.Local import _query_hot  #20 (line in Coconut source)
from prelude.Data.IORef import IORef  #21 (line in Coconut source)
from prelude.Data.IORef import newIORef  #21 (line in Coconut source)
from prelude.Data.IORef import writeIORef  #21 (line in Coconut source)


_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #24 (line in Coconut source)
if TYPE_CHECKING:  #24 (line in Coconut source)
    class _coconut_data_fields_MemoryState(_coconut.typing.Tuple['Core[_coconut_typevar_S_0]', 'IORef[_coconut_typevar_S_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_S_0]):  #24 (line in Coconut source)
        __match_args__ = ('localCore', 'localCopy')  #24 (line in Coconut source)
        def __new__(cls, localCore: 'Core[_coconut_typevar_S_0]', localCopy: 'IORef[_coconut_typevar_S_0]'):  #24 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #24 (line in Coconut source)
        @_coconut.property  #24 (line in Coconut source)
        def localCore(self) -> 'Core[_coconut_typevar_S_0]':  #24 (line in Coconut source)
            raise _coconut.NotImplementedError()  #24 (line in Coconut source)
        @_coconut.property  #24 (line in Coconut source)
        def localCopy(self) -> 'IORef[_coconut_typevar_S_0]':  #24 (line in Coconut source)
            raise _coconut.NotImplementedError()  #24 (line in Coconut source)
else:  #24 (line in Coconut source)
    class _coconut_data_fields_MemoryState(_coconut.NamedTuple("MemoryState", [("localCore", 'Core[_coconut_typevar_S_0]'), ("localCopy", 'IORef[_coconut_typevar_S_0]')]), _coconut.typing.Generic[_coconut_typevar_S_0]):  #24 (line in Coconut source)
        __slots__ = ()  #24 (line in Coconut source)
class MemoryState(_coconut_data_fields_MemoryState[_coconut_typevar_S_0], _coconut.typing.Generic[_coconut_typevar_S_0]):  #24 (line in Coconut source)
    """data MemoryState st"""  #25 (line in Coconut source)

    __slots__ = ()  #24 (line in Coconut source)
    _coconut_is_data = True  #24 (line in Coconut source)
    __match_args__ = ('localCore', 'localCopy')  #24 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #24 (line in Coconut source)
    def __eq__(self, other):  #24 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #24 (line in Coconut source)
    def __hash__(self):  #24 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #24 (line in Coconut source)
    if not TYPE_CHECKING:  #24 (line in Coconut source)
        localCore: Core[_coconut_typevar_S_0]  #24 (line in Coconut source)
        localCopy: IORef[_coconut_typevar_S_0]  #24 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #24 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #24 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #24 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #24 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #24 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (localCore, localCopy,) = _coconut.data_field_getters(2)  #24 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #24 (line in Coconut source)

    def __repr__(self) -> str:  #27 (line in Coconut source)
        return "<MemoryState>"  #27 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('localCore', 'localCopy'))  #27 (line in Coconut source)

@_coconut_tco  #30 (line in Coconut source)
def _schedule(  #30 (line in Coconut source)
    memory: MemoryState[T.Any],  #31 (line in Coconut source)
    step: _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])],  #32 (line in Coconut source)
    encode: _coconut.typing.Callable[[T.Any], T.Any],  #33 (line in Coconut source)
    done: Outcome[T.Any]  #34 (line in Coconut source)
    ) -> IO[Unit]:  #35 (line in Coconut source)
    return _coconut_tail_call_of(modifyCoreState(memory.localCore, lambda s: _after(memory, *step(s))).__bind__)(  #36 (line in Coconut source)
        lambda result: IO(lambda: encode(result)).__bind__(lambda x: done(Right(x))))  #37 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_schedule)  #30 (line in Coconut source)


@_coconut_tco  #41 (line in Coconut source)
def _after(memory: MemoryState[T.Any], result: T.Any, s: T.Any) -> IO[(_coconut.typing.Tuple[T.Any, T.Any])]:  #41 (line in Coconut source)
    return _coconut_tail_call_of(writeIORef(memory.localCopy, s).__fmap__)(const((s, result)))  #42 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_after)  #41 (line in Coconut source)


@_coconut_tco  #45 (line in Coconut source)
def _schedule_hot(  #45 (line in Coconut source)
    memory: MemoryState[T.Any],  #46 (line in Coconut source)
    m: Update[T.Any, T.Any],  #47 (line in Coconut source)
    done: Outcome[T.Any]  #48 (line in Coconut source)
    ) -> IO[Unit]:  #49 (line in Coconut source)
    return _coconut_tail_call_of(IO(lambda: _known(memory.localCore, _event_of(m, Update))).__bind__)(  #50 (line in Coconut source)
        lambda _: _schedule(memory, _coconut_partial(runUpdate, m), ident, done))  #51 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_schedule_hot)  #45 (line in Coconut source)


@_coconut_tco  #55 (line in Coconut source)
def _schedule_cold(  #55 (line in Coconut source)
    memory: MemoryState[T.Any],  #56 (line in Coconut source)
    tagged: Tagged,  #57 (line in Coconut source)
    done: Outcome[bytes]  #58 (line in Coconut source)
    ) -> IO[Unit]:  #59 (line in Coconut source)
    _coconut_where_methods_0 = memory.localCore.coreMethods  #63 (line in Coconut source)


    if TYPE_CHECKING:  #60 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(_schedule(memory, step, encode, done)) for [step, encode] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #61 (line in Coconut source)
    else:  #60 (line in Coconut source)
        @_coconut_tco  #60 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #60 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #60 (line in Coconut source)
            if TYPE_CHECKING:  #60 (line in Coconut source)
                _coconut_match_set_name_step = _coconut.unmatched  #60 (line in Coconut source)
                _coconut_match_set_name_encode = _coconut.unmatched  #60 (line in Coconut source)
                step = _coconut.unmatched  #61 (line in Coconut source)
                encode = _coconut.unmatched  #61 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #61 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #60 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #60 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((step, encode))', _coconut_match_args, _coconut_match_kwargs)  #60 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #60 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #60 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((step, encode))', _coconut_match_args, _coconut_match_kwargs)  #60 (line in Coconut source)
            _coconut_match_set_name_step = _coconut_match_temp_0[0]  #60 (line in Coconut source)
            _coconut_match_set_name_encode = _coconut_match_temp_0[1]  #60 (line in Coconut source)
            if _coconut_match_kwargs:  #60 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((step, encode))', _coconut_match_args, _coconut_match_kwargs)  #60 (line in Coconut source)
            step = _coconut_match_set_name_step  #60 (line in Coconut source)
            encode = _coconut_match_set_name_encode  #60 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #60 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((step, encode))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #60 (line in Coconut source)
            return _coconut_tail_call_of(_schedule)(memory, step, encode, done)  #61 (line in Coconut source)

    return _coconut_tail_call_of(IO(lambda: (_step(_coconut_where_methods_0, tagged), _encoding(_coconut_where_methods_0, tagged))).__bind__)(  #60 (line in Coconut source)
        ((lambda _coconut_lambda_arg_0: ([(_schedule(memory, step, encode, done)) for [step, encode] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0))  #61 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_schedule_cold)  #55 (line in Coconut source)


_coconut_typevar_S_1 = _coconut.typing.TypeVar("_coconut_typevar_S_1", infer_variance=True)  #66 (line in Coconut source)

@_coconut_tco  #69 (line in Coconut source)
def openMemoryState(initial: _coconut_typevar_S_1) -> IO[AcidState[_coconut_typevar_S_1]]:  #66 (line in Coconut source)
    """
    openMemoryState :: IsAcidic st => st -> IO (AcidState st)
    """  #69 (line in Coconut source)
    return _coconut_tail_call_of(mkCore(acidEvents(initial), initial).__bind__)(  #70 (line in Coconut source)
        lambda core: newIORef(initial).__fmap__(_coconut_base_compose(_coconut_partial(MemoryState, core), (_acid_state, 0, False))))  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(openMemoryState)  #66 (line in Coconut source)


@_coconut_tco  #75 (line in Coconut source)
def _acid_state(memory: MemoryState[T.Any]) -> AcidState[T.Any]:  #75 (line in Coconut source)
    return _coconut_tail_call_of(AcidState)(  #75 (line in Coconut source)
        scheduleWith=_coconut_partial(_schedule_hot, memory),  #76 (line in Coconut source)
        scheduleColdWith=_coconut_partial(_schedule_cold, memory),  #77 (line in Coconut source)
        queryWith=_coconut_partial(_query_hot, memory.localCopy),  #78 (line in Coconut source)
        queryCold=_coconut_partial(_query_cold, memory.localCore.coreMethods, memory.localCopy),  #79 (line in Coconut source)
        checkpoint=IO.__pure__(()),  #80 (line in Coconut source)
        archive=IO.__pure__(()),  #81 (line in Coconut source)
        close=closeCore(memory.localCore),  #82 (line in Coconut source)
        acidSubState=memory)  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_acid_state)  #75 (line in Coconut source)


__all__ = ["openMemoryState",]  #87 (line in Coconut source)
