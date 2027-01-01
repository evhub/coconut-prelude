#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x3eeb7177

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../../prelude-source/Control/Concurrent/STM/TChan.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Concurrent.STM.TChan: transactional unbounded FIFO channels, which
can be duplicated so that several readers each see every item (and
broadcast channels, which only their duplicates can read).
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



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

from prelude.base.classes import seqM  #9 (line in Coconut source)
from prelude.base.classes import bind  #9 (line in Coconut source)
from prelude.base.classes import fmap  #9 (line in Coconut source)
from prelude.base.classes import liftA2  #9 (line in Coconut source)
from prelude.base.types import Maybe  #10 (line in Coconut source)
from prelude.base.types import Unit  #10 (line in Coconut source)
from prelude.base.types import Just  #10 (line in Coconut source)
from prelude.base.types import nothing  #10 (line in Coconut source)
from prelude.base.types import error  #10 (line in Coconut source)
from prelude.base.io import IO  #11 (line in Coconut source)
from prelude.Control.Monad.STM import STM  #12 (line in Coconut source)
from prelude.Control.Monad.STM import TVar  #12 (line in Coconut source)
from prelude.Control.Monad.STM import newTVar  #12 (line in Coconut source)
from prelude.Control.Monad.STM import newTVarIO  #12 (line in Coconut source)
from prelude.Control.Monad.STM import readTVar  #12 (line in Coconut source)
from prelude.Control.Monad.STM import writeTVar  #12 (line in Coconut source)
from prelude.Control.Monad.STM import retry  #12 (line in Coconut source)


class _coconut_union__TList(_coconut.union_base):  #23 (line in Coconut source)
    """
    data TList a = TNil | TCons a (TVar (TList a))
    -- a linked list of TVars, whose last TVar (the hole) holds TNil until
    --  the next write fills it
    """  #28 (line in Coconut source)
    __slots__ = ()  #23 (line in Coconut source)
    if TYPE_CHECKING:  #23 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_TNil], _coconut.typing.Type[_TCons]], ...]]'  #23 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union__TList]]'  #23 (line in Coconut source)
    else:  #23 (line in Coconut source)
        _coconut_union_variants = ('_TNil', '_TCons')  #23 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union__TList = _coconut.class_named(_coconut_py_str('_TList'))(_coconut_union__TList)  #23 (line in Coconut source)
class _TNil(_coconut_union__TList, _coconut.collections.namedtuple("_TNil", ()), _coconut.union_variant):  #29 (line in Coconut source)
    __slots__ = ()  #29 (line in Coconut source)
    _coconut_is_data = True  #29 (line in Coconut source)
    __match_args__ = ()  #29 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #29 (line in Coconut source)
    def __eq__(self, other):  #29 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #29 (line in Coconut source)
    def __hash__(self):  #29 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #29 (line in Coconut source)
    if not TYPE_CHECKING:  #29 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #29 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #29 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #29 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #29 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #29 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #29 (line in Coconut source)

class _TCons(_coconut_union__TList, _coconut.NamedTuple("_TCons", [("head", 'T.Any'), ("tail", 'TVar')]), _coconut.union_variant):  #30 (line in Coconut source)
    __slots__ = ()  #30 (line in Coconut source)
    _coconut_is_data = True  #30 (line in Coconut source)
    __match_args__ = ('head', 'tail')  #30 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #30 (line in Coconut source)
    def __eq__(self, other):  #30 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #30 (line in Coconut source)
    def __hash__(self):  #30 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #30 (line in Coconut source)
    if not TYPE_CHECKING:  #30 (line in Coconut source)
        head: T.Any  #30 (line in Coconut source)
        tail: TVar  #30 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #30 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #30 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #30 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #30 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #30 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (head, tail,) = _coconut.data_field_getters(2)  #30 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #30 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('head', 'tail'))  #30 (line in Coconut source)


if TYPE_CHECKING:  #23 (line in Coconut source)
    _TList: _coconut.typing.TypeAlias = _TNil | _TCons  #23 (line in Coconut source)
else:  #23 (line in Coconut source)
    _coconut_union__TList.__union_variants__ = (_TNil, _TCons)  #23 (line in Coconut source)
    _coconut_union__TList.__union__ = _coconut_union__TList  #23 (line in Coconut source)
    _TList = _coconut_union__TList  #23 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #33 (line in Coconut source)
