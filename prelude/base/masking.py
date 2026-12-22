#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xac906edd

# Compiled with Coconut version 3.4.0-post_dev11
# This file was compiled from ../../prelude-source/base/masking.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Delivering exceptions between threads, for Control.Exception: masking,
throwing to another thread, and waiting interruptibly.

Python can raise an exception that another thread threw between any two
bytecodes, even just after a with statement has acquired a lock and before
it has arranged to release it (from Python 3.14). So nothing here uses
locks, and anything else that does (MVars, TVars, ...) holds them only
while masked, with _masked. Instead, a thread that throws announces it in
_throwing before looking at whether its target is masked, and a thread that
changes its own masking state waits for the throws that might have seen the
old one.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev11', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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



if TYPE_CHECKING:  #15 (line in Coconut source)
    import typing as T  #15 (line in Coconut source)
else:  #15 (line in Coconut source)
    try:  #15 (line in Coconut source)
        T = _coconut.typing  #15 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #15 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #15 (line in Coconut source)
import ctypes as _ctypes  #16 (line in Coconut source)
import signal as _signal  #17 (line in Coconut source)
import sys as _sys  #18 (line in Coconut source)
import threading as _threading  #19 (line in Coconut source)
import time as _time  #20 (line in Coconut source)
import types as _types  #21 (line in Coconut source)
from collections import deque as _deque  #22 (line in Coconut source)


class _coconut_union_MaskingState(_coconut.union_base):  #25 (line in Coconut source)
    """
    data MaskingState = Unmasked | MaskedInterruptible | MaskedUninterruptible
    """  #28 (line in Coconut source)
    __slots__ = ()  #25 (line in Coconut source)
    if TYPE_CHECKING:  #25 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Unmasked], _coconut.typing.Type[MaskedInterruptible], _coconut.typing.Type[MaskedUninterruptible]], ...]]'  #25 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_MaskingState]]'  #25 (line in Coconut source)
    else:  #25 (line in Coconut source)
        _coconut_union_variants = ('Unmasked', 'MaskedInterruptible', 'MaskedUninterruptible')  #25 (line in Coconut source)
_coconut.class_named(_coconut_py_str('MaskingState'))(_coconut_union_MaskingState)  #25 (line in Coconut source)
class Unmasked(_coconut_union_MaskingState, _coconut.collections.namedtuple("Unmasked", ()), _coconut.union_variant):  #29 (line in Coconut source)
    __slots__ = ()  #29 (line in Coconut source)
    _coconut_is_data = True  #29 (line in Coconut source)
    __match_args__ = ()  #29 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #29 (line in Coconut source)
    def __eq__(self, other):  #29 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #29 (line in Coconut source)
    def __hash__(self):  #29 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #29 (line in Coconut source)
    if not TYPE_CHECKING:  #29 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #29 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #29 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #29 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #29 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #29 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #29 (line in Coconut source)

class MaskedInterruptible(_coconut_union_MaskingState, _coconut.collections.namedtuple("MaskedInterruptible", ()), _coconut.union_variant):  #30 (line in Coconut source)
    __slots__ = ()  #30 (line in Coconut source)
    _coconut_is_data = True  #30 (line in Coconut source)
    __match_args__ = ()  #30 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #30 (line in Coconut source)
    def __eq__(self, other):  #30 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #30 (line in Coconut source)
    def __hash__(self):  #30 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #30 (line in Coconut source)
    if not TYPE_CHECKING:  #30 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #30 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #30 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #30 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #30 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #30 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #30 (line in Coconut source)

class MaskedUninterruptible(_coconut_union_MaskingState, _coconut.collections.namedtuple("MaskedUninterruptible", ()), _coconut.union_variant):  #31 (line in Coconut source)
    __slots__ = ()  #31 (line in Coconut source)
    _coconut_is_data = True  #31 (line in Coconut source)
    __match_args__ = ()  #31 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #31 (line in Coconut source)
    def __eq__(self, other):  #31 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #31 (line in Coconut source)
    def __hash__(self):  #31 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #31 (line in Coconut source)
    if not TYPE_CHECKING:  #31 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #31 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #31 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #31 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #31 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #31 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #31 (line in Coconut source)



