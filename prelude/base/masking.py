#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa4e27ed5

# Compiled with Coconut version 3.4.0-post_dev144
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
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



if TYPE_CHECKING:  #15 (line in Coconut source)
    import typing as T  #15 (line in Coconut source)
else:  #15 (line in Coconut source)
    try:  #15 (line in Coconut source)
        T = _coconut.typing  #15 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #15 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #15 (line in Coconut source)
import ctypes as _ctypes  #16 (line in Coconut source)
import opcode as _opcode  #17 (line in Coconut source)
import signal as _signal  #18 (line in Coconut source)
import sys as _sys  #19 (line in Coconut source)
import threading as _threading  #20 (line in Coconut source)
import time as _time  #21 (line in Coconut source)
import types as _types  #22 (line in Coconut source)
from collections import deque as _deque  #23 (line in Coconut source)


class _coconut_union_MaskingState(_coconut.union_base):  #26 (line in Coconut source)
    """
    data MaskingState = Unmasked | MaskedInterruptible | MaskedUninterruptible
    """  #29 (line in Coconut source)
    __slots__ = ()  #26 (line in Coconut source)
    if TYPE_CHECKING:  #26 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Unmasked], _coconut.typing.Type[MaskedInterruptible], _coconut.typing.Type[MaskedUninterruptible]], ...]]'  #26 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_MaskingState]]'  #26 (line in Coconut source)
    else:  #26 (line in Coconut source)
        _coconut_union_variants = ('Unmasked', 'MaskedInterruptible', 'MaskedUninterruptible')  #26 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_MaskingState = _coconut.class_named(_coconut_py_str('MaskingState'))(_coconut_union_MaskingState)  #26 (line in Coconut source)
class Unmasked(_coconut_union_MaskingState, _coconut.collections.namedtuple("Unmasked", ()), _coconut.union_variant):  #30 (line in Coconut source)
    __slots__ = ()  #30 (line in Coconut source)
    _coconut_is_data = True  #30 (line in Coconut source)
    __match_args__ = ()  #30 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #30 (line in Coconut source)
    def __eq__(self, other):  #30 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #30 (line in Coconut source)
    def __hash__(self):  #30 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #30 (line in Coconut source)
    if not TYPE_CHECKING:  #30 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #30 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #30 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #30 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #30 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #30 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #30 (line in Coconut source)

class MaskedInterruptible(_coconut_union_MaskingState, _coconut.collections.namedtuple("MaskedInterruptible", ()), _coconut.union_variant):  #31 (line in Coconut source)
    __slots__ = ()  #31 (line in Coconut source)
    _coconut_is_data = True  #31 (line in Coconut source)
    __match_args__ = ()  #31 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #31 (line in Coconut source)
    def __eq__(self, other):  #31 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #31 (line in Coconut source)
    def __hash__(self):  #31 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #31 (line in Coconut source)
    if not TYPE_CHECKING:  #31 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #31 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #31 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #31 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #31 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #31 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #31 (line in Coconut source)

class MaskedUninterruptible(_coconut_union_MaskingState, _coconut.collections.namedtuple("MaskedUninterruptible", ()), _coconut.union_variant):  #32 (line in Coconut source)
    __slots__ = ()  #32 (line in Coconut source)
    _coconut_is_data = True  #32 (line in Coconut source)
    __match_args__ = ()  #32 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #32 (line in Coconut source)
    def __eq__(self, other):  #32 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #32 (line in Coconut source)
    def __hash__(self):  #32 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #32 (line in Coconut source)
    if not TYPE_CHECKING:  #32 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #32 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #32 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #32 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #32 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #32 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #32 (line in Coconut source)



#: each thread's masking state, by thread ident (absent means Unmasked)
if TYPE_CHECKING:  #26 (line in Coconut source)
    MaskingState: _coconut.typing.TypeAlias = Unmasked | MaskedInterruptible | MaskedUninterruptible  #26 (line in Coconut source)
else:  #26 (line in Coconut source)
    _coconut_union_MaskingState.__union_variants__ = (Unmasked, MaskedInterruptible, MaskedUninterruptible)  #26 (line in Coconut source)
    _coconut_union_MaskingState.__union__ = _coconut_union_MaskingState  #26 (line in Coconut source)
    MaskingState = _coconut_union_MaskingState  #26 (line in Coconut source)

_mask_states: T.Dict[int, MaskingState] = {}  #36 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #36 (line in Coconut source)
#: the exceptions thrown to each thread while it was masked
_pending: T.Dict[int, _deque[BaseException]] = {}  #38 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #38 (line in Coconut source)
#: the throws in progress: the target's ident and the exception, by a key for each
_throwing: T.Dict[object, (_coconut.typing.Tuple[int, BaseException])] = {}  #40 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #40 (line in Coconut source)
#: the last exception raised in each thread from another, and the traceback that it had before, until it's clear what became of it
_arriving: T.Dict[int, (_coconut.typing.Tuple[BaseException, _coconut.typing.Optional[_types.TracebackType]])] = {}  #42 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #42 (line in Coconut source)


