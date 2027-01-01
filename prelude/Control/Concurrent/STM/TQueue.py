#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1e8f1da1

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/Control/Concurrent/STM/TQueue.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Concurrent.STM.TQueue: unbounded transactional FIFO queues.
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

from prelude.base.classes import seqM  #7 (line in Coconut source)
from prelude.base.classes import bind  #7 (line in Coconut source)
from prelude.base.classes import fmap  #7 (line in Coconut source)
from prelude.base.classes import liftA2  #7 (line in Coconut source)
from prelude.base.types import Maybe  #8 (line in Coconut source)
from prelude.base.types import Unit  #8 (line in Coconut source)
from prelude.base.types import Just  #8 (line in Coconut source)
from prelude.base.types import nothing  #8 (line in Coconut source)
from prelude.base.io import IO  #9 (line in Coconut source)
from prelude.Control.Monad.STM import STM  #10 (line in Coconut source)
from prelude.Control.Monad.STM import TVar  #10 (line in Coconut source)
from prelude.Control.Monad.STM import newTVar  #10 (line in Coconut source)
from prelude.Control.Monad.STM import newTVarIO  #10 (line in Coconut source)
from prelude.Control.Monad.STM import readTVar  #10 (line in Coconut source)
from prelude.Control.Monad.STM import writeTVar  #10 (line in Coconut source)
from prelude.Control.Monad.STM import modifyTVar  #10 (line in Coconut source)
from prelude.Control.Monad.STM import retry  #10 (line in Coconut source)

#: a cons list: () or (head, tail)
if TYPE_CHECKING:  #22 (line in Coconut source)
    _Cons = _coconut.TypeAliasType("_Cons", '_coconut.typing.Union[(_coconut.typing.Tuple[T.Any, _Cons]), Unit]')  # type: _coconut.typing.TypeAlias  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    _Cons = _coconut_type_alias('_Cons', '_coconut.typing.Union[(_coconut.typing.Tuple[T.Any, _Cons]), Unit]', _coconut.globals())  #22 (line in Coconut source)



def _items(xs: _Cons) -> _coconut.typing.Iterable[T.Any]:  #25 (line in Coconut source)
    """The items of a cons list, from its head."""  #26 (line in Coconut source)
    return (  #27 (line in Coconut source)
        (map)(_coconut.operator.itemgetter((0)),  #31 (line in Coconut source)
        (takewhile)(bool,  #30 (line in Coconut source)
        (iterate)(_coconut.operator.itemgetter((1)), xs))))  #29 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_items)  #25 (line in Coconut source)


def _reversed(xs: _Cons) -> _Cons:  #35 (line in Coconut source)
    return reduce(lambda acc, x: (x, acc), _items(xs), ())  #36 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reversed)  #35 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #39 (line in Coconut source)