if TYPE_CHECKING:  #33 (line in Coconut source)
    class _coconut_data_fields_TChan(_coconut.typing.Tuple['TVar', 'TVar'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #33 (line in Coconut source)
        __match_args__ = ('read', 'write')  #33 (line in Coconut source)
        def __new__(cls, read: 'TVar', write: 'TVar') -> 'TChan[_coconut.typing.Any]':  #33 (line in Coconut source)
            raise _coconut.NotImplementedError()  #33 (line in Coconut source)
        @_coconut.property  #33 (line in Coconut source)
        def read(self) -> 'TVar':  #33 (line in Coconut source)
            raise _coconut.NotImplementedError()  #33 (line in Coconut source)
        @_coconut.property  #33 (line in Coconut source)
        def write(self) -> 'TVar':  #33 (line in Coconut source)
            raise _coconut.NotImplementedError()  #33 (line in Coconut source)
else:  #33 (line in Coconut source)
    class _coconut_data_fields_TChan(_coconut.NamedTuple("TChan", [("read", 'TVar'), ("write", 'TVar')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #33 (line in Coconut source)
        __slots__ = ()  #33 (line in Coconut source)
class TChan(_coconut_data_fields_TChan[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #33 (line in Coconut source)
    """
    data TChan a
    -- a TVar holding the read end of a linked list of TVars, and a TVar
    --  holding its hole, where writes go (as in the stm package); dupTChan
    --  shares the hole, so every duplicate sees every later write
    """  #39 (line in Coconut source)
    __slots__ = ()  #33 (line in Coconut source)
    _coconut_is_data = True  #33 (line in Coconut source)
    __match_args__ = ('read', 'write')  #33 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #33 (line in Coconut source)
    def __eq__(self, other):  #33 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #33 (line in Coconut source)
    def __hash__(self):  #33 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #33 (line in Coconut source)
    if not TYPE_CHECKING:  #33 (line in Coconut source)
        read: TVar  #33 (line in Coconut source)
        write: TVar  #33 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #33 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #33 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #33 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #33 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #33 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (read, write,) = _coconut.data_field_getters(2)  #33 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #33 (line in Coconut source)

    def __repr__(self) -> str:  #40 (line in Coconut source)
        return "<TChan>"  #40 (line in Coconut source)


    #: newTChan :: STM (TChan a)

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('read', 'write'))  #40 (line in Coconut source)

newTChan: STM[TChan[T.Any]] = (bind)(newTVar(_TNil()),  #44 (line in Coconut source)
    (lambda hole: (bind)(newTVar(hole), (lambda read: (fmap)(_coconut_partial(TChan, read), newTVar(hole))))))  #45 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #44 (line in Coconut source)

#: newTChanIO :: IO (TChan a)
newTChanIO: IO[TChan[T.Any]] = (bind)(newTVarIO(_TNil()),  #49 (line in Coconut source)
    (lambda hole: liftA2(TChan, newTVarIO(hole), newTVarIO(hole))))  #50 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #49 (line in Coconut source)

#: the read end of a broadcast channel, which can't be read
_broadcast_read = TVar(_TNil())  #54 (line in Coconut source)

#: newBroadcastTChan :: STM (TChan a)
#: -- a write-only channel, whose items only its duplicates (dupTChan) see
newBroadcastTChan: STM[TChan[T.Any]] = (bind)(newTVar(_TNil()),  #58 (line in Coconut source)
    (lambda hole: (bind)(newTVar(_broadcast_read),  #59 (line in Coconut source)
        (lambda read: (fmap)(_coconut_partial(TChan, read), newTVar(hole))))))  #60 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #58 (line in Coconut source)

#: newBroadcastTChanIO :: IO (TChan a)
newBroadcastTChanIO: IO[TChan[T.Any]] = liftA2(  #65 (line in Coconut source)
    TChan, newTVarIO(_broadcast_read), (bind)(newTVarIO(_TNil()), newTVarIO))  #66 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #65 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #70 (line in Coconut source)

@_coconut_tco  #73 (line in Coconut source)
def writeTChan(chan: TChan[_coconut_typevar_A_1], value: _coconut_typevar_A_1) -> STM[Unit]:  #70 (line in Coconut source)
    """
    writeTChan :: TChan a -> a -> STM ()
    """  #73 (line in Coconut source)
    return _coconut_tail_call_of((bind))(readTVar(chan.write), (lambda hole: (bind)(newTVar(_TNil())  #74 (line in Coconut source)
        , (lambda new_hole: (seqM)(writeTVar(hole, _TCons(value, new_hole)), writeTVar(  #75 (line in Coconut source)
            chan.write, new_hole))))))  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeTChan)  #70 (line in Coconut source)


@_coconut_tco  #81 (line in Coconut source)
def _head(chan: TChan) -> STM:  #81 (line in Coconut source)
    """The node at chan's read end."""  #82 (line in Coconut source)
    return _coconut_tail_call_of((bind))(readTVar(chan.read),  #83 (line in Coconut source)
        (lambda node: error(  #84 (line in Coconut source)
            "reading from a TChan created by newBroadcastTChan; use dupTChan first"  #85 (line in Coconut source)
        ) if node is _broadcast_read else readTVar(node)))  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_head)  #81 (line in Coconut source)


if TYPE_CHECKING:  #90 (line in Coconut source)
    @_coconut_tco  #90 (line in Coconut source)
    def _take(chan: TChan, node: _TList, wrap: _coconut.typing.Callable[[T.Any], T.Any], otherwise: STM) -> STM:  #90 (line in Coconut source)
        """Advances chan past its next item, giving wrap(item), or gives otherwise if chan is empty."""  #90 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #90 (line in Coconut source)
            if _coconut.isinstance(node, _TCons) or _coconut.isinstance(node, _TNil):  #90 (line in Coconut source)
                pass  #90 (line in Coconut source)
            else:  #90 (line in Coconut source)
                _coconut.match_must_be_total(node)  #90 (line in Coconut source)
        if _coconut.isinstance(node, _TCons):  #93 (line in Coconut source)
            x = node.head  #94 (line in Coconut source)
            rest = node.tail  #94 (line in Coconut source)
            return ((seqM)(writeTVar(chan.read, rest), STM.__pure__(wrap(x))))  #94 (line in Coconut source)
        if _coconut.isinstance(node, _TNil):  #96 (line in Coconut source)
            return otherwise  #96 (line in Coconut source)


        raise _coconut.NotImplementedError  #90 (line in Coconut source)
else:  #90 (line in Coconut source)
    @_coconut_tco  #90 (line in Coconut source)
    @_coconut_match_params('2 chan, node, wrap, otherwise', {"chan": 'TChan', "node": '_TList', "wrap": '_coconut.typing.Callable[[T.Any], T.Any]', "otherwise": 'STM', "return": 'STM'})  #90 (line in Coconut source)
    def _take(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #90 (line in Coconut source)
        """Advances chan past its next item, giving wrap(item), or gives otherwise if chan is empty."""  #90 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #90 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #90 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #90 (line in Coconut source)
        if not _coconut_match_check_0:  #93 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("chan" not in _coconut_match_kwargs) and ("wrap" not in _coconut_match_kwargs):  #93 (line in Coconut source)
                _coconut_match_set_name_chan = _coconut_match_args[0]  #93 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #93 (line in Coconut source)
                _coconut_match_set_name_wrap = _coconut_match_args[2]  #93 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, _TCons):  #93 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is _TCons and _coconut.len(_coconut_match_temp_0) == 2 else _coconut_match_data_fields(_coconut_match_temp_0, _TCons, '_TCons', 2)  #93 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #93 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_1[0]  #93 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_1[1]  #93 (line in Coconut source)
                        if not _coconut_match_kwargs:  #93 (line in Coconut source)
                            _coconut_match_check_0 = True  #93 (line in Coconut source)
            if _coconut_match_check_0:  #93 (line in Coconut source)
                chan = _coconut_match_set_name_chan  #93 (line in Coconut source)
                x = _coconut_match_set_name_x  #93 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #93 (line in Coconut source)
                wrap = _coconut_match_set_name_wrap  #93 (line in Coconut source)

                return _coconut_tail_call_of((seqM))(writeTVar(chan.read, rest), STM.__pure__(wrap(x)))  #94 (line in Coconut source)

        if not _coconut_match_check_0:  #96 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("otherwise" in _coconut_match_kwargs)):  #96 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1]  #96 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("otherwise")  #96 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, _TNil):  #96 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is _TNil and _coconut.len(_coconut_match_temp_2) == 0 else _coconut_match_data_fields(_coconut_match_temp_2, _TNil, '_TNil', 0)  #96 (line in Coconut source)
                    _coconut_match_set_name_otherwise = _coconut_match_temp_3  #96 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #96 (line in Coconut source)
                        if not _coconut_match_kwargs:  #96 (line in Coconut source)
                            _coconut_match_check_0 = True  #96 (line in Coconut source)
            if _coconut_match_check_0:  #96 (line in Coconut source)
                otherwise = _coconut_match_set_name_otherwise  #96 (line in Coconut source)

                return otherwise  #96 (line in Coconut source)



        if _coconut_match_check_0 is False:  #90 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _take', _coconut_match_args, _coconut_match_kwargs)  #90 (line in Coconut source)




_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #99 (line in Coconut source)

@_coconut_tco  #103 (line in Coconut source)
def readTChan(chan: TChan[_coconut_typevar_A_2]) -> STM[_coconut_typevar_A_2]:  #99 (line in Coconut source)
    """
    readTChan :: TChan a -> STM a
    -- retries while chan is empty
    """  #103 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_head(chan), _coconut_complex_partial(_take, {0: chan, 2: ident, 3: retry}, 4, ()))  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readTChan)  #99 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #107 (line in Coconut source)

@_coconut_tco  #110 (line in Coconut source)
def tryReadTChan(chan: TChan[_coconut_typevar_A_3]) -> STM[Maybe[_coconut_typevar_A_3]]:  #107 (line in Coconut source)
    """
    tryReadTChan :: TChan a -> STM (Maybe a)
    """  #110 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_head(chan), _coconut_complex_partial(_take, {0: chan, 2: Just, 3: STM.__pure__(nothing)}, 4, ()))  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryReadTChan)  #107 (line in Coconut source)


if TYPE_CHECKING:  #114 (line in Coconut source)
    @_coconut_tco  #114 (line in Coconut source)
    def _peek(node: _TList, wrap: _coconut.typing.Callable[[T.Any], T.Any], otherwise: STM) -> STM:  #114 (line in Coconut source)
        """The next item in a channel whose read end is node, as wrap(item), or otherwise if it's empty."""  #114 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #114 (line in Coconut source)
            if _coconut.isinstance(node, _TCons) or _coconut.isinstance(node, _TNil):  #114 (line in Coconut source)
                pass  #114 (line in Coconut source)
            else:  #114 (line in Coconut source)
                _coconut.match_must_be_total(node)  #114 (line in Coconut source)
        if _coconut.isinstance(node, _TCons):  #117 (line in Coconut source)
            x = node.head  #117 (line in Coconut source)
            return STM.__pure__(wrap(x))  #117 (line in Coconut source)
        if _coconut.isinstance(node, _TNil):  #118 (line in Coconut source)
            return otherwise  #118 (line in Coconut source)


        raise _coconut.NotImplementedError  #114 (line in Coconut source)
else:  #114 (line in Coconut source)
    @_coconut_tco  #114 (line in Coconut source)
    @_coconut_match_params('1 node, wrap, otherwise', {"node": '_TList', "wrap": '_coconut.typing.Callable[[T.Any], T.Any]', "otherwise": 'STM', "return": 'STM'})  #114 (line in Coconut source)
    def _peek(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #114 (line in Coconut source)
        """The next item in a channel whose read end is node, as wrap(item), or otherwise if it's empty."""  #114 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #114 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #114 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #114 (line in Coconut source)
        if not _coconut_match_check_1:  #117 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("wrap" not in _coconut_match_kwargs):  #117 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #117 (line in Coconut source)
                _coconut_match_set_name_wrap = _coconut_match_args[1]  #117 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, _TCons):  #117 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_temp_5 if _coconut_type(_coconut_match_temp_5) is _TCons and _coconut.len(_coconut_match_temp_5) == 2 else _coconut_match_data_fields(_coconut_match_temp_5, _TCons, '_TCons', 2)  #117 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #117 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_6[0]  #117 (line in Coconut source)
                        if not _coconut_match_kwargs:  #117 (line in Coconut source)
                            _coconut_match_check_1 = True  #117 (line in Coconut source)
            if _coconut_match_check_1:  #117 (line in Coconut source)
                x = _coconut_match_set_name_x  #117 (line in Coconut source)
                wrap = _coconut_match_set_name_wrap  #117 (line in Coconut source)

                return _coconut_tail_call_of(STM.__pure__)(wrap(x))  #117 (line in Coconut source)

        if not _coconut_match_check_1:  #118 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("otherwise" in _coconut_match_kwargs)):  #118 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0]  #118 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("otherwise")  #118 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, _TNil):  #118 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_temp_7 if _coconut_type(_coconut_match_temp_7) is _TNil and _coconut.len(_coconut_match_temp_7) == 0 else _coconut_match_data_fields(_coconut_match_temp_7, _TNil, '_TNil', 0)  #118 (line in Coconut source)
                    _coconut_match_set_name_otherwise = _coconut_match_temp_8  #118 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #118 (line in Coconut source)
                        if not _coconut_match_kwargs:  #118 (line in Coconut source)
                            _coconut_match_check_1 = True  #118 (line in Coconut source)
            if _coconut_match_check_1:  #118 (line in Coconut source)
                otherwise = _coconut_match_set_name_otherwise  #118 (line in Coconut source)

                return otherwise  #118 (line in Coconut source)



        if _coconut_match_check_1 is False:  #114 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _peek', _coconut_match_args, _coconut_match_kwargs)  #114 (line in Coconut source)




_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #121 (line in Coconut source)

@_coconut_tco  #125 (line in Coconut source)
def peekTChan(chan: TChan[_coconut_typevar_A_4]) -> STM[_coconut_typevar_A_4]:  #121 (line in Coconut source)
    """
    peekTChan :: TChan a -> STM a
    -- the next item, without removing it; retries while chan is empty
    """  #125 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_head(chan), _coconut_complex_partial(_peek, {1: ident, 2: retry}, 3, ()))  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(peekTChan)  #121 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #129 (line in Coconut source)

@_coconut_tco  #132 (line in Coconut source)
def tryPeekTChan(chan: TChan[_coconut_typevar_A_5]) -> STM[Maybe[_coconut_typevar_A_5]]:  #129 (line in Coconut source)
    """
    tryPeekTChan :: TChan a -> STM (Maybe a)
    """  #132 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_head(chan), _coconut_complex_partial(_peek, {1: Just, 2: STM.__pure__(nothing)}, 3, ()))  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryPeekTChan)  #129 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #136 (line in Coconut source)

@_coconut_tco  #141 (line in Coconut source)
def dupTChan(chan: TChan[_coconut_typevar_A_6]) -> STM[TChan[_coconut_typevar_A_6]]:  #136 (line in Coconut source)
    """
    dupTChan :: TChan a -> STM (TChan a)
    -- a new, empty channel that gets every item written to chan from now on
    --  (as chan does)
    """  #141 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_coconut_complex_partial(TChan, {1: chan.write}, 2, ()), (bind)(readTVar(chan.write), newTVar))  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dupTChan)  #136 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #145 (line in Coconut source)

@_coconut_tco  #149 (line in Coconut source)
def cloneTChan(chan: TChan[_coconut_typevar_A_7]) -> STM[TChan[_coconut_typevar_A_7]]:  #145 (line in Coconut source)
    """
    cloneTChan :: TChan a -> STM (TChan a)
    -- like dupTChan, but the new channel starts with chan's unread items
    """  #149 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_coconut_complex_partial(TChan, {1: chan.write}, 2, ()), (bind)(readTVar(chan.read), newTVar))  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cloneTChan)  #145 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #153 (line in Coconut source)

@_coconut_tco  #157 (line in Coconut source)
def unGetTChan(chan: TChan[_coconut_typevar_A_8], value: _coconut_typevar_A_8) -> STM[Unit]:  #153 (line in Coconut source)
    """
    unGetTChan :: TChan a -> a -> STM ()
    -- puts value back at the read end of chan
    """  #157 (line in Coconut source)
    return _coconut_tail_call_of((bind))(  #158 (line in Coconut source)
        (bind)(  #160 (line in Coconut source)
        readTVar(chan.read),  #159 (line in Coconut source)
        (lambda node: newTVar(_TCons(value, node)))),  #160 (line in Coconut source)
        _coconut_partial(writeTVar, chan.read))  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unGetTChan)  #153 (line in Coconut source)


@_coconut_tco  #165 (line in Coconut source)
def isEmptyTChan(chan: TChan[T.Any]) -> STM[bool]:  #165 (line in Coconut source)
    """
    isEmptyTChan :: TChan a -> STM Bool
    """  #168 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_coconut_complex_partial(isinstance, {1: _TNil}, 2, ()), _head(chan))  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isEmptyTChan)  #165 (line in Coconut source)


__all__ = [  #172 (line in Coconut source)
    "TChan",  #173 (line in Coconut source)
    "newTChan",  #174 (line in Coconut source)
    "newTChanIO",  #175 (line in Coconut source)
    "newBroadcastTChan",  #176 (line in Coconut source)
    "newBroadcastTChanIO",  #177 (line in Coconut source)
    "writeTChan",  #178 (line in Coconut source)
    "readTChan",  #179 (line in Coconut source)
    "tryReadTChan",  #180 (line in Coconut source)
    "peekTChan",  #181 (line in Coconut source)
    "tryPeekTChan",  #182 (line in Coconut source)
    "dupTChan",  #183 (line in Coconut source)
    "cloneTChan",  #184 (line in Coconut source)
    "unGetTChan",  #185 (line in Coconut source)
    "isEmptyTChan"]  #186 (line in Coconut source)