@_coconut_tco  #45 (line in Coconut source)
def _masking_state() -> MaskingState:  #45 (line in Coconut source)
    """This thread's masking state."""  #46 (line in Coconut source)
    return _coconut_tail_call_of(_mask_states.get)(_threading.get_ident(), Unmasked())  #47 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_masking_state)  #45 (line in Coconut source)


if TYPE_CHECKING:  #50 (line in Coconut source)
    def _stronger(old: MaskingState, state: MaskingState) -> MaskingState:  #50 (line in Coconut source)
        """The masking state that masking with state from old gives (masking never weakens a mask)."""  #50 (line in Coconut source)

        if _coconut.isinstance(old, MaskedUninterruptible):  #53 (line in Coconut source)
            _coconut_case_old_0 = old  #53 (line in Coconut source)
            return _coconut_case_old_0  #53 (line in Coconut source)
        return state  #54 (line in Coconut source)


else:  #50 (line in Coconut source)
    @_coconut_match_params('0 old, state', {"old": 'MaskingState', "state": 'MaskingState', "return": 'MaskingState'})  #50 (line in Coconut source)
    def _stronger(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #50 (line in Coconut source)
        """The masking state that masking with state from old gives (masking never weakens a mask)."""  #50 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #50 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #50 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #50 (line in Coconut source)
        if not _coconut_match_check_0:  #53 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("old" not in _coconut_match_kwargs):  #53 (line in Coconut source)
                _coconut_match_set_name_old = _coconut_match_args[0]  #53 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #53 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, MaskedUninterruptible):  #53 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is MaskedUninterruptible and _coconut.len(_coconut_match_temp_0) == 0 else _coconut_match_data_fields(_coconut_match_temp_0, MaskedUninterruptible, 'MaskedUninterruptible', 0)  #53 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #53 (line in Coconut source)
                        if not _coconut_match_kwargs:  #53 (line in Coconut source)
                            _coconut_match_check_0 = True  #53 (line in Coconut source)
            if _coconut_match_check_0:  #53 (line in Coconut source)
                old = _coconut_match_set_name_old  #53 (line in Coconut source)

                return old  #53 (line in Coconut source)

        if not _coconut_match_check_0:  #54 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("state" in _coconut_match_kwargs)):  #54 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("state")  #54 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_temp_2  #54 (line in Coconut source)
                if not _coconut_match_kwargs:  #54 (line in Coconut source)
                    _coconut_match_check_0 = True  #54 (line in Coconut source)
            if _coconut_match_check_0:  #54 (line in Coconut source)
                state = _coconut_match_set_name_state  #54 (line in Coconut source)

                return state  #54 (line in Coconut source)



        if _coconut_match_check_0 is False:  #50 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _stronger', _coconut_match_args, _coconut_match_kwargs)  #50 (line in Coconut source)




def _wait_for_throws(concerning: _coconut.typing.Callable[[int, BaseException], bool]) -> None:  #57 (line in Coconut source)
    """Waits until no throw in progress is one that concerns us (they only take an instant)."""  #58 (line in Coconut source)
    while _throwing and any(  #59 (line in Coconut source)
        (concerning(tid, exc) for tid, exc in tuple(_throwing.values()))):  #60 (line in Coconut source)
        _time.sleep(0)  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wait_for_throws)  #57 (line in Coconut source)


def _raise_pending(me: int) -> None:  #65 (line in Coconut source)
    """
    Raises the first exception that's waiting for this thread, if any. The rest go on
    waiting for the next time that one can arrive, as those who throw them do in GHC: a
    thread that handles the first, like one that's asked to stop and then killed, still
    has to get the second.
    """  #71 (line in Coconut source)
    queue = _pending.get(me)  #72 (line in Coconut source)
    if queue:  #73 (line in Coconut source)
        exc = queue.popleft()  # NOQA (exceptions waiting for this thread)  #74 (line in Coconut source)
        raise exc  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_raise_pending)  #65 (line in Coconut source)


def _raises_again(code: bytes, at: int) -> bool:  #78 (line in Coconut source)
    """
    Whether a function whose last instruction was at that place ended with a
    finally block, or with except clauses that were all for something else.
    (Before 3.11, one that raises something else can end the same way.)
    """  #83 (line in Coconut source)
    return code[at] == _opcode.opmap["RERAISE"] and (  #84 (line in Coconut source)
        _sys.version_info >= (3, 11) or _opcode.opmap["RAISE_VARARGS"] not in code[::2])  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_raises_again)  #78 (line in Coconut source)