if TYPE_CHECKING:  #39 (line in Coconut source)
    class _coconut_data_fields_TQueue(_coconut.typing.Tuple['TVar', 'TVar'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #39 (line in Coconut source)
        __match_args__ = ('front', 'back')  #39 (line in Coconut source)
        def __new__(cls, front: 'TVar', back: 'TVar') -> 'TQueue[_coconut.typing.Any]':  #39 (line in Coconut source)
            raise _coconut.NotImplementedError()  #39 (line in Coconut source)
        @_coconut.property  #39 (line in Coconut source)
        def front(self) -> 'TVar':  #39 (line in Coconut source)
            raise _coconut.NotImplementedError()  #39 (line in Coconut source)
        @_coconut.property  #39 (line in Coconut source)
        def back(self) -> 'TVar':  #39 (line in Coconut source)
            raise _coconut.NotImplementedError()  #39 (line in Coconut source)
else:  #39 (line in Coconut source)
    class _coconut_data_fields_TQueue(_coconut.NamedTuple("TQueue", [("front", 'TVar'), ("back", 'TVar')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #39 (line in Coconut source)
        __slots__ = ()  #39 (line in Coconut source)
class TQueue(_coconut_data_fields_TQueue[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #39 (line in Coconut source)
    """
    data TQueue a
    -- an unbounded FIFO queue: as in the stm package, a list to read from
    --  and a reversed list that writes go onto, so both are O(1) (amortized)
    """  #44 (line in Coconut source)
    __slots__ = ()  #39 (line in Coconut source)
    _coconut_is_data = True  #39 (line in Coconut source)
    __match_args__ = ('front', 'back')  #39 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #39 (line in Coconut source)
    def __eq__(self, other):  #39 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #39 (line in Coconut source)
    def __hash__(self):  #39 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #39 (line in Coconut source)
    if not TYPE_CHECKING:  #39 (line in Coconut source)
        front: TVar  #39 (line in Coconut source)
        back: TVar  #39 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #39 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #39 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #39 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #39 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #39 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (front, back,) = _coconut.data_field_getters(2)  #39 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #39 (line in Coconut source)

    def __repr__(self) -> str:  #45 (line in Coconut source)
        return "<TQueue>"  #45 (line in Coconut source)


    #: newTQueue :: STM (TQueue a)

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('front', 'back'))  #45 (line in Coconut source)

newTQueue: STM[TQueue[T.Any]] = (bind)(newTVar(()),  #49 (line in Coconut source)
    (lambda front: (fmap)(_coconut_partial(TQueue, front), newTVar(()))))  #50 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #49 (line in Coconut source)

#: newTQueueIO :: IO (TQueue a)
newTQueueIO: IO[TQueue[T.Any]] = liftA2(TQueue, newTVarIO(()), newTVarIO(()))  #54 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #54 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #57 (line in Coconut source)

@_coconut_tco  #60 (line in Coconut source)
def writeTQueue(q: TQueue[_coconut_typevar_A_1], value: _coconut_typevar_A_1) -> STM[Unit]:  #57 (line in Coconut source)
    """
    writeTQueue :: TQueue a -> a -> STM ()
    """  #60 (line in Coconut source)
    return _coconut_tail_call_of(modifyTVar)(q.back, lambda xs: (value, xs))  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeTQueue)  #57 (line in Coconut source)


@_coconut_tco  #64 (line in Coconut source)
def _front(q: TQueue) -> STM:  #64 (line in Coconut source)
    """The list to read q from, moving the written items onto it once it's empty."""  #65 (line in Coconut source)
    return _coconut_tail_call_of((bind))(readTVar(q.front),  #66 (line in Coconut source)
        (lambda front: STM.__pure__(front) if front else (bind)(readTVar(q.back), _coconut_partial(_refill, q))))  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_front)  #64 (line in Coconut source)


@_coconut_tco  #71 (line in Coconut source)
def _refill(q: TQueue, back: _Cons) -> STM:  #71 (line in Coconut source)
    _coconut_where_front_0 = _reversed(back)  #74 (line in Coconut source)


    return _coconut_tail_call_of((seqM))((seqM)(writeTVar(q.back, ()), writeTVar(q.front, _coconut_where_front_0)), STM.__pure__(_coconut_where_front_0))  #72 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_refill)  #71 (line in Coconut source)


if TYPE_CHECKING:  #77 (line in Coconut source)
    @_coconut_tco  #77 (line in Coconut source)
    def _pop(q: TQueue, front: _Cons, wrap: _coconut.typing.Callable[[T.Any], T.Any], otherwise: STM) -> STM:  #77 (line in Coconut source)
        """Removes the head of q's front list, giving wrap(head), or gives otherwise if q is empty."""  #77 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #77 (line in Coconut source)
            if _coconut.isinstance(front, _coconut.tuple) and _coconut.len(front) == 2 or _coconut.isinstance(front, _coconut.tuple) and _coconut.len(front) == 0:  #77 (line in Coconut source)
                pass  #77 (line in Coconut source)
            else:  #77 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(front, front if not _coconut.isinstance(front, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #77 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((front,)))  #80 (line in Coconut source)
        if _coconut.isinstance(front, _coconut.abc.Sequence) and not _coconut.isinstance(front, (_coconut.str, _coconut.bytes)) and _coconut.len(front) == 2:  #80 (line in Coconut source)
            x = front[0]  # pyright: ignore[reportGeneralTypeIssues]  #80 (line in Coconut source)
            rest = front[1]  # pyright: ignore[reportGeneralTypeIssues]  #80 (line in Coconut source)
            return (seqM)(writeTVar(q.front, rest), STM.__pure__(wrap(x)))  #80 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((front,)))  #81 (line in Coconut source)
        if _coconut.isinstance(front, _coconut.abc.Sequence) and not _coconut.isinstance(front, (_coconut.str, _coconut.bytes)) and _coconut.len(front) == 0:  #81 (line in Coconut source)
            return otherwise  #81 (line in Coconut source)


        raise _coconut.NotImplementedError  #77 (line in Coconut source)
else:  #77 (line in Coconut source)
    @_coconut_tco  #77 (line in Coconut source)
    @_coconut_match_params('2 q, front, wrap, otherwise', {"q": 'TQueue', "front": '_Cons', "wrap": '_coconut.typing.Callable[[T.Any], T.Any]', "otherwise": 'STM', "return": 'STM'})  #77 (line in Coconut source)
    def _pop(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #77 (line in Coconut source)
        """Removes the head of q's front list, giving wrap(head), or gives otherwise if q is empty."""  #77 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #77 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #77 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #77 (line in Coconut source)
        if not _coconut_match_check_0:  #80 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("q" not in _coconut_match_kwargs) and ("wrap" not in _coconut_match_kwargs):  #80 (line in Coconut source)
                _coconut_match_set_name_q = _coconut_match_args[0]  #80 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #80 (line in Coconut source)
                _coconut_match_set_name_wrap = _coconut_match_args[2]  #80 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2):  #80 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_0[0]  #80 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_0[1]  #80 (line in Coconut source)
                    if not _coconut_match_kwargs:  #80 (line in Coconut source)
                        _coconut_match_check_0 = True  #80 (line in Coconut source)
            if _coconut_match_check_0:  #80 (line in Coconut source)
                q = _coconut_match_set_name_q  #80 (line in Coconut source)
                x = _coconut_match_set_name_x  #80 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #80 (line in Coconut source)
                wrap = _coconut_match_set_name_wrap  #80 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #80 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(q, (x, rest), wrap, _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #80 (line in Coconut source)

                return _coconut_tail_call_of((seqM))(writeTVar(q.front, rest), STM.__pure__(wrap(x)))  #80 (line in Coconut source)

        if not _coconut_match_check_0:  #81 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("otherwise" in _coconut_match_kwargs)):  #81 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1]  #81 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("otherwise")  #81 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 0):  #81 (line in Coconut source)
                    _coconut_match_set_name_otherwise = _coconut_match_temp_2  #81 (line in Coconut source)
                    if not _coconut_match_kwargs:  #81 (line in Coconut source)
                        _coconut_match_check_0 = True  #81 (line in Coconut source)
            if _coconut_match_check_0:  #81 (line in Coconut source)
                otherwise = _coconut_match_set_name_otherwise  #81 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #81 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, (), _, otherwise)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #81 (line in Coconut source)

                return otherwise  #81 (line in Coconut source)



        if _coconut_match_check_0 is False:  #77 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _pop', _coconut_match_args, _coconut_match_kwargs)  #77 (line in Coconut source)




_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #84 (line in Coconut source)

@_coconut_tco  #87 (line in Coconut source)
def tryReadTQueue(q: TQueue[_coconut_typevar_A_2]) -> STM[Maybe[_coconut_typevar_A_2]]:  #84 (line in Coconut source)
    """
    tryReadTQueue :: TQueue a -> STM (Maybe a)
    """  #87 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_front(q), _coconut_complex_partial(_pop, {0: q, 2: Just, 3: STM.__pure__(nothing)}, 4, ()))  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryReadTQueue)  #84 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #91 (line in Coconut source)

@_coconut_tco  #95 (line in Coconut source)
def readTQueue(q: TQueue[_coconut_typevar_A_3]) -> STM[_coconut_typevar_A_3]:  #91 (line in Coconut source)
    """
    readTQueue :: TQueue a -> STM a
    -- retries while q is empty
    """  #95 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_front(q), _coconut_complex_partial(_pop, {0: q, 2: ident, 3: retry}, 4, ()))  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readTQueue)  #91 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #99 (line in Coconut source)

@_coconut_tco  #103 (line in Coconut source)
def flushTQueue(q: TQueue[_coconut_typevar_A_4]) -> STM[T.List[_coconut_typevar_A_4]]:  #99 (line in Coconut source)
    """
    flushTQueue :: TQueue a -> STM [a]
    -- removes and returns everything in q
    """  #103 (line in Coconut source)
    return _coconut_tail_call_of((bind))(readTVar(q.front), (lambda front: (bind)(readTVar(q.back), (lambda back:  #104 (line in Coconut source)
        (seqM)((seqM)(writeTVar(q.front, ()), writeTVar(q.back, ())), STM.__pure__(  #105 (line in Coconut source)
            [*_items(front), *_items(_reversed(back))]))))))  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(flushTQueue)  #99 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #111 (line in Coconut source)

@_coconut_tco  #115 (line in Coconut source)
def peekTQueue(q: TQueue[_coconut_typevar_A_5]) -> STM[_coconut_typevar_A_5]:  #111 (line in Coconut source)
    """
    peekTQueue :: TQueue a -> STM a
    -- retries while q is empty
    """  #115 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_front(q), (lambda front: STM.__pure__(front[0]) if front else retry))  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(peekTQueue)  #111 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #119 (line in Coconut source)

@_coconut_tco  #122 (line in Coconut source)
def tryPeekTQueue(q: TQueue[_coconut_typevar_A_6]) -> STM[Maybe[_coconut_typevar_A_6]]:  #119 (line in Coconut source)
    """
    tryPeekTQueue :: TQueue a -> STM (Maybe a)
    """  #122 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda front: Just(front[0]) if front else nothing, _front(q))  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryPeekTQueue)  #119 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #126 (line in Coconut source)

@_coconut_tco  #130 (line in Coconut source)
def unGetTQueue(q: TQueue[_coconut_typevar_A_7], value: _coconut_typevar_A_7) -> STM[Unit]:  #126 (line in Coconut source)
    """
    unGetTQueue :: TQueue a -> a -> STM ()
    -- puts value back at the front of q
    """  #130 (line in Coconut source)
    return _coconut_tail_call_of(modifyTVar)(q.front, lambda xs: (value, xs))  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unGetTQueue)  #126 (line in Coconut source)


@_coconut_tco  #134 (line in Coconut source)
def isEmptyTQueue(q: TQueue[T.Any]) -> STM[bool]:  #134 (line in Coconut source)
    """
    isEmptyTQueue :: TQueue a -> STM Bool
    """  #137 (line in Coconut source)
    return _coconut_tail_call_of((bind))(readTVar(q.front),  #138 (line in Coconut source)
        (lambda front: (fmap)(lambda back: not front and not back, readTVar(q.back))))  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isEmptyTQueue)  #134 (line in Coconut source)


__all__ = [  #143 (line in Coconut source)
    "TQueue",  #144 (line in Coconut source)
    "newTQueue",  #145 (line in Coconut source)
    "newTQueueIO",  #146 (line in Coconut source)
    "writeTQueue",  #147 (line in Coconut source)
    "readTQueue",  #148 (line in Coconut source)
    "tryReadTQueue",  #149 (line in Coconut source)
    "flushTQueue",  #150 (line in Coconut source)
    "peekTQueue",  #151 (line in Coconut source)
    "tryPeekTQueue",  #152 (line in Coconut source)
    "unGetTQueue",  #153 (line in Coconut source)
    "isEmptyTQueue"]  #154 (line in Coconut source)
