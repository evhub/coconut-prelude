#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x859a8e14

# Compiled with Coconut version 3.4.0-post_dev11
# This file was compiled from ../../../../prelude-source/Control/Concurrent/STM/TQueue.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Concurrent.STM.TQueue: unbounded transactional FIFO queues.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev11', '39', True)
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #5 (line in Coconut source)

from prelude.base.classes import seqM  #7 (line in Coconut source)
from prelude.base.classes import bind  #7 (line in Coconut source)
from prelude.base.classes import fmap  #7 (line in Coconut source)
from prelude.base.types import Maybe  #8 (line in Coconut source)
from prelude.base.types import Unit  #8 (line in Coconut source)
from prelude.base.types import Just  #8 (line in Coconut source)
from prelude.base.types import nothing  #8 (line in Coconut source)
from prelude.base.io import IO  #9 (line in Coconut source)
from prelude.Control.Monad.STM import STM  #10 (line in Coconut source)
from prelude.Control.Monad.STM import TVar  #10 (line in Coconut source)
from prelude.Control.Monad.STM import newTVar  #10 (line in Coconut source)
from prelude.Control.Monad.STM import readTVar  #10 (line in Coconut source)
from prelude.Control.Monad.STM import writeTVar  #10 (line in Coconut source)
from prelude.Control.Monad.STM import modifyTVar  #10 (line in Coconut source)
from prelude.Control.Monad.STM import retry  #10 (line in Coconut source)

#: a cons list: () or (head, tail)
if TYPE_CHECKING:  #13 (line in Coconut source)
    _Cons: _coconut.typing.TypeAlias = '_coconut.typing.Union[(_coconut.typing.Tuple[T.Any, _Cons]), Unit]'  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    _Cons = _coconut_type_alias('_Cons', '_coconut.typing.Union[(_coconut.typing.Tuple[T.Any, _Cons]), Unit]', _coconut.globals())  #13 (line in Coconut source)



def _items(xs: _Cons) -> _coconut.typing.Iterable[T.Any]:  #16 (line in Coconut source)
    """The items of a cons list, from its head."""  #17 (line in Coconut source)
    return ((map)(_coconut.operator.itemgetter((0)), (takewhile)(bool, (iterate)(_coconut.operator.itemgetter((1)), xs))))  #18 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_items)  #16 (line in Coconut source)


def _reversed(xs: _Cons) -> _Cons:  #26 (line in Coconut source)
    return reduce(lambda acc, x: (x, acc), _items(xs), ())  #27 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reversed)  #26 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #30 (line in Coconut source)
