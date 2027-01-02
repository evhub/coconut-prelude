#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd786d1ad

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Data/Cache/LRU/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Cache.LRU (the lrucache package): a map that forgets what was used the
longest ago when it's full. It's immutable, so looking something up gives a new
one too (Data.Cache.LRU.IO's don't):

    lru = fromList(2, [("a", 1), ("b", 2)])
    lru2, found = lookup("b", lru)           # found == Just(2)
    toList(insert("c", 3, lru2)) == [("c", 3), ("b", 2)]

It's a queue of the keys by when each was last used (Data.OrdPSQ), so each
operation takes logarithmic time.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



if TYPE_CHECKING:  #14 (line in Coconut source)
    import typing as T  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    try:  #14 (line in Coconut source)
        T = _coconut.typing  #14 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #14 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #14 (line in Coconut source)

from prelude.base.types import Just  #16 (line in Coconut source)
from prelude.base.types import Maybe  #16 (line in Coconut source)
from prelude.base.types import Nothing  #16 (line in Coconut source)
from prelude.base.types import nothing  #16 (line in Coconut source)
from prelude.Control.Lens.Fold import folding  #17 (line in Coconut source)
from prelude.Control.Lens.Type import Fold  #18 (line in Coconut source)
from prelude.Data.OrdPSQ import OrdPSQ  #19 (line in Coconut source)
import prelude.Data.OrdPSQ as PSQ  #20 (line in Coconut source)