@_coconut_tco  #89 (line in Coconut source)
def _was_swallowed(me: int, exc: BaseException) -> _coconut.typing.Optional[bool]:  #89 (line in Coconut source)
    """
    Whether an exception that arrived in this thread was dropped by C code
    (None if it's still being handled). When a socket that was never closed
    is finalized, for example, Python calls the warnings module, and ignores
    whatever it raises.

    An exception's traceback gets each frame that it goes through, so it was
    dropped if the last of them ended by raising it.
    """  #98 (line in Coconut source)
    last = exc.__traceback__  #99 (line in Coconut source)
    if last is None:  #100 (line in Coconut source)
        return False  #101 (line in Coconut source)
    elif _is_running(last.tb_frame, me):  #102 (line in Coconut source)
        # (either in a handler, or a finally block, or else it was caught)
        return None if exc in _coconut_iter_getitem(unfold(_context, _sys.exc_info()[1]), _coconut.slice(None, 100)) else False  #104 (line in Coconut source)
    at = last.tb_frame.f_lasti  #105 (line in Coconut source)
    if TYPE_CHECKING:  #106 (line in Coconut source)
        return at == last.tb_lasti or _raises_again(last.tb_frame.f_code.co_code, at)  #106 (line in Coconut source)
    else:  #106 (line in Coconut source)
        _coconut_tail_operand_0 = at == last.tb_lasti  #106 (line in Coconut source)
        if _coconut_tail_operand_0:  #106 (line in Coconut source)
            return _coconut_tail_operand_0  #106 (line in Coconut source)
        return _coconut_tail_call_of(_raises_again)(last.tb_frame.f_code.co_code, at)  #106 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_was_swallowed)  #89 (line in Coconut source)


if TYPE_CHECKING:  #109 (line in Coconut source)
    def _context(exc: _coconut.typing.Optional[BaseException]) -> _coconut.typing.Optional[(_coconut.typing.Tuple[BaseException, _coconut.typing.Optional[BaseException]])]:  #109 (line in Coconut source)
        """Steps from an exception to the one being handled when it was raised, for unfold."""  #109 (line in Coconut source)

        if exc is None:  #112 (line in Coconut source)
            return None  #112 (line in Coconut source)
        return (exc, exc.__context__)  #113 (line in Coconut source)


else:  #109 (line in Coconut source)
    @_coconut_match_params('0 exc', {"exc": '_coconut.typing.Optional[BaseException]', "return": '_coconut.typing.Optional[(_coconut.typing.Tuple[BaseException, _coconut.typing.Optional[BaseException]])]'})  #109 (line in Coconut source)
    def _context(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #109 (line in Coconut source)
        """Steps from an exception to the one being handled when it was raised, for unfold."""  #109 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #109 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #109 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #109 (line in Coconut source)
        if not _coconut_match_check_1:  #112 (line in Coconut source)
            if _coconut_match_args_len == 1:  #112 (line in Coconut source)
                if _coconut_match_args[0] is None:  #112 (line in Coconut source)
                    if not _coconut_match_kwargs:  #112 (line in Coconut source)
                        _coconut_match_check_1 = True  #112 (line in Coconut source)
            if _coconut_match_check_1:  #112 (line in Coconut source)

                return None  #112 (line in Coconut source)

        if not _coconut_match_check_1:  #113 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("exc" in _coconut_match_kwargs)):  #113 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("exc")  #113 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_match_temp_3  #113 (line in Coconut source)
                if not _coconut_match_kwargs:  #113 (line in Coconut source)
                    _coconut_match_check_1 = True  #113 (line in Coconut source)
            if _coconut_match_check_1:  #113 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #113 (line in Coconut source)

                return (exc, exc.__context__)  #113 (line in Coconut source)



        if _coconut_match_check_1 is False:  #109 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _context', _coconut_match_args, _coconut_match_kwargs)  #109 (line in Coconut source)




def _recover(me: int) -> None:  #116 (line in Coconut source)
    """If the last exception thrown to this thread arrived but was swallowed, it's waiting for the thread again."""  #117 (line in Coconut source)
    exc, before = _arriving[me]  #118 (line in Coconut source)
    # after these, it isn't still on its way, so if it has no new traceback it was
    # dropped before it was made (which before Python 3.12 is only when it's handled)
    _wait_for_throws(lambda tid, _: tid == me)  #121 (line in Coconut source)
    _checkpoint()  #122 (line in Coconut source)
    swallowed = exc.__traceback__ is before or _was_swallowed(me, exc)  #123 (line in Coconut source)
    if swallowed is None:  #124 (line in Coconut source)
        return  #125 (line in Coconut source)
    _arriving.pop(me, None)  # NOQA (it's clear what became of it)  #126 (line in Coconut source)
    if swallowed and not getattr(exc, "_withdrawn", False):  #127 (line in Coconut source)
        _pending.setdefault(me, _deque()).appendleft(exc)  # NOQA (exceptions waiting for this thread)  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_recover)  #116 (line in Coconut source)


def _checkpoint() -> None:  #131 (line in Coconut source)
    """Python delivers a thrown exception by the time a function has been called, so calling this lets it arrive."""  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_checkpoint)  #131 (line in Coconut source)