if TYPE_CHECKING:  #30 (line in Coconut source)
    class _coconut_data_fields_TQueue(_coconut.typing.Tuple['TVar', 'TVar'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #30 (line in Coconut source)
        __match_args__ = ('front', 'back')  #30 (line in Coconut source)
        def __new__(cls, front: 'TVar', back: 'TVar') -> 'TQueue[_coconut.typing.Any]':  #30 (line in Coconut source)
            raise _coconut.NotImplementedError()  #30 (line in Coconut source)
        @_coconut.property  #30 (line in Coconut source)
        def front(self) -> 'TVar':  #30 (line in Coconut source)
            raise _coconut.NotImplementedError()  #30 (line in Coconut source)
        @_coconut.property  #30 (line in Coconut source)
        def back(self) -> 'TVar':  #30 (line in Coconut source)
            raise _coconut.NotImplementedError()  #30 (line in Coconut source)
else:  #30 (line in Coconut source)
    class _coconut_data_fields_TQueue(_coconut.typing.NamedTuple("TQueue", [("front", 'TVar'), ("back", 'TVar')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #30 (line in Coconut source)
        __slots__ = ()  #30 (line in Coconut source)
class TQueue(_coconut_data_fields_TQueue[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #30 (line in Coconut source)
    """
    data TQueue a
    -- an unbounded FIFO queue: as in the stm package, a list to read from
    --  and a reversed list that writes go onto, so both are O(1) (amortized)
    """  #35 (line in Coconut source)
    __slots__ = ()  #30 (line in Coconut source)
    _coconut_is_data = True  #30 (line in Coconut source)
    __match_args__ = ('front', 'back')  #30 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #30 (line in Coconut source)
    def __eq__(self, other):  #30 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #30 (line in Coconut source)
    def __hash__(self):  #30 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #30 (line in Coconut source)
    if not TYPE_CHECKING:  #30 (line in Coconut source)
        front: TVar  #30 (line in Coconut source)
        back: TVar  #30 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #30 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #30 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #30 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #30 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (front, back,) = _coconut.data_field_getters(2)  #30 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #30 (line in Coconut source)

    def __repr__(self) -> str:  #36 (line in Coconut source)
        return "<TQueue>"  #36 (line in Coconut source)


#: newTQueue :: STM (TQueue a)

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('front', 'back'))  #36 (line in Coconut source)

newTQueue: STM[TQueue[T.Any]] = (bind)(newTVar(()), (lambda front: (fmap)(_coconut_partial(TQueue, front), newTVar(()))))  #40 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #40 (line in Coconut source)

#: newTQueueIO :: IO (TQueue a)
newTQueueIO: IO[TQueue[T.Any]] = IO(lambda: TQueue(TVar(()), TVar(())))  #43 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #43 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #46 (line in Coconut source)

@_coconut_tco  #46 (line in Coconut source)
def writeTQueue(q: TQueue[_coconut_typevar_A_1], value: _coconut_typevar_A_1) -> STM[Unit]:  #46 (line in Coconut source)
    """
    writeTQueue :: TQueue a -> a -> STM ()
    """  #49 (line in Coconut source)
    return _coconut_tail_call_of(modifyTVar)(q.back, lambda xs: (value, xs))  #50 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeTQueue)  #46 (line in Coconut source)


@_coconut_tco  #53 (line in Coconut source)
def _front(q: TQueue) -> STM:  #53 (line in Coconut source)
    """The list to read q from, moving the written items onto it once it's empty."""  #54 (line in Coconut source)
    return _coconut_tail_call_of((bind))(readTVar(q.front), (lambda front: STM.__pure__(front) if front else (bind)(readTVar(q.back), _coconut_partial(_refill, q))))  #55 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_front)  #53 (line in Coconut source)


def _refill(q: TQueue, back: _Cons) -> STM:  #58 (line in Coconut source)
    _coconut_where_front_0 = _reversed(back)  #60 (line in Coconut source)


    return (seqM)((seqM)(writeTVar(q.back, ()), writeTVar(q.front, _coconut_where_front_0)), STM.__pure__(_coconut_where_front_0))  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_refill)  #58 (line in Coconut source)


if TYPE_CHECKING:  #63 (line in Coconut source)
    @_coconut_tco  #63 (line in Coconut source)
    def _pop(q: TQueue, front: _Cons, wrap: _coconut.typing.Callable[[T.Any], T.Any], otherwise: STM) -> STM:  #63 (line in Coconut source)
        """Removes the head of q's front list, giving wrap(head), or gives otherwise if q is empty."""  #63 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #63 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(q: TQueue, front: _Cons, wrap: _coconut.typing.Callable[[T.Any], T.Any], otherwise: STM) -> None:  #63 (line in Coconut source)
        if _coconut.isinstance(front, _coconut.tuple) and _coconut.len(front) == 2 or _coconut.isinstance(front, _coconut.tuple) and _coconut.len(front) == 0:  #63 (line in Coconut source)
            pass  #63 (line in Coconut source)
        else:  #63 (line in Coconut source)
            _coconut.match_must_be_total(_coconut.tuple_leftover(front, front if not _coconut.isinstance(front, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #63 (line in Coconut source)

else:  #63 (line in Coconut source)
    @_coconut_tco  #63 (line in Coconut source)
    @_coconut_match_params('2 q, front, wrap, otherwise', {"q": 'TQueue', "front": '_Cons', "wrap": '_coconut.typing.Callable[[T.Any], T.Any]', "otherwise": 'STM', "return": 'STM'})  #64 (line in Coconut source)
    def _pop(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #63 (line in Coconut source)
        """Removes the head of q's front list, giving wrap(head), or gives otherwise if q is empty."""  #63 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #63 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #63 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #63 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #63 (line in Coconut source)
        if TYPE_CHECKING:  #63 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #63 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #63 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #63 (line in Coconut source)
        if not _coconut_match_check_0:  #66 (line in Coconut source)
            if TYPE_CHECKING or ((_coconut_match_args_len == 4)) and ((_coconut.isinstance(_coconut_match_args[1], (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence)) and _coconut.len(_coconut_match_args[1]) == 2):  #66 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #66 (line in Coconut source)
                _coconut_match_temp_0 = False  #66 (line in Coconut source)
                _coconut_match_set_name_q = _coconut_sentinel  #66 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #66 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #66 (line in Coconut source)
                _coconut_match_set_name_wrap = _coconut_sentinel  #66 (line in Coconut source)
                if TYPE_CHECKING:  #66 (line in Coconut source)
                    q = _coconut_sentinel  #66 (line in Coconut source)
                    x = _coconut_sentinel  #66 (line in Coconut source)
                    rest = _coconut_sentinel  #66 (line in Coconut source)
                    wrap = _coconut_sentinel  #66 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("q" not in _coconut_match_kwargs) and ("wrap" not in _coconut_match_kwargs):  #66 (line in Coconut source)
                    _coconut_match_set_name_q = _coconut_match_args[0]  #66 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1]  #66 (line in Coconut source)
                    _coconut_match_set_name_wrap = _coconut_match_args[2]  #66 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_1, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 2):  #66 (line in Coconut source)
                        _coconut_match_temp_0 = _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)  #66 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_1[0]  #66 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_1[1]  #66 (line in Coconut source)
                        if not _coconut_match_kwargs:  #66 (line in Coconut source)
                            _coconut_match_check_0 = True  #66 (line in Coconut source)
                if _coconut_match_check_0:  #66 (line in Coconut source)
                    if _coconut_match_set_name_q is not _coconut_sentinel:  #66 (line in Coconut source)
                        q = _coconut_match_set_name_q  #66 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #66 (line in Coconut source)
                        x = _coconut_match_set_name_x  #66 (line in Coconut source)
                    if _coconut_match_set_name_rest is not _coconut_sentinel:  #66 (line in Coconut source)
                        rest = _coconut_match_set_name_rest  #66 (line in Coconut source)
                    if _coconut_match_set_name_wrap is not _coconut_sentinel:  #66 (line in Coconut source)
                        wrap = _coconut_match_set_name_wrap  #66 (line in Coconut source)
                if _coconut_match_check_0 and (_coconut_match_temp_0):  #66 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _pop:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #66 (line in Coconut source)

            if _coconut_match_check_0:  #66 (line in Coconut source)

                    return _coconut_tail_call_of((seqM))(writeTVar(q.front, rest), STM.__pure__(wrap(x)))  #66 (line in Coconut source)

        if not _coconut_match_check_0:  #67 (line in Coconut source)
            if TYPE_CHECKING or ((3 <= _coconut_match_args_len <= 4)) and ((_coconut.isinstance(_coconut_match_args[1], (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence)) and _coconut.len(_coconut_match_args[1]) == 0):  #67 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #67 (line in Coconut source)
                _coconut_match_temp_2 = False  #67 (line in Coconut source)
                _coconut_match_set_name_otherwise = _coconut_sentinel  #67 (line in Coconut source)
                if TYPE_CHECKING:  #67 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #67 (line in Coconut source)
                    otherwise = _coconut_sentinel  #67 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("otherwise" in _coconut_match_kwargs)):  #67 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1]  #67 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("otherwise")  #67 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_3, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_3) == 0):  #67 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)  #67 (line in Coconut source)
                        _coconut_match_set_name_otherwise = _coconut_match_temp_4  #67 (line in Coconut source)
                        if not _coconut_match_kwargs:  #67 (line in Coconut source)
                            _coconut_match_check_0 = True  #67 (line in Coconut source)
                if _coconut_match_check_0:  #67 (line in Coconut source)
                    if _coconut_match_set_name_otherwise is not _coconut_sentinel:  #67 (line in Coconut source)
                        otherwise = _coconut_match_set_name_otherwise  #67 (line in Coconut source)
                if _coconut_match_check_0 and (_coconut_match_temp_2):  #67 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _pop:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #67 (line in Coconut source)

            if _coconut_match_check_0:  #67 (line in Coconut source)

                    return otherwise  #67 (line in Coconut source)



        if _coconut_match_check_0 is False:  #63 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _pop:', _coconut_match_args)  #63 (line in Coconut source)




_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #70 (line in Coconut source)

@_coconut_tco  #70 (line in Coconut source)
def tryReadTQueue(q: TQueue[_coconut_typevar_A_2]) -> STM[Maybe[_coconut_typevar_A_2]]:  #70 (line in Coconut source)
    """
    tryReadTQueue :: TQueue a -> STM (Maybe a)
    """  #73 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_front(q), _coconut_complex_partial(_pop, {0: q, 2: Just, 3: STM.__pure__(nothing)}, 4, ()))  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryReadTQueue)  #70 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #77 (line in Coconut source)

@_coconut_tco  #77 (line in Coconut source)
def readTQueue(q: TQueue[_coconut_typevar_A_3]) -> STM[_coconut_typevar_A_3]:  #77 (line in Coconut source)
    """
    readTQueue :: TQueue a -> STM a
    -- retries while q is empty
    """  #81 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_front(q), _coconut_complex_partial(_pop, {0: q, 2: ident, 3: retry}, 4, ()))  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readTQueue)  #77 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #85 (line in Coconut source)

@_coconut_tco  #85 (line in Coconut source)
def flushTQueue(q: TQueue[_coconut_typevar_A_4]) -> STM[T.List[_coconut_typevar_A_4]]:  #85 (line in Coconut source)
    """
    flushTQueue :: TQueue a -> STM [a]
    -- removes and returns everything in q
    """  #89 (line in Coconut source)
    return _coconut_tail_call_of((bind))(readTVar(q.front), (lambda front: (bind)(readTVar(q.back), (lambda back: (seqM)((seqM)(writeTVar(q.front, ()), writeTVar(q.back, ())), STM.__pure__([*_items(front), *_items(_reversed(back))]))))))  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(flushTQueue)  #85 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #97 (line in Coconut source)

@_coconut_tco  #97 (line in Coconut source)
def peekTQueue(q: TQueue[_coconut_typevar_A_5]) -> STM[_coconut_typevar_A_5]:  #97 (line in Coconut source)
    """
    peekTQueue :: TQueue a -> STM a
    -- retries while q is empty
    """  #101 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_front(q), (lambda front: STM.__pure__(front[0]) if front else retry))  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(peekTQueue)  #97 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #105 (line in Coconut source)

@_coconut_tco  #105 (line in Coconut source)
def tryPeekTQueue(q: TQueue[_coconut_typevar_A_6]) -> STM[Maybe[_coconut_typevar_A_6]]:  #105 (line in Coconut source)
    """
    tryPeekTQueue :: TQueue a -> STM (Maybe a)
    """  #108 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda front: Just(front[0]) if front else nothing, _front(q))  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryPeekTQueue)  #105 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #112 (line in Coconut source)

@_coconut_tco  #112 (line in Coconut source)
def unGetTQueue(q: TQueue[_coconut_typevar_A_7], value: _coconut_typevar_A_7) -> STM[Unit]:  #112 (line in Coconut source)
    """
    unGetTQueue :: TQueue a -> a -> STM ()
    -- puts value back at the front of q
    """  #116 (line in Coconut source)
    return _coconut_tail_call_of(modifyTVar)(q.front, lambda xs: (value, xs))  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unGetTQueue)  #112 (line in Coconut source)


@_coconut_tco  #120 (line in Coconut source)
def isEmptyTQueue(q: TQueue[T.Any]) -> STM[bool]:  #120 (line in Coconut source)
    """
    isEmptyTQueue :: TQueue a -> STM Bool
    """  #123 (line in Coconut source)
    return _coconut_tail_call_of((bind))(readTVar(q.front), (lambda front: (fmap)(lambda back: not front and not back, readTVar(q.back))))  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isEmptyTQueue)  #120 (line in Coconut source)


__all__ = ["TQueue", "newTQueue", "newTQueueIO", "writeTQueue", "readTQueue", "tryReadTQueue", "flushTQueue", "peekTQueue", "tryPeekTQueue", "unGetTQueue", "isEmptyTQueue"]  #127 (line in Coconut source)