_coconut_typevar_K_0 = _coconut.typing.TypeVar("_coconut_typevar_K_0", infer_variance=True)  #23 (line in Coconut source)
_coconut_typevar_V_0 = _coconut.typing.TypeVar("_coconut_typevar_V_0", infer_variance=True)  #23 (line in Coconut source)
_coconut_typevar_W_0 = _coconut.typing.TypeVar("_coconut_typevar_W_0", infer_variance=True)  #30 (line in Coconut source)
if TYPE_CHECKING:  #23 (line in Coconut source)
    class _coconut_data_fields_LRU(_coconut.typing.Tuple['_coconut.typing.Optional[int]', 'int', 'OrdPSQ[_coconut_typevar_K_0, int, _coconut_typevar_V_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_K_0, _coconut_typevar_V_0]):  #23 (line in Coconut source)
        __match_args__ = ('maxSize', 'now', 'queue')  #23 (line in Coconut source)
        def __new__(cls, maxSize: '_coconut.typing.Optional[int]', now: 'int', queue: 'OrdPSQ[_coconut_typevar_K_0, int, _coconut_typevar_V_0]'):  #23 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #23 (line in Coconut source)
        @_coconut.property  #23 (line in Coconut source)
        def maxSize(self) -> '_coconut.typing.Optional[int]':  #23 (line in Coconut source)
            raise _coconut.NotImplementedError()  #23 (line in Coconut source)
        @_coconut.property  #23 (line in Coconut source)
        def now(self) -> 'int':  #23 (line in Coconut source)
            raise _coconut.NotImplementedError()  #23 (line in Coconut source)
        @_coconut.property  #23 (line in Coconut source)
        def queue(self) -> 'OrdPSQ[_coconut_typevar_K_0, int, _coconut_typevar_V_0]':  #23 (line in Coconut source)
            raise _coconut.NotImplementedError()  #23 (line in Coconut source)
else:  #23 (line in Coconut source)
    class _coconut_data_fields_LRU(_coconut.NamedTuple("LRU", [("maxSize", '_coconut.typing.Optional[int]'), ("now", 'int'), ("queue", 'OrdPSQ[_coconut_typevar_K_0, int, _coconut_typevar_V_0]')]), _coconut.typing.Generic[_coconut_typevar_K_0, _coconut_typevar_V_0]):  #23 (line in Coconut source)
        __slots__ = ()  #23 (line in Coconut source)
class LRU(_coconut_data_fields_LRU[_coconut_typevar_K_0, _coconut_typevar_V_0], _coconut.typing.Generic[_coconut_typevar_K_0, _coconut_typevar_V_0]):  #23 (line in Coconut source)
    """
    data LRU key val
    -- maxSize is None if there isn't one, and now is how many uses there
    --  have been
    """  #28 (line in Coconut source)

    __slots__ = ()  #23 (line in Coconut source)
    _coconut_is_data = True  #23 (line in Coconut source)
    __match_args__ = ('maxSize', 'now', 'queue')  #23 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #23 (line in Coconut source)
    if not TYPE_CHECKING:  #23 (line in Coconut source)
        maxSize: _coconut.typing.Optional[int]  #23 (line in Coconut source)
        now: int  #23 (line in Coconut source)
        queue: OrdPSQ[_coconut_typevar_K_0, int, _coconut_typevar_V_0]  #23 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #23 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #23 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #23 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #23 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #23 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (maxSize, now, queue,) = _coconut.data_field_getters(3)  #23 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #23 (line in Coconut source)

    def __fmap__(  #30 (line in Coconut source)
        self, func: _coconut.typing.Callable[[_coconut_typevar_V_0], _coconut_typevar_W_0]) -> LRU[_coconut_typevar_K_0, _coconut_typevar_W_0]:  #31 (line in Coconut source)
        return LRU(  #30 (line in Coconut source)
            self.maxSize, self.now, PSQ.map(lambda _k, _tick, x: func(x), self.queue))  #31 (line in Coconut source)


    def __toList__(self) -> T.List[_coconut_typevar_V_0]:  #34 (line in Coconut source)
        return [x for _, x in toList(self)]  #34 (line in Coconut source)


    def __eq__(self, other: T.Any) -> bool:  #36 (line in Coconut source)
        return ((_coconut.isinstance)(other, LRU)  #37 (line in Coconut source)
            and self.maxSize == other.maxSize  #38 (line in Coconut source)
            and toList(self) == toList(other))  #39 (line in Coconut source)


    def __hash__(self) -> int:  #42 (line in Coconut source)
        return hash((self.maxSize, tuple(toList(self))))  #42 (line in Coconut source)


    def __repr__(self) -> str:  #44 (line in Coconut source)
        return f"fromList({self.maxSize!r}, {toList(self)!r})"  #44 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('maxSize', 'now', 'queue'))  #44 (line in Coconut source)

@_coconut_tco  #47 (line in Coconut source)
def newLRU(maxSize: _coconut.typing.Optional[int]=None) -> LRU[T.Any, T.Any]:  #47 (line in Coconut source)
    """
    newLRU :: Ord key => Maybe Integer -> LRU key val
    -- maxSize is the most that it holds (None for no limit)
    """  #51 (line in Coconut source)
    if maxSize is None or maxSize > 0:  #52 (line in Coconut source)
        return LRU(maxSize, 0, PSQ.empty)  #52 (line in Coconut source)
    return _coconut_tail_call_of(_non_positive)()  #52 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newLRU)  #47 (line in Coconut source)


def _non_positive() -> T.NoReturn:  #55 (line in Coconut source)
    raise ValueError("non-positive size LRU")  #56 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_non_positive)  #55 (line in Coconut source)


_coconut_typevar_K_1 = _coconut.typing.TypeVar("_coconut_typevar_K_1", infer_variance=True)  #59 (line in Coconut source)
_coconut_typevar_V_1 = _coconut.typing.TypeVar("_coconut_typevar_V_1", infer_variance=True)  #59 (line in Coconut source)

def fromList(maxSize: _coconut.typing.Optional[int], items: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_K_1, _coconut_typevar_V_1])]) -> LRU[_coconut_typevar_K_1, _coconut_typevar_V_1]:  #59 (line in Coconut source)
    """
    fromList :: Ord key => Maybe Integer -> [(key, val)] -> LRU key val
    -- the first are the most recently used
    """  #63 (line in Coconut source)
    return reduce(  #64 (line in Coconut source)
        lambda lru, item: insert(item[0], item[1], lru),  #65 (line in Coconut source)
        reversed(list(items)),  #66 (line in Coconut source)
        newLRU(maxSize))  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromList)  #59 (line in Coconut source)