def _set_mask(me: int, state: MaskingState, unwinding: bool=False) -> None:  #135 (line in Coconut source)
    """
    Sets this thread's masking state. Afterwards, no exception from before
    is still on its way: it's raised from here, as is the first exception
    waiting for the thread if this unmasks it (unless another one is unwinding,
    whose handler comes first, and then masks, so that it's raised after that).
    """  #141 (line in Coconut source)
    _mask_states[me] = state  # NOQA (per-thread masking state)  #142 (line in Coconut source)
    _wait_for_throws(lambda tid, _: tid == me)  #143 (line in Coconut source)
    _checkpoint()  #144 (line in Coconut source)
    if me in _arriving:  #145 (line in Coconut source)
        _recover(me)  #146 (line in Coconut source)
    if (_coconut.isinstance)(state, Unmasked) and not unwinding:  #147 (line in Coconut source)
        _raise_pending(me)  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set_mask)  #135 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #151 (line in Coconut source)

@_coconut_tco  #152 (line in Coconut source)
def _with_mask(state: MaskingState, func: _coconut.typing.Callable[[], _coconut_typevar_A_0]) -> _coconut_typevar_A_0:  #151 (line in Coconut source)
    """func(), with the given masking state."""  #152 (line in Coconut source)
    me = _threading.get_ident()  #153 (line in Coconut source)
    old = _mask_states.get(me, Unmasked())  #154 (line in Coconut source)
    if old == state:  #155 (line in Coconut source)
        return _coconut_tail_call_of(func)()  #156 (line in Coconut source)
    try:  #157 (line in Coconut source)
        _set_mask(me, state)  #158 (line in Coconut source)
        result = func()  #159 (line in Coconut source)
        _mask_states[me] = old  # NOQA (per-thread masking state)  #160 (line in Coconut source)
    except BaseException:  #161 (line in Coconut source)
        # (this comes first, before a throw can interrupt)
        _mask_states[me] = old  # NOQA (per-thread masking state)  #163 (line in Coconut source)
        _set_mask(me, old, unwinding=True)  #164 (line in Coconut source)
        raise  #165 (line in Coconut source)
    _set_mask(me, old)  #166 (line in Coconut source)
    return result  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_mask)  #151 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #170 (line in Coconut source)

@_coconut_tco  #174 (line in Coconut source)
def _masked(func: _coconut.typing.Callable[[], _coconut_typevar_A_1]) -> _coconut_typevar_A_1:  #170 (line in Coconut source)
    """
    func(), masked, so that an exception from another thread can only arrive
    where it waits; use this around anything that holds a lock
    """  #174 (line in Coconut source)
    return _coconut_tail_call_of(_with_mask)(_stronger(_masking_state(), MaskedInterruptible()), func)  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_masked)  #170 (line in Coconut source)


@_coconut_tco  #178 (line in Coconut source)
def _start(thread: _threading.Thread) -> None:  #178 (line in Coconut source)
    """
    Starts a thread, masked. Until Python 3.12, a thread that's starting has the ident of
    the one that starts it for a moment, so an exception that's thrown to that one could
    end the new one instead, before it has said that it's there, which start waits for.
    """  #183 (line in Coconut source)
    return _coconut_tail_call_of(_masked)(thread.start)  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_start)  #178 (line in Coconut source)


def _interruptible_point() -> None:  #187 (line in Coconut source)
    """
    Raises the first exception thrown to this thread, unless it's masked
    uninterruptibly (an unmasked thread gets them at once, except for one
    that was swallowed).
    """  #192 (line in Coconut source)
    me = _threading.get_ident()  #193 (line in Coconut source)
    if me in _arriving:  #194 (line in Coconut source)
        _recover(me)  #195 (line in Coconut source)
    if me in _pending and not (_coconut.isinstance)(_mask_states.get(me), MaskedUninterruptible):  #196 (line in Coconut source)
        _raise_pending(me)  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_interruptible_point)  #187 (line in Coconut source)


def _run_forked(state: MaskingState, func: _coconut.typing.Callable[[], T.Any]) -> None:  #200 (line in Coconut source)
    """
    Runs a forked thread's function with the given masking state. When it's
    done, the thread is marked as finished without unmasking, so that an
    exception thrown to it while it was masked is dropped (as GHC drops one
    thrown to a finished thread); this also forgets the thread's masking
    state, since a later thread can get the same ident.
    """  #207 (line in Coconut source)
    me = _threading.get_ident()  #208 (line in Coconut source)
    _mask_states[me] = state  # NOQA (per-thread masking state)  #209 (line in Coconut source)
    try:  #210 (line in Coconut source)
        try:  #211 (line in Coconut source)
            func()  #212 (line in Coconut source)
        finally:  #213 (line in Coconut source)
            _set_mask(me, MaskedUninterruptible())  #214 (line in Coconut source)
    finally:  #215 (line in Coconut source)
        setattr(_threading.current_thread(), "_finished", True)  # NOQA (so that _throw_to leaves it alone)  #216 (line in Coconut source)
        _wait_for_throws(lambda tid, _: tid == me)  #217 (line in Coconut source)
        _mask_states.pop(me, None)  # NOQA (per-thread masking state)  #218 (line in Coconut source)
        _pending.pop(me, None)  # NOQA (exceptions waiting for this thread)  #219 (line in Coconut source)
        _arriving.pop(me, None)  # NOQA (what was thrown to this thread)  #220 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_forked)  #200 (line in Coconut source)