#: each thread's masking state, by thread ident (absent means Unmasked)
if TYPE_CHECKING:  #25 (line in Coconut source)
    MaskingState = Unmasked | MaskedInterruptible | MaskedUninterruptible  #25 (line in Coconut source)
else:  #25 (line in Coconut source)
    _coconut_union_MaskingState.__union_variants__ = (Unmasked, MaskedInterruptible, MaskedUninterruptible)  #25 (line in Coconut source)
    _coconut_union_MaskingState.__union__ = _coconut_union_MaskingState  #25 (line in Coconut source)
    MaskingState = _coconut_union_MaskingState  #25 (line in Coconut source)

_mask_states: T.Dict[int, MaskingState] = {}  #35 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #35 (line in Coconut source)
#: the exceptions thrown to each thread while it was masked
_pending: T.Dict[int, _deque[BaseException]] = {}  #37 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #37 (line in Coconut source)
#: the throws in progress: the target's ident and the exception, by a key for each
_throwing: T.Dict[object, (_coconut.typing.Tuple[int, BaseException])] = {}  #39 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #39 (line in Coconut source)


@_coconut_tco  #42 (line in Coconut source)
def _masking_state() -> MaskingState:  #42 (line in Coconut source)
    """This thread's masking state."""  #43 (line in Coconut source)
    return _coconut_tail_call_of(_mask_states.get)(_threading.get_ident(), Unmasked())  #44 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_masking_state)  #42 (line in Coconut source)


if TYPE_CHECKING:  #47 (line in Coconut source)
    def _stronger(old: MaskingState, state: MaskingState) -> MaskingState:  #47 (line in Coconut source)
        """The masking state that masking with state from old gives (masking never weakens a mask)."""  #47 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #47 (line in Coconut source)
else:  #47 (line in Coconut source)
    @_coconut_match_params('0 old, state', {"old": 'MaskingState', "state": 'MaskingState', "return": 'MaskingState'})  #47 (line in Coconut source)
    def _stronger(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #47 (line in Coconut source)
        """The masking state that masking with state from old gives (masking never weakens a mask)."""  #47 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #47 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #47 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #47 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #47 (line in Coconut source)
        if TYPE_CHECKING:  #47 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #47 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #47 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #47 (line in Coconut source)
        if not _coconut_match_check_0:  #50 (line in Coconut source)
            if TYPE_CHECKING or ((_coconut_match_args_len == 2)) and (_coconut.isinstance(_coconut_match_args[0], MaskedUninterruptible)):  #50 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #50 (line in Coconut source)
                _coconut_match_set_name_old = _coconut_sentinel  #50 (line in Coconut source)
                if TYPE_CHECKING:  #50 (line in Coconut source)
                    old = _coconut_sentinel  #50 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("old" not in _coconut_match_kwargs):  #50 (line in Coconut source)
                    _coconut_match_set_name_old = _coconut_match_args[0]  #50 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #50 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, MaskedUninterruptible):  #50 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_match_temp_0, MaskedUninterruptible, 'MaskedUninterruptible', 0)  #50 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #50 (line in Coconut source)
                            if not _coconut_match_kwargs:  #50 (line in Coconut source)
                                _coconut_match_check_0 = True  #50 (line in Coconut source)
                if _coconut_match_check_0:  #50 (line in Coconut source)
                    if _coconut_match_set_name_old is not _coconut_sentinel:  #50 (line in Coconut source)
                        old = _coconut_match_set_name_old  #50 (line in Coconut source)

            if _coconut_match_check_0:  #50 (line in Coconut source)

                    return old  #50 (line in Coconut source)

        if not _coconut_match_check_0:  #51 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #51 (line in Coconut source)
            _coconut_match_set_name_state = _coconut_sentinel  #51 (line in Coconut source)
            if TYPE_CHECKING:  #51 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #51 (line in Coconut source)
                state = _coconut_sentinel  #51 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("state" in _coconut_match_kwargs)):  #51 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("state")  #51 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_temp_2  #51 (line in Coconut source)
                if not _coconut_match_kwargs:  #51 (line in Coconut source)
                    _coconut_match_check_0 = True  #51 (line in Coconut source)
            if _coconut_match_check_0:  #51 (line in Coconut source)
                if _coconut_match_set_name_state is not _coconut_sentinel:  #51 (line in Coconut source)
                    state = _coconut_match_set_name_state  #51 (line in Coconut source)

            if _coconut_match_check_0:  #51 (line in Coconut source)

                    return state  #51 (line in Coconut source)



        if _coconut_match_check_0 is False:  #47 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _stronger:', _coconut_match_args)  #47 (line in Coconut source)




def _wait_for_throws(concerning: _coconut.typing.Callable[[int, BaseException], bool]) -> None:  #54 (line in Coconut source)
    """Waits until no throw in progress is one that concerns us (they only take an instant)."""  #55 (line in Coconut source)
    while _throwing and any((concerning(tid, exc) for tid, exc in tuple(_throwing.values()))):  #56 (line in Coconut source)
        _time.sleep(0)  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wait_for_throws)  #54 (line in Coconut source)