_coconut_typevar_K_2 = _coconut.typing.TypeVar("_coconut_typevar_K_2", infer_variance=True)  #71 (line in Coconut source)
_coconut_typevar_V_2 = _coconut.typing.TypeVar("_coconut_typevar_V_2", infer_variance=True)  #71 (line in Coconut source)

def toList(lru: LRU[_coconut_typevar_K_2, _coconut_typevar_V_2]) -> T.List[(_coconut.typing.Tuple[_coconut_typevar_K_2, _coconut_typevar_V_2])]:  #71 (line in Coconut source)
    """
    toList :: Ord key => LRU key val -> [(key, val)]
    -- from the most recently used to the least
    """  #75 (line in Coconut source)
    return [(k, x) for k, _, x in sorted(PSQ.toList(lru.queue), key=_coconut.operator.itemgetter((1)), reverse=True)]  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toList)  #71 (line in Coconut source)


_coconut_typevar_K_3 = _coconut.typing.TypeVar("_coconut_typevar_K_3", infer_variance=True)  #79 (line in Coconut source)
_coconut_typevar_V_3 = _coconut.typing.TypeVar("_coconut_typevar_V_3", infer_variance=True)  #79 (line in Coconut source)

def _used(key: T.Any, x: _coconut_typevar_V_3, lru: LRU[_coconut_typevar_K_3, _coconut_typevar_V_3]) -> LRU[_coconut_typevar_K_3, _coconut_typevar_V_3]:  #79 (line in Coconut source)
    """lru with x at key, used just now."""  #80 (line in Coconut source)
    return LRU(lru.maxSize, lru.now + 1, PSQ.insert(key, lru.now, x, lru.queue))  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_used)  #79 (line in Coconut source)


_coconut_typevar_K_4 = _coconut.typing.TypeVar("_coconut_typevar_K_4", infer_variance=True)  #84 (line in Coconut source)
_coconut_typevar_V_4 = _coconut.typing.TypeVar("_coconut_typevar_V_4", infer_variance=True)  #84 (line in Coconut source)

def insert(key: _coconut_typevar_K_4, x: _coconut_typevar_V_4, lru: LRU[_coconut_typevar_K_4, _coconut_typevar_V_4]) -> LRU[_coconut_typevar_K_4, _coconut_typevar_V_4]:  #84 (line in Coconut source)
    """
    insert :: Ord key => key -> val -> LRU key val -> LRU key val
    -- as the most recently used, which drops the least if it's full
    """  #88 (line in Coconut source)
    return insertInforming(key, x, lru)[0]  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insert)  #84 (line in Coconut source)


_coconut_typevar_K_5 = _coconut.typing.TypeVar("_coconut_typevar_K_5", infer_variance=True)  #92 (line in Coconut source)
_coconut_typevar_V_5 = _coconut.typing.TypeVar("_coconut_typevar_V_5", infer_variance=True)  #92 (line in Coconut source)

@_coconut_tco  #96 (line in Coconut source)
def insertInforming(key: _coconut_typevar_K_5, x: _coconut_typevar_V_5, lru: LRU[_coconut_typevar_K_5, _coconut_typevar_V_5]) -> (_coconut.typing.Tuple[LRU[_coconut_typevar_K_5, _coconut_typevar_V_5], Maybe[(_coconut.typing.Tuple[_coconut_typevar_K_5, _coconut_typevar_V_5])]]):  #92 (line in Coconut source)
    """
    insertInforming :: Ord key => key -> val -> LRU key val -> (LRU key val, Maybe (key, val))
    -- insert, and what it dropped, if it did
    """  #96 (line in Coconut source)
    _coconut_where_added_0 = _used(key, x, lru)  #102 (line in Coconut source)


    if _coconut_where_added_0.maxSize is None or size(_coconut_where_added_0) <= _coconut_where_added_0.maxSize:  #99 (line in Coconut source)
        return (_coconut_where_added_0, nothing)  #98 (line in Coconut source)
    return _coconut_tail_call_of(pop)(_coconut_where_added_0)  #100 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertInforming)  #92 (line in Coconut source)