def _wait_for_start(thread: _threading.Thread) -> None:  #223 (line in Coconut source)
    """Waits until a thread running _run_forked has its masking state, before which nothing should be thrown to it."""  #224 (line in Coconut source)
    while thread.ident not in _mask_states and not getattr(thread, "_finished", False):  #225 (line in Coconut source)
        _time.sleep(0)  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wait_for_start)  #223 (line in Coconut source)


class _Wait():  #229 (line in Coconut source)
    """
    A thread's current wait: whether what it's waiting for has happened, the
    exception (type) for when it never will, how
    many times it has checked, and the state that every thread's wait was in
    when it first looked as if none of them could end.
    """  #235 (line in Coconut source)
    __slots__ = ("ready", "blocked", "steps", "stuck", "won")  #236 (line in Coconut source)

    def __init__(self, ready: _coconut.typing.Callable[[], bool], blocked: _coconut.typing.Callable[[], BaseException]) -> None:  #238 (line in Coconut source)
        self.blocked = blocked  # NOQA (initialization)  #239 (line in Coconut source)
        self.ready = ready  # NOQA (initialization)  #240 (line in Coconut source)
        self.steps = 0  # NOQA (counted by the waiting thread)  #241 (line in Coconut source)
        self.stuck: T.Dict[int, (_coconut.typing.Tuple[_Wait, int])] = {}  # NOQA (kept by the waiting thread)  #242 (line in Coconut source)
        self.won = False  # NOQA (set by a thread that throws once it's ready)  #243 (line in Coconut source)


    @_coconut_tco  #245 (line in Coconut source)
    def is_over(self) -> bool:  #245 (line in Coconut source)
        """Whether it's ready, for a thread that's thrown to the one that waits."""  #246 (line in Coconut source)
        # (it can stop waiting meanwhile, and then this may not be defined any more)
        return _coconut_tail_call_of(safe_call(self.ready).result_or)(True)  #248 (line in Coconut source)


    @_coconut_tco  #250 (line in Coconut source)
    def is_done(self) -> bool:  #250 (line in Coconut source)
        """Whether it's ready. Raises an exception that came before it was."""  #251 (line in Coconut source)
        if self.won and self.ready():  #252 (line in Coconut source)
            return True  #253 (line in Coconut source)
        self.won = False  # NOQA (an exception was thrown after all)  #254 (line in Coconut source)
        _interruptible_point()  #255 (line in Coconut source)
        return _coconut_tail_call_of(self.ready)()  #256 (line in Coconut source)


    #: what each blocked thread is waiting for, by thread ident

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #256 (line in Coconut source)

_waits: T.Dict[int, _Wait] = {}  #260 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #260 (line in Coconut source)


#: which of the prelude's own threads have nothing to do, by thread ident
_idle: T.Dict[int, _coconut.typing.Callable[[], bool]] = {}  #264 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #264 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #267 (line in Coconut source)

def _idly(wait: _coconut.typing.Callable[[], _coconut_typevar_A_2], is_idle: _coconut.typing.Callable[[], bool]) -> _coconut_typevar_A_2:  #267 (line in Coconut source)
    """
    What wait gives, for a thread that only starts others when something outside the
    program happens, so that it doesn't keep those that are blocked from being told.
    """  #271 (line in Coconut source)
    me = _threading.get_ident()  #272 (line in Coconut source)
    _idle[me] = is_idle  # NOQA (as long as it waits)  #273 (line in Coconut source)
    try:  #274 (line in Coconut source)
        return wait()  #275 (line in Coconut source)
    finally:  #276 (line in Coconut source)
        _idle.pop(me, None)  # NOQA (as long as it waits)  #277 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_idly)  #267 (line in Coconut source)


def _handles_signals() -> bool:  #280 (line in Coconut source)
    """Whether the program has signal handlers, which could wake a thread at any time."""  #281 (line in Coconut source)
    return any(  #282 (line in Coconut source)
        (callable(handler) and handler is not _signal.default_int_handler  #283 (line in Coconut source)
        for handler in map(_signal.getsignal, _signal.valid_signals())))  #284 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_handles_signals)  #280 (line in Coconut source)