def _raise_pending(me: int) -> None:  #60 (line in Coconut source)
    """Raises the first exception that was thrown to this thread while it was masked, if any (dropping the rest)."""  #61 (line in Coconut source)
    queue = _pending.get(me)  #62 (line in Coconut source)
    if queue:  #63 (line in Coconut source)
        exc = queue.popleft()  # NOQA (exceptions waiting for this thread)  #64 (line in Coconut source)
        queue.clear()  # NOQA (exceptions waiting for this thread)  #65 (line in Coconut source)
        raise exc  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_raise_pending)  #60 (line in Coconut source)


def _checkpoint() -> None:  #69 (line in Coconut source)
    """Python delivers a thrown exception by the time a function has been called, so calling this lets it arrive."""  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_checkpoint)  #69 (line in Coconut source)


def _set_mask(me: int, state: MaskingState) -> None:  #73 (line in Coconut source)
    """
    Sets this thread's masking state. Afterwards, no exception from before
    is still on its way: it's raised from here, as is the first exception
    waiting for the thread if this unmasks it.
    """  #78 (line in Coconut source)
    _mask_states[me] = state  # NOQA (per-thread masking state)  #79 (line in Coconut source)
    _wait_for_throws(lambda tid, _: tid == me)  #80 (line in Coconut source)
    _checkpoint()  #81 (line in Coconut source)
    if (isinstance)(state, Unmasked):  #82 (line in Coconut source)
        _raise_pending(me)  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set_mask)  #73 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #86 (line in Coconut source)

@_coconut_tco  #86 (line in Coconut source)
def _with_mask(state: MaskingState, func: _coconut.typing.Callable[[], _coconut_typevar_A_0]) -> _coconut_typevar_A_0:  #86 (line in Coconut source)
    """func(), with the given masking state."""  #87 (line in Coconut source)
    me = _threading.get_ident()  #88 (line in Coconut source)
    old = _mask_states.get(me, Unmasked())  #89 (line in Coconut source)
    if old == state:  #90 (line in Coconut source)
        return _coconut_tail_call_of(func)()  #91 (line in Coconut source)
    try:  #92 (line in Coconut source)
        _set_mask(me, state)  #93 (line in Coconut source)
        return func()  #94 (line in Coconut source)
    finally:  #95 (line in Coconut source)
# (this comes first, before a throw can interrupt)
        _mask_states[me] = old  # NOQA (per-thread masking state)  #97 (line in Coconut source)
        _set_mask(me, old)  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_mask)  #86 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #101 (line in Coconut source)

@_coconut_tco  #101 (line in Coconut source)
def _masked(func: _coconut.typing.Callable[[], _coconut_typevar_A_1]) -> _coconut_typevar_A_1:  #101 (line in Coconut source)
    """
    func(), masked, so that an exception from another thread can only arrive
    where it waits; use this around anything that holds a lock
    """  #105 (line in Coconut source)
    return _coconut_tail_call_of(_with_mask)(_stronger(_masking_state(), MaskedInterruptible()), func)  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_masked)  #101 (line in Coconut source)