_coconut_typevar_K_6 = _coconut.typing.TypeVar("_coconut_typevar_K_6", infer_variance=True)  #105 (line in Coconut source)
_coconut_typevar_V_6 = _coconut.typing.TypeVar("_coconut_typevar_V_6", infer_variance=True)  #105 (line in Coconut source)

def lookup(key: _coconut_typevar_K_6, lru: LRU[_coconut_typevar_K_6, _coconut_typevar_V_6]) -> (_coconut.typing.Tuple[LRU[_coconut_typevar_K_6, _coconut_typevar_V_6], Maybe[_coconut_typevar_V_6]]):  #105 (line in Coconut source)
    """
    lookup :: Ord key => key -> LRU key val -> (LRU key val, Maybe val)
    -- what's at key, which is then the most recently used
    """  #109 (line in Coconut source)
    _coconut_case_match_to_0 = PSQ.lookup(key, lru.queue)  #110 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #111 (line in Coconut source)
    if TYPE_CHECKING:  #111 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #111 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #111 (line in Coconut source)
        x = _coconut.unmatched  #111 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #111 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #111 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #111 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_temp_0[0]  #111 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 2):  #111 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_1[1]  #111 (line in Coconut source)
                _coconut_case_match_check_0 = True  #111 (line in Coconut source)
    if _coconut_case_match_check_0:  #111 (line in Coconut source)
        x = _coconut_match_set_name_x  #111 (line in Coconut source)
    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #111 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Just((_, x))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #111 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #111 (line in Coconut source)
        return (_used(key, x, lru), Just(x))  #111 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #112 (line in Coconut source)
        if TYPE_CHECKING:  #112 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #112 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #112 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #112 (line in Coconut source)
            if _coconut_match_temp_2 is not None:  #112 (line in Coconut source)
                _coconut_case_match_check_0 = True  #112 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #112 (line in Coconut source)
            return (lru, nothing)  #112 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #110 (line in Coconut source)
        if TYPE_CHECKING:  #110 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #110 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #110 (line in Coconut source)
                _coconut.match_already_handled()  #110 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #110 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #110 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(_coconut_case_match_to_0))[0]  #110 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_0) == 2:  #110 (line in Coconut source)
                    _coconut.match_already_handled()  #110 (line in Coconut source)
                else:  #110 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_0, _coconut_exhaustiveness_field_0 if not _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #110 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #110 (line in Coconut source)
            else:  #110 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #110 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #110 (line in Coconut source)

    raise _coconut_MatchError('match PSQ.lookup(key, lru.queue):', _coconut_case_match_to_0)  #110 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookup)  #105 (line in Coconut source)


_coconut_typevar_K_7 = _coconut.typing.TypeVar("_coconut_typevar_K_7", infer_variance=True)  #115 (line in Coconut source)
_coconut_typevar_V_7 = _coconut.typing.TypeVar("_coconut_typevar_V_7", infer_variance=True)  #115 (line in Coconut source)