def _deadlocked(wait: _Wait) -> bool:  #288 (line in Coconut source)
    """
    Whether no thread can ever be woken: every Python thread (running code
    outside the prelude counts as being able to wake the others) is in the
    same wait as when this first looked, none of them has what it's waiting
    for, and each has checked since then, so that no exception thrown to one
    of them can still be on its way.
    """  #295 (line in Coconut source)
    idle = {tid for tid, is_idle in tuple(_idle.items()) if is_idle()}  #296 (line in Coconut source)
    if len(_waits) + len(idle) < _threading.active_count():  #297 (line in Coconut source)
        return False  #298 (line in Coconut source)
    waits = {tid: _waits.get(tid) for tid in _sys._current_frames() if tid not in idle}  #299 (line in Coconut source)
    if waits != {tid: w for tid, (w, _) in wait.stuck.items()}:  #300 (line in Coconut source)
        wait.stuck = {tid: (w, w.steps) for tid, w in waits.items() if w is not None}  # NOQA (starting over)  #301 (line in Coconut source)
        return False  #302 (line in Coconut source)
    return (  #303 (line in Coconut source)
        all((w.steps >= steps + 2 and not w.ready() for w, steps in wait.stuck.values()))  #304 (line in Coconut source)
        and all((_waits.get(tid) is w for tid, w in waits.items()))  #305 (line in Coconut source)
        and not _handles_signals())  #306 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_deadlocked)  #288 (line in Coconut source)


def _wait_until(  #310 (line in Coconut source)
    step: _coconut.typing.Callable[[], T.Any],  #311 (line in Coconut source)
    ready: _coconut.typing.Callable[[], bool],  #312 (line in Coconut source)
    blocked: _coconut.typing.Callable[[], BaseException]  #313 (line in Coconut source)
    ) -> None:  #314 (line in Coconut source)
    """
    Repeats step, which should wait for a moment, until ready(), as an
    interruptible operation: as in GHC, exceptions thrown to the thread
    arrive while it waits, even inside mask (but not uninterruptibleMask),
    so a thread blocked on an MVar or in atomically can be killed. The steps
    have to be short, since Python only delivers an asynchronous exception
    between bytecodes. Raises blocked() if no thread can make it ready.
    """  #322 (line in Coconut source)
    if ready():  #323 (line in Coconut source)
        return  #324 (line in Coconut source)
    me = _threading.get_ident()  #325 (line in Coconut source)
    outer = _waits.get(me)  # (a signal handler or finalizer can wait while its thread does)  #326 (line in Coconut source)
    wait = _Wait(ready, blocked)  #327 (line in Coconut source)
    _waits[me] = wait  # NOQA (each thread's current wait)  #328 (line in Coconut source)
    try:  #329 (line in Coconut source)
        # (whichever came first wins: if an exception didn't, a killed thread
        #  could take, and lose, something that was meant for another; and if
        #  what it waited for didn't, a masked thread could be interrupted by
        #  something that needn't wait)
        while not wait.is_done():  #334 (line in Coconut source)
            step()  #335 (line in Coconut source)
            wait.steps += 1  # NOQA (counting steps)  #336 (line in Coconut source)
            if _deadlocked(wait):  #337 (line in Coconut source)
                raise blocked()  #338 (line in Coconut source)
    finally:  #339 (line in Coconut source)
        if outer is None:  #340 (line in Coconut source)
            _waits.pop(me, None)  # NOQA (each thread's current wait)  #341 (line in Coconut source)
        else:  #342 (line in Coconut source)
            _waits[me] = outer  # NOQA (each thread's current wait)  #343 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wait_until)  #310 (line in Coconut source)


@_coconut_tco  #346 (line in Coconut source)
def _wait_on(  #346 (line in Coconut source)
    cond: _threading.Condition,  #347 (line in Coconut source)
    ready: _coconut.typing.Callable[[], bool],  #348 (line in Coconut source)
    blocked: _coconut.typing.Callable[[], BaseException]) -> None:  #349 (line in Coconut source)
    """_wait_until for something that's announced on cond, which the caller holds."""  #351 (line in Coconut source)
    return _coconut_tail_call_of(_wait_until)(lambda: cond.wait(0.05), ready, blocked)  #352 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wait_on)  #346 (line in Coconut source)


def _async_raise(thread_ident: int, exc: BaseException) -> None:  #355 (line in Coconut source)
    """Raises exc in another thread (CPython raises an instance of the class it's given, so the class makes exc itself)."""  #356 (line in Coconut source)
    if not getattr(_sys.unraisablehook, "_throws_again", False):  #357 (line in Coconut source)
        _sys.unraisablehook = _throwing_again(_sys.unraisablehook)  # NOQA (see _throwing_again)  #358 (line in Coconut source)
    # (what became of an exception that's thrown to several threads can't be told, since it has only one traceback)
    if getattr(exc, "_thrown_to", thread_ident) == thread_ident:  #360 (line in Coconut source)
        _arriving[thread_ident] = (exc, exc.__traceback__)  # NOQA (in case it's swallowed)  #361 (line in Coconut source)
    else:  #362 (line in Coconut source)
        _arriving.pop(getattr(exc, "_thrown_to"), None)  # NOQA (see above)  #363 (line in Coconut source)
    setattr(exc, "_thrown_to", thread_ident)  # NOQA (so that _throwing_again can recognize it)  #364 (line in Coconut source)
    def _coconut_lambda_0(cls, *args, **kwargs):  #368 (line in Coconut source)
        return exc  #368 (line in Coconut source)

    carrier = type(  #365 (line in Coconut source)
        type(exc).__name__,  #366 (line in Coconut source)
        (type(exc),),  #367 (line in Coconut source)
        {"__new__": (_coconut_lambda_0)})  #368 (line in Coconut source)
    _ctypes.pythonapi.PyThreadState_SetAsyncExc(  #370 (line in Coconut source)
        _ctypes.c_ulong(thread_ident), _ctypes.py_object(carrier))  #371 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_async_raise)  #355 (line in Coconut source)