def _interruptible_point() -> None:  #109 (line in Coconut source)
    """Raises the first exception thrown to this thread if it's masked interruptibly (an unmasked thread gets them at once anyway)."""  #110 (line in Coconut source)
    me = _threading.get_ident()  #111 (line in Coconut source)
    if (isinstance)(_mask_states.get(me), MaskedInterruptible):  #112 (line in Coconut source)
        _raise_pending(me)  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_interruptible_point)  #109 (line in Coconut source)


def _run_forked(state: MaskingState, func: _coconut.typing.Callable[[], T.Any]) -> None:  #116 (line in Coconut source)
    """
    Runs a forked thread's function with the given masking state. When it's
    done, the thread is marked as finished without unmasking, so that an
    exception thrown to it while it was masked is dropped (as GHC drops one
    thrown to a finished thread); this also forgets the thread's masking
    state, since a later thread can get the same ident.
    """  #123 (line in Coconut source)
    me = _threading.get_ident()  #124 (line in Coconut source)
    _mask_states[me] = state  # NOQA (per-thread masking state)  #125 (line in Coconut source)
    try:  #126 (line in Coconut source)
        try:  #127 (line in Coconut source)
            func()  #128 (line in Coconut source)
        finally:  #129 (line in Coconut source)
            _set_mask(me, MaskedUninterruptible())  #130 (line in Coconut source)
    finally:  #131 (line in Coconut source)
        setattr(_threading.current_thread(), "_finished", True)  # NOQA (so that _throw_to leaves it alone)  #132 (line in Coconut source)
        _wait_for_throws(lambda tid, _: tid == me)  #133 (line in Coconut source)
        _mask_states.pop(me, None)  # NOQA (per-thread masking state)  #134 (line in Coconut source)
        _pending.pop(me, None)  # NOQA (exceptions waiting for this thread)  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_forked)  #116 (line in Coconut source)


def _wait_for_start(thread: _threading.Thread) -> None:  #138 (line in Coconut source)
    """Waits until a thread running _run_forked has its masking state, before which nothing should be thrown to it."""  #139 (line in Coconut source)
    while thread.ident not in _mask_states and not getattr(thread, "_finished", False):  #140 (line in Coconut source)
        _time.sleep(0)  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wait_for_start)  #138 (line in Coconut source)


class _Wait():  #144 (line in Coconut source)
    """
    A thread's current wait: whether what it's waiting for has happened, the
    exception (type) for when it never will, how
    many times it has checked, and the state that every thread's wait was in
    when it first looked as if none of them could end.
    """  #150 (line in Coconut source)
    __slots__ = ("ready", "blocked", "steps", "stuck")  #151 (line in Coconut source)

    def __init__(self, ready: _coconut.typing.Callable[[], bool], blocked: _coconut.typing.Callable[[], BaseException]) -> None:  #153 (line in Coconut source)
        self.blocked = blocked  # NOQA (initialization)  #154 (line in Coconut source)
        self.ready = ready  # NOQA (initialization)  #155 (line in Coconut source)
        self.steps = 0  # NOQA (counted by the waiting thread)  #156 (line in Coconut source)
        self.stuck: T.Dict[int, (_coconut.typing.Tuple[_Wait, int])] = {}  # NOQA (kept by the waiting thread)  #157 (line in Coconut source)


#: what each blocked thread is waiting for, by thread ident

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  # NOQA (kept by the waiting thread)  #157 (line in Coconut source)

_waits: T.Dict[int, _Wait] = {}  #161 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #161 (line in Coconut source)


def _handles_signals() -> bool:  #164 (line in Coconut source)
    """Whether the program has signal handlers, which could wake a thread at any time."""  #165 (line in Coconut source)
    return any((callable(handler) and handler is not _signal.default_int_handler for handler in map(_signal.getsignal, _signal.valid_signals())))  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_handles_signals)  #164 (line in Coconut source)