def delete(key: _coconut_typevar_K_7, lru: LRU[_coconut_typevar_K_7, _coconut_typevar_V_7]) -> (_coconut.typing.Tuple[LRU[_coconut_typevar_K_7, _coconut_typevar_V_7], Maybe[_coconut_typevar_V_7]]):  #115 (line in Coconut source)
    """
    delete :: Ord key => key -> LRU key val -> (LRU key val, Maybe val)
    """  #118 (line in Coconut source)
    _coconut_case_match_to_1 = PSQ.deleteView(key, lru.queue)  #119 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #120 (line in Coconut source)
    if TYPE_CHECKING:  #120 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #120 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #120 (line in Coconut source)
        _coconut_match_set_name_rest = _coconut.unmatched  #120 (line in Coconut source)
        x = _coconut.unmatched  #120 (line in Coconut source)
        rest = _coconut.unmatched  #120 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #120 (line in Coconut source)
        _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #120 (line in Coconut source)
        if _coconut_match_temp_3 is not None:  #120 (line in Coconut source)
            _coconut_match_temp_4 = _coconut_match_temp_3[0]  #120 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_4, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_4) == 3):  #120 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_4[1]  #120 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_4[2]  #120 (line in Coconut source)
                _coconut_case_match_check_1 = True  #120 (line in Coconut source)
    if _coconut_case_match_check_1:  #120 (line in Coconut source)
        x = _coconut_match_set_name_x  #120 (line in Coconut source)
        rest = _coconut_match_set_name_rest  #120 (line in Coconut source)
    if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #120 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Just((_, x, rest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #120 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #120 (line in Coconut source)
        return ((lru)._replace(queue=rest), Just(x))  #120 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #121 (line in Coconut source)
        if TYPE_CHECKING:  #121 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #121 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #121 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_1, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #121 (line in Coconut source)
            if _coconut_match_temp_5 is not None:  #121 (line in Coconut source)
                _coconut_case_match_check_1 = True  #121 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #121 (line in Coconut source)
            return (lru, nothing)  #121 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #119 (line in Coconut source)
        if TYPE_CHECKING:  #119 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #119 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #119 (line in Coconut source)
                _coconut.match_already_handled()  #119 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #119 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #119 (line in Coconut source)
                _coconut_exhaustiveness_field_1 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(_coconut_case_match_to_1))[0]  #119 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_1) == 3:  #119 (line in Coconut source)
                    _coconut.match_already_handled()  #119 (line in Coconut source)
                else:  #119 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_1, _coconut_exhaustiveness_field_1 if not _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #119 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_1)  #119 (line in Coconut source)
            else:  #119 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #119 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #119 (line in Coconut source)

    raise _coconut_MatchError('match PSQ.deleteView(key, lru.queue):', _coconut_case_match_to_1)  #119 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(delete)  #115 (line in Coconut source)


_coconut_typevar_K_8 = _coconut.typing.TypeVar("_coconut_typevar_K_8", infer_variance=True)  #124 (line in Coconut source)
_coconut_typevar_V_8 = _coconut.typing.TypeVar("_coconut_typevar_V_8", infer_variance=True)  #124 (line in Coconut source)