def _is_running(frame: _types.FrameType, tid: int) -> bool:  #375 (line in Coconut source)
    """Whether frame is on the stack of the thread with ident tid."""  #376 (line in Coconut source)
    return frame in unfold(_unwind, _sys._current_frames().get(tid))  #377 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_running)  #375 (line in Coconut source)


if TYPE_CHECKING:  #380 (line in Coconut source)
    def _unwind(frame: _coconut.typing.Optional[_types.FrameType]) -> _coconut.typing.Optional[(_coconut.typing.Tuple[_types.FrameType, _coconut.typing.Optional[_types.FrameType]])]:  #380 (line in Coconut source)
        """Steps from a frame to its caller, for unfold."""  #380 (line in Coconut source)

        if frame is None:  #383 (line in Coconut source)
            return None  #383 (line in Coconut source)
        return (frame, frame.f_back)  #384 (line in Coconut source)


else:  #380 (line in Coconut source)
    @_coconut_match_params('0 frame', {"frame": '_coconut.typing.Optional[_types.FrameType]', "return": '_coconut.typing.Optional[(_coconut.typing.Tuple[_types.FrameType, _coconut.typing.Optional[_types.FrameType]])]'})  #380 (line in Coconut source)
    def _unwind(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #380 (line in Coconut source)
        """Steps from a frame to its caller, for unfold."""  #380 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #380 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #380 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #380 (line in Coconut source)
        if not _coconut_match_check_2:  #383 (line in Coconut source)
            if _coconut_match_args_len == 1:  #383 (line in Coconut source)
                if _coconut_match_args[0] is None:  #383 (line in Coconut source)
                    if not _coconut_match_kwargs:  #383 (line in Coconut source)
                        _coconut_match_check_2 = True  #383 (line in Coconut source)
            if _coconut_match_check_2:  #383 (line in Coconut source)

                return None  #383 (line in Coconut source)

        if not _coconut_match_check_2:  #384 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("frame" in _coconut_match_kwargs)):  #384 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("frame")  #384 (line in Coconut source)
                _coconut_match_set_name_frame = _coconut_match_temp_4  #384 (line in Coconut source)
                if not _coconut_match_kwargs:  #384 (line in Coconut source)
                    _coconut_match_check_2 = True  #384 (line in Coconut source)
            if _coconut_match_check_2:  #384 (line in Coconut source)
                frame = _coconut_match_set_name_frame  #384 (line in Coconut source)

                return (frame, frame.f_back)  #384 (line in Coconut source)



        if _coconut_match_check_2 is False:  #380 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _unwind', _coconut_match_args, _coconut_match_kwargs)  #380 (line in Coconut source)




def _throw_after(  #387 (line in Coconut source)
    frame: _types.FrameType,  #388 (line in Coconut source)
    thread: _threading.Thread,  #389 (line in Coconut source)
    exc: BaseException  #390 (line in Coconut source)
    ) -> None:  #391 (line in Coconut source)
    """Throws exc to thread once it has left frame."""  #392 (line in Coconut source)
    while thread.ident is not None and _is_running(frame, thread.ident):  #393 (line in Coconut source)
        _time.sleep(0.0005)  #394 (line in Coconut source)
    _throw_to(thread, exc)  #395 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_throw_after)  #387 (line in Coconut source)


def _throwing_again(hook: _coconut.typing.Callable[[T.Any], T.Any]) -> _coconut.typing.Callable[[T.Any], T.Any]:  #398 (line in Coconut source)
    """
    A sys.unraisablehook that doesn't lose asynchronous exceptions. Python
    ignores an exception raised in a finalizer or a weak reference's
    callback, telling only this hook; if the exception was thrown to the
    thread, and only happened to arrive while it was in one, it's thrown
    again (from another thread, once this hook is over, since Python
    ignores what's raised in the hook too).
    """  #406 (line in Coconut source)

    def throw_again(unraisable: T.Any) -> None:  #408 (line in Coconut source)
        exc = unraisable.exc_value  #409 (line in Coconut source)
        if getattr(exc, "_thrown_to", None) != _threading.get_ident():  #410 (line in Coconut source)
            hook(unraisable)  #411 (line in Coconut source)
        else:  #412 (line in Coconut source)
            _arriving.pop(_threading.get_ident(), None)  # NOQA (it's thrown again below)  #413 (line in Coconut source)
            _threading.Thread(  #414 (line in Coconut source)
                target=_coconut_partial(_throw_after, _sys._getframe(), _threading.current_thread(), exc),  #415 (line in Coconut source)
                daemon=True  #416 (line in Coconut source)
                ).start()  #417 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(throw_again, None, lambda: {"T": lambda: T})  #408 (line in Coconut source)


    setattr(throw_again, "_throws_again", True)  # NOQA (initialization)  #419 (line in Coconut source)
    return throw_again  #420 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_throwing_again)  #398 (line in Coconut source)


def _is_on_its_way(tid: int) -> bool:  #423 (line in Coconut source)
    """Whether an exception that was raised in a thread hasn't arrived there yet."""  #424 (line in Coconut source)
    exc, before = _arriving.get(tid, (None, None))  #425 (line in Coconut source)
    return exc is not None and exc.__traceback__ is before  #426 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_on_its_way)  #423 (line in Coconut source)


def _throw_next(thread: _threading.Thread, tid: int, exc: BaseException) -> None:  #429 (line in Coconut source)
    """Throws exc to thread once the one that's on its way there has arrived."""  #430 (line in Coconut source)
    while _is_on_its_way(tid) and thread.is_alive():  #431 (line in Coconut source)
        _time.sleep(0.0005)  #432 (line in Coconut source)
    _throw_to(thread, exc)  #433 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_throw_next)  #429 (line in Coconut source)


def _throw_to(thread: _threading.Thread, exc: BaseException) -> None:  #436 (line in Coconut source)
    """Throws exc to thread: at once if it's unmasked, or when it unmasks or waits if it's masked."""  #437 (line in Coconut source)
    if thread is _threading.current_thread():  #438 (line in Coconut source)
        raise exc  #439 (line in Coconut source)
    tid = thread.ident  #440 (line in Coconut source)
    if tid is not None and not _has_thrown(thread, tid, exc):  #441 (line in Coconut source)
        _start(_threading.Thread(target=_coconut_partial(_throw_next, thread, tid, exc), daemon=True))  #442 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_throw_to)  #436 (line in Coconut source)


def _has_thrown(thread: _threading.Thread, tid: int, exc: BaseException) -> bool:  #445 (line in Coconut source)
    """Throws exc, unless there's another on its way: Python only has room for one."""  #446 (line in Coconut source)
    key = object()  #447 (line in Coconut source)
    try:  #448 (line in Coconut source)
        _throwing[key] = (tid, exc)  # NOQA (announcing the throw)  #449 (line in Coconut source)
        if (  #450 (line in Coconut source)
            getattr(thread, "_finished", False)  #451 (line in Coconut source)
            or getattr(exc, "_withdrawn", False)  #452 (line in Coconut source)
            or not thread.is_alive()):  #453 (line in Coconut source)
            return True  #455 (line in Coconut source)
        elif (_coconut.isinstance)(_mask_states.get(tid, Unmasked()), (  #456 (line in Coconut source)
            MaskedInterruptible, MaskedUninterruptible)):  #457 (line in Coconut source)
            wait = _waits.get(tid)  #459 (line in Coconut source)
            if wait is not None and not _pending.get(tid) and wait.is_over():  #460 (line in Coconut source)
                wait.won = True  # NOQA (it isn't blocked any more)  #461 (line in Coconut source)
            _pending.setdefault(tid, _deque()).append(exc)  # NOQA (exceptions waiting for a masked thread)  #462 (line in Coconut source)
            return True  #463 (line in Coconut source)
        elif _is_on_its_way(tid):  #464 (line in Coconut source)
            return False  #465 (line in Coconut source)
        else:  #466 (line in Coconut source)
            _async_raise(tid, exc)  #467 (line in Coconut source)
            return True  #468 (line in Coconut source)
    finally:  #469 (line in Coconut source)
        _throwing.pop(key, None)  # NOQA (the throw is done)  #470 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_has_thrown)  #445 (line in Coconut source)


def _withdraw(exc: BaseException) -> None:  #473 (line in Coconut source)
    """
    Forgets an exception that was thrown to this thread but hasn't arrived,
    and any later throw of it; the thread has to be masked. (In GHC, throwTo
    waits for the exception to arrive, so killing the thread that threw it
    does this.)
    """  #479 (line in Coconut source)
    setattr(exc, "_withdrawn", True)  # NOQA (withdrawing the exception)  #480 (line in Coconut source)
    _wait_for_throws(lambda _, thrown: thrown is exc)  #481 (line in Coconut source)
    queue = _pending.get(_threading.get_ident())  #482 (line in Coconut source)
    if queue and exc in queue:  #483 (line in Coconut source)
        queue.remove(exc)  # NOQA (exceptions waiting for this thread)  #484 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_withdraw)  #473 (line in Coconut source)


__all__ = [  #487 (line in Coconut source)
    "MaskingState",  #488 (line in Coconut source)
    "Unmasked",  #489 (line in Coconut source)
    "MaskedInterruptible",  #490 (line in Coconut source)
    "MaskedUninterruptible"]  #491 (line in Coconut source)