def _deadlocked(wait: _Wait) -> bool:  #172 (line in Coconut source)
    """
    Whether no thread can ever be woken: every Python thread (running code
    outside the prelude counts as being able to wake the others) is in the
    same wait as when this first looked, none of them has what it's waiting
    for, and each has checked since then, so that no exception thrown to one
    of them can still be on its way.
    """  #179 (line in Coconut source)
    if len(_waits) < _threading.active_count():  #180 (line in Coconut source)
        return False  #181 (line in Coconut source)
    waits = {tid: _waits.get(tid) for tid in _sys._current_frames()}  #182 (line in Coconut source)
    if waits != {tid: w for tid, (w, _) in wait.stuck.items()}:  #183 (line in Coconut source)
        wait.stuck = {tid: (w, w.steps) for tid, w in waits.items() if w is not None}  # NOQA (starting over)  #184 (line in Coconut source)
        return False  #185 (line in Coconut source)
    return (all((w.steps >= steps + 2 and not w.ready() for w, steps in wait.stuck.values())) and all((_waits.get(tid) is w for tid, w in waits.items())) and not _handles_signals())  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_deadlocked)  #172 (line in Coconut source)


def _wait_until(step: _coconut.typing.Callable[[], T.Any], ready: _coconut.typing.Callable[[], bool], blocked: _coconut.typing.Callable[[], BaseException]) -> None:  #193 (line in Coconut source)
    """
    Repeats step, which should wait for a moment, until ready(), as an
    interruptible operation: as in GHC, exceptions thrown to the thread
    arrive while it waits, even inside mask (but not uninterruptibleMask),
    so a thread blocked on an MVar or in atomically can be killed. The steps
    have to be short, since Python only delivers an asynchronous exception
    between bytecodes. Raises blocked() if no thread can make it ready.
    """  #201 (line in Coconut source)
    if ready():  #202 (line in Coconut source)
        return  #203 (line in Coconut source)
    me = _threading.get_ident()  #204 (line in Coconut source)
    outer = _waits.get(me)  # (a signal handler or finalizer can wait while its thread does)  #205 (line in Coconut source)
    wait = _Wait(ready, blocked)  #206 (line in Coconut source)
    _waits[me] = wait  # NOQA (each thread's current wait)  #207 (line in Coconut source)
    try:  #208 (line in Coconut source)
        while not ready():  #209 (line in Coconut source)
            _interruptible_point()  #210 (line in Coconut source)
            step()  #211 (line in Coconut source)
            wait.steps += 1  # NOQA (counting steps)  #212 (line in Coconut source)
            if _deadlocked(wait):  #213 (line in Coconut source)
                raise blocked()  #214 (line in Coconut source)
    finally:  #215 (line in Coconut source)
        if outer is None:  #216 (line in Coconut source)
            _waits.pop(me, None)  # NOQA (each thread's current wait)  #217 (line in Coconut source)
        else:  #218 (line in Coconut source)
            _waits[me] = outer  # NOQA (each thread's current wait)  #219 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wait_until)  #193 (line in Coconut source)


@_coconut_tco  #222 (line in Coconut source)
def _wait_on(cond: _threading.Condition, ready: _coconut.typing.Callable[[], bool], blocked: _coconut.typing.Callable[[], BaseException]) -> None:  #222 (line in Coconut source)
    """_wait_until for something that's announced on cond, which the caller holds."""  #223 (line in Coconut source)
    return _coconut_tail_call_of(_wait_until)(lambda: cond.wait(0.05), ready, blocked)  #224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wait_on)  #222 (line in Coconut source)