def pop(lru: LRU[_coconut_typevar_K_8, _coconut_typevar_V_8]) -> (_coconut.typing.Tuple[LRU[_coconut_typevar_K_8, _coconut_typevar_V_8], Maybe[(_coconut.typing.Tuple[_coconut_typevar_K_8, _coconut_typevar_V_8])]]):  #124 (line in Coconut source)
    """
    pop :: Ord key => LRU key val -> (LRU key val, Maybe (key, val))
    -- takes out the least recently used
    """  #128 (line in Coconut source)
    _coconut_case_match_to_2 = PSQ.minView(lru.queue)  #129 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #130 (line in Coconut source)
    if TYPE_CHECKING:  #130 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #130 (line in Coconut source)
        _coconut_match_set_name_k = _coconut.unmatched  #130 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #130 (line in Coconut source)
        _coconut_match_set_name_rest = _coconut.unmatched  #130 (line in Coconut source)
        k = _coconut.unmatched  #130 (line in Coconut source)
        x = _coconut.unmatched  #130 (line in Coconut source)
        rest = _coconut.unmatched  #130 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #130 (line in Coconut source)
        _coconut_match_temp_6 = _coconut_match_fields(_coconut_case_match_to_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #130 (line in Coconut source)
        if _coconut_match_temp_6 is not None:  #130 (line in Coconut source)
            _coconut_match_temp_7 = _coconut_match_temp_6[0]  #130 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_7, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_7) == 4):  #130 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_temp_7[0]  #130 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_7[2]  #130 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_7[3]  #130 (line in Coconut source)
                _coconut_case_match_check_2 = True  #130 (line in Coconut source)
    if _coconut_case_match_check_2:  #130 (line in Coconut source)
        k = _coconut_match_set_name_k  #130 (line in Coconut source)
        x = _coconut_match_set_name_x  #130 (line in Coconut source)
        rest = _coconut_match_set_name_rest  #130 (line in Coconut source)
    if _coconut_case_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #130 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Just((k, _, x, rest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #130 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #130 (line in Coconut source)
        return ((lru)._replace(queue=rest), Just((k, x)))  #130 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #131 (line in Coconut source)
        if TYPE_CHECKING:  #131 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #131 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #131 (line in Coconut source)
            _coconut_match_temp_8 = _coconut_match_fields(_coconut_case_match_to_2, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #131 (line in Coconut source)
            if _coconut_match_temp_8 is not None:  #131 (line in Coconut source)
                _coconut_case_match_check_2 = True  #131 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #131 (line in Coconut source)
            return (lru, nothing)  #131 (line in Coconut source)


    if _coconut_case_match_check_2 is False:  #129 (line in Coconut source)
        if TYPE_CHECKING:  #129 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #129 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #129 (line in Coconut source)
                _coconut.match_already_handled()  #129 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #129 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_2)  #129 (line in Coconut source)
                _coconut_exhaustiveness_field_2 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(_coconut_case_match_to_2))[0]  #129 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_2, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_2) == 4:  #129 (line in Coconut source)
                    _coconut.match_already_handled()  #129 (line in Coconut source)
                else:  #129 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_2, _coconut_exhaustiveness_field_2 if not _coconut.isinstance(_coconut_exhaustiveness_field_2, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #129 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_2)  #129 (line in Coconut source)
            else:  #129 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_2)  #129 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_2)  #129 (line in Coconut source)

    raise _coconut_MatchError('match PSQ.minView(lru.queue):', _coconut_case_match_to_2)  #129 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(pop)  #124 (line in Coconut source)


@_coconut_tco  #134 (line in Coconut source)
def size(lru: LRU[T.Any, T.Any]) -> int:  #134 (line in Coconut source)
    """
    size :: LRU key val -> Int
    """  #137 (line in Coconut source)
    return _coconut_tail_call_of(PSQ.size)(lru.queue)  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(size)  #134 (line in Coconut source)


def maxSize(lru: LRU[T.Any, T.Any]) -> _coconut.typing.Optional[int]:  #141 (line in Coconut source)
    """
    maxSize :: LRU key val -> Maybe Integer
    """  #144 (line in Coconut source)
    return lru.maxSize  #145 (line in Coconut source)


#: pairs :: Ord key => Fold (LRU key val) (key, val)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(maxSize)  #141 (line in Coconut source)


pairs: Fold = folding(toList)  #149 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #149 (line in Coconut source)

#: keys :: Ord key => Fold (LRU key val) key
keys: Fold = folding(lambda lru: [k for k, _ in toList(lru)])  #152 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #152 (line in Coconut source)


__all__ = [  #155 (line in Coconut source)
    "LRU",  #156 (line in Coconut source)
    "newLRU",  #157 (line in Coconut source)
    "fromList",  #158 (line in Coconut source)
    "toList",  #159 (line in Coconut source)
    "insert",  #160 (line in Coconut source)
    "insertInforming",  #161 (line in Coconut source)
    "lookup",  #162 (line in Coconut source)
    "delete",  #163 (line in Coconut source)
    "pop",  #164 (line in Coconut source)
    "size",  #165 (line in Coconut source)
    "maxSize",  #166 (line in Coconut source)
    "pairs",  #167 (line in Coconut source)
    "keys"]  #168 (line in Coconut source)