def _async_raise(thread_ident: int, exc: BaseException) -> None:  #227 (line in Coconut source)
    """Raises exc in another thread (CPython raises an instance of the class it's given, so the class makes exc itself)."""  #228 (line in Coconut source)
    if not getattr(_sys.unraisablehook, "_throws_again", False):  #229 (line in Coconut source)
        _sys.unraisablehook = _throwing_again(_sys.unraisablehook)  # NOQA (see _throwing_again)  #230 (line in Coconut source)
    setattr(exc, "_thrown_to", thread_ident)  # NOQA (so that _throwing_again can recognize it)  #231 (line in Coconut source)
    def _coconut_lambda_0(cls, *args, **kwargs):  #232 (line in Coconut source)
        return exc  #232 (line in Coconut source)

    carrier = type(type(exc).__name__, (type(exc),), {"__new__": (_coconut_lambda_0)})  #232 (line in Coconut source)
    _ctypes.pythonapi.PyThreadState_SetAsyncExc(_ctypes.c_ulong(thread_ident), _ctypes.py_object(carrier))  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_async_raise)  #227 (line in Coconut source)


def _is_running(frame: _types.FrameType, tid: int) -> bool:  #236 (line in Coconut source)
    """Whether frame is on the stack of the thread with ident tid."""  #237 (line in Coconut source)
    return frame in unfold(_unwind, _sys._current_frames().get(tid))  #238 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_running)  #236 (line in Coconut source)


if TYPE_CHECKING:  #241 (line in Coconut source)
    def _unwind(frame: _coconut.typing.Optional[_types.FrameType]) -> _coconut.typing.Optional[(_coconut.typing.Tuple[_types.FrameType, _coconut.typing.Optional[_types.FrameType]])]:  #241 (line in Coconut source)
        """Steps from a frame to its caller, for unfold."""  #241 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #241 (line in Coconut source)
else:  #241 (line in Coconut source)
    @_coconut_match_params('0 frame', {"frame": '_coconut.typing.Optional[_types.FrameType]', "return": '_coconut.typing.Optional[(_coconut.typing.Tuple[_types.FrameType, _coconut.typing.Optional[_types.FrameType]])]'})  #241 (line in Coconut source)
    def _unwind(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #241 (line in Coconut source)
        """Steps from a frame to its caller, for unfold."""  #241 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #241 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #241 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #241 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #241 (line in Coconut source)
        if TYPE_CHECKING:  #241 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #241 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #241 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #241 (line in Coconut source)
        if not _coconut_match_check_1:  #244 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #244 (line in Coconut source)
            if _coconut_match_args_len == 1:  #244 (line in Coconut source)
                if _coconut_match_args[0] is None:  #244 (line in Coconut source)
                    if not _coconut_match_kwargs:  #244 (line in Coconut source)
                        _coconut_match_check_1 = True  #244 (line in Coconut source)

            if _coconut_match_check_1:  #244 (line in Coconut source)

                    return None  #244 (line in Coconut source)

        if not _coconut_match_check_1:  #245 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #245 (line in Coconut source)
            _coconut_match_set_name_frame = _coconut_sentinel  #245 (line in Coconut source)
            if TYPE_CHECKING:  #245 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #245 (line in Coconut source)
                frame = _coconut_sentinel  #245 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("frame" in _coconut_match_kwargs)):  #245 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("frame")  #245 (line in Coconut source)
                _coconut_match_set_name_frame = _coconut_match_temp_3  #245 (line in Coconut source)
                if not _coconut_match_kwargs:  #245 (line in Coconut source)
                    _coconut_match_check_1 = True  #245 (line in Coconut source)
            if _coconut_match_check_1:  #245 (line in Coconut source)
                if _coconut_match_set_name_frame is not _coconut_sentinel:  #245 (line in Coconut source)
                    frame = _coconut_match_set_name_frame  #245 (line in Coconut source)

            if _coconut_match_check_1:  #245 (line in Coconut source)

                    return (frame, frame.f_back)  #245 (line in Coconut source)



        if _coconut_match_check_1 is False:  #241 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _unwind:', _coconut_match_args)  #241 (line in Coconut source)




def _throw_after(frame: _types.FrameType, thread: _threading.Thread, exc: BaseException) -> None:  #248 (line in Coconut source)
    """Throws exc to thread once it has left frame."""  #249 (line in Coconut source)
    while thread.ident is not None and _is_running(frame, thread.ident):  #250 (line in Coconut source)
        _time.sleep(0.0005)  #251 (line in Coconut source)
    _throw_to(thread, exc)  #252 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_throw_after)  #248 (line in Coconut source)


def _throwing_again(hook: _coconut.typing.Callable[[T.Any], T.Any]) -> _coconut.typing.Callable[[T.Any], T.Any]:  #255 (line in Coconut source)
    """
    A sys.unraisablehook that doesn't lose asynchronous exceptions. Python
    ignores an exception raised in a finalizer or a weak reference's
    callback, telling only this hook; if the exception was thrown to the
    thread, and only happened to arrive while it was in one, it's thrown
    again (from another thread, once this hook is over, since Python
    ignores what's raised in the hook too).
    """  #263 (line in Coconut source)

    def throw_again(unraisable: T.Any) -> None:  #265 (line in Coconut source)
        exc = unraisable.exc_value  #266 (line in Coconut source)
        if getattr(exc, "_thrown_to", None) != _threading.get_ident():  #267 (line in Coconut source)
            hook(unraisable)  #268 (line in Coconut source)
        else:  #269 (line in Coconut source)
            _threading.Thread(target=_coconut_partial(_throw_after, _sys._getframe(), _threading.current_thread(), exc), daemon=True).start()  #270 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(throw_again, None, {"T": lambda: T})  #265 (line in Coconut source)


    setattr(throw_again, "_throws_again", True)  # NOQA (initialization)  #274 (line in Coconut source)
    return throw_again  #275 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_throwing_again)  #255 (line in Coconut source)


def _throw_to(thread: _threading.Thread, exc: BaseException) -> None:  #278 (line in Coconut source)
    """Throws exc to thread: at once if it's unmasked, or when it unmasks or waits if it's masked."""  #279 (line in Coconut source)
    if thread is _threading.current_thread():  #280 (line in Coconut source)
        raise exc  #281 (line in Coconut source)
    tid = thread.ident  #282 (line in Coconut source)
    if tid is None:  #283 (line in Coconut source)
        return  #284 (line in Coconut source)
    key = object()  #285 (line in Coconut source)
    try:  #286 (line in Coconut source)
        _throwing[key] = (tid, exc)  # NOQA (announcing the throw)  #287 (line in Coconut source)
        if getattr(thread, "_finished", False) or getattr(exc, "_withdrawn", False) or not thread.is_alive():  #288 (line in Coconut source)
            pass  #289 (line in Coconut source)
        elif (isinstance)(_mask_states.get(tid, Unmasked()), Unmasked):  #290 (line in Coconut source)
            _async_raise(tid, exc)  #291 (line in Coconut source)
        else:  #292 (line in Coconut source)
            _pending.setdefault(tid, _deque()).append(exc)  # NOQA (exceptions waiting for a masked thread)  #293 (line in Coconut source)
    finally:  #294 (line in Coconut source)
        _throwing.pop(key, None)  # NOQA (the throw is done)  #295 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_throw_to)  #278 (line in Coconut source)


def _withdraw(exc: BaseException) -> None:  #298 (line in Coconut source)
    """
    Forgets an exception that was thrown to this thread but hasn't arrived,
    and any later throw of it; the thread has to be masked. (In GHC, throwTo
    waits for the exception to arrive, so killing the thread that threw it
    does this.)
    """  #304 (line in Coconut source)
    setattr(exc, "_withdrawn", True)  # NOQA (withdrawing the exception)  #305 (line in Coconut source)
    _wait_for_throws(lambda _, thrown: thrown is exc)  #306 (line in Coconut source)
    queue = _pending.get(_threading.get_ident())  #307 (line in Coconut source)
    if queue and exc in queue:  #308 (line in Coconut source)
        queue.remove(exc)  # NOQA (exceptions waiting for this thread)  #309 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_withdraw)  #298 (line in Coconut source)


__all__ = ["MaskingState", "Unmasked", "MaskedInterruptible", "MaskedUninterruptible"]  #312 (line in Coconut source)
