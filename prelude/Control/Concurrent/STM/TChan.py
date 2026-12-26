#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x138f2686

# Compiled with Coconut version 3.4.0-post_dev75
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
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType]
else:
    from __coconut__ import *
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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
from prelude.base.types import Maybe  #10 (line in Coconut source)
from prelude.base.types import Unit  #10 (line in Coconut source)
from prelude.base.types import Just  #10 (line in Coconut source)
from prelude.base.types import nothing  #10 (line in Coconut source)
from prelude.base.types import error  #10 (line in Coconut source)
from prelude.base.io import IO  #11 (line in Coconut source)
from prelude.Control.Monad.STM import STM  #12 (line in Coconut source)
from prelude.Control.Monad.STM import TVar  #12 (line in Coconut source)
from prelude.Control.Monad.STM import newTVar  #12 (line in Coconut source)
from prelude.Control.Monad.STM import readTVar  #12 (line in Coconut source)
from prelude.Control.Monad.STM import writeTVar  #12 (line in Coconut source)
from prelude.Control.Monad.STM import retry  #12 (line in Coconut source)


class _coconut_union__TList(_coconut.union_base):  #15 (line in Coconut source)
    """
    data TList a = TNil | TCons a (TVar (TList a))
    -- a linked list of TVars, whose last TVar (the hole) holds TNil until
    --  the next write fills it
    """  #20 (line in Coconut source)
    __slots__ = ()  #15 (line in Coconut source)
    if TYPE_CHECKING:  #15 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_TNil], _coconut.typing.Type[_TCons]], ...]]'  #15 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union__TList]]'  #15 (line in Coconut source)
    else:  #15 (line in Coconut source)
        _coconut_union_variants = ('_TNil', '_TCons')  #15 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union__TList = _coconut.class_named(_coconut_py_str('_TList'))(_coconut_union__TList)  #15 (line in Coconut source)
class _TNil(_coconut_union__TList, _coconut.collections.namedtuple("_TNil", ()), _coconut.union_variant):  #21 (line in Coconut source)
    __slots__ = ()  #21 (line in Coconut source)
    _coconut_is_data = True  #21 (line in Coconut source)
    __match_args__ = ()  #21 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #21 (line in Coconut source)
    def __eq__(self, other):  #21 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #21 (line in Coconut source)
    def __hash__(self):  #21 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #21 (line in Coconut source)
    if not TYPE_CHECKING:  #21 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #21 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #21 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #21 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #21 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #21 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #21 (line in Coconut source)

class _TCons(_coconut_union__TList, _coconut.NamedTuple("_TCons", [("head", 'T.Any'), ("tail", 'TVar')]), _coconut.union_variant):  #22 (line in Coconut source)
    __slots__ = ()  #22 (line in Coconut source)
    _coconut_is_data = True  #22 (line in Coconut source)
    __match_args__ = ('head', 'tail')  #22 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #22 (line in Coconut source)
    def __eq__(self, other):  #22 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #22 (line in Coconut source)
    def __hash__(self):  #22 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #22 (line in Coconut source)
    if not TYPE_CHECKING:  #22 (line in Coconut source)
        head: T.Any  #22 (line in Coconut source)
        tail: TVar  #22 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #22 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #22 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #22 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #22 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #22 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (head, tail,) = _coconut.data_field_getters(2)  #22 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #22 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('head', 'tail'))  #22 (line in Coconut source)


if TYPE_CHECKING:  #15 (line in Coconut source)
    _TList = _TNil | _TCons  #15 (line in Coconut source)
else:  #15 (line in Coconut source)
    _coconut_union__TList.__union_variants__ = (_TNil, _TCons)  #15 (line in Coconut source)
    _coconut_union__TList.__union__ = _coconut_union__TList  #15 (line in Coconut source)
    _TList = _coconut_union__TList  #15 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #25 (line in Coconut source)
if TYPE_CHECKING:  #25 (line in Coconut source)
    class _coconut_data_fields_TChan(_coconut.typing.Tuple['TVar', 'TVar'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #25 (line in Coconut source)
        __match_args__ = ('read', 'write')  #25 (line in Coconut source)
        def __new__(cls, read: 'TVar', write: 'TVar') -> 'TChan[_coconut.typing.Any]':  #25 (line in Coconut source)
            raise _coconut.NotImplementedError()  #25 (line in Coconut source)
        @_coconut.property  #25 (line in Coconut source)
        def read(self) -> 'TVar':  #25 (line in Coconut source)
            raise _coconut.NotImplementedError()  #25 (line in Coconut source)
        @_coconut.property  #25 (line in Coconut source)
        def write(self) -> 'TVar':  #25 (line in Coconut source)
            raise _coconut.NotImplementedError()  #25 (line in Coconut source)
else:  #25 (line in Coconut source)
    class _coconut_data_fields_TChan(_coconut.NamedTuple("TChan", [("read", 'TVar'), ("write", 'TVar')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #25 (line in Coconut source)
        __slots__ = ()  #25 (line in Coconut source)
class TChan(_coconut_data_fields_TChan[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #25 (line in Coconut source)
    """
    data TChan a
    -- a TVar holding the read end of a linked list of TVars, and a TVar
    --  holding its hole, where writes go (as in the stm package); dupTChan
    --  shares the hole, so every duplicate sees every later write
    """  #31 (line in Coconut source)
    __slots__ = ()  #25 (line in Coconut source)
    _coconut_is_data = True  #25 (line in Coconut source)
    __match_args__ = ('read', 'write')  #25 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #25 (line in Coconut source)
    def __eq__(self, other):  #25 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #25 (line in Coconut source)
    def __hash__(self):  #25 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #25 (line in Coconut source)
    if not TYPE_CHECKING:  #25 (line in Coconut source)
        read: TVar  #25 (line in Coconut source)
        write: TVar  #25 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #25 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #25 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #25 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #25 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (read, write,) = _coconut.data_field_getters(2)  #25 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #25 (line in Coconut source)

    def __repr__(self) -> str:  #32 (line in Coconut source)
        return "<TChan>"  #32 (line in Coconut source)


    #: newTChan :: STM (TChan a)

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('read', 'write'))  #32 (line in Coconut source)

newTChan: STM[TChan[T.Any]] = (bind)(newTVar(_TNil()),  #36 (line in Coconut source)
    (lambda hole: (bind)(newTVar(hole), (lambda read: (fmap)(_coconut_partial(TChan, read), newTVar(hole))))))  #37 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #36 (line in Coconut source)

def _new_tchan(hole: TVar) -> TChan:  #40 (line in Coconut source)
    return TChan(TVar(hole), TVar(hole))  #40 (line in Coconut source)


#: newTChanIO :: IO (TChan a)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_new_tchan)  #40 (line in Coconut source)


newTChanIO: IO[TChan[T.Any]] = IO(lambda: _new_tchan(TVar(_TNil())))  #44 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #44 (line in Coconut source)

#: the read end of a broadcast channel, which can't be read
_broadcast_read = TVar(_TNil())  #47 (line in Coconut source)

#: newBroadcastTChan :: STM (TChan a)
#: -- a write-only channel, whose items only its duplicates (dupTChan) see
newBroadcastTChan: STM[TChan[T.Any]] = (bind)(newTVar(_TNil()),  #51 (line in Coconut source)
    (lambda hole: (bind)(newTVar(_broadcast_read),  #52 (line in Coconut source)
        (lambda read: (fmap)(_coconut_partial(TChan, read), newTVar(hole))))))  #53 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #51 (line in Coconut source)

#: newBroadcastTChanIO :: IO (TChan a)
newBroadcastTChanIO: IO[TChan[T.Any]] = IO(  #58 (line in Coconut source)
    lambda: TChan(TVar(_broadcast_read), TVar(TVar(_TNil()))))  #59 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #58 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #63 (line in Coconut source)

@_coconut_tco  #66 (line in Coconut source)
def writeTChan(chan: TChan[_coconut_typevar_A_1], value: _coconut_typevar_A_1) -> STM[Unit]:  #63 (line in Coconut source)
    """
    writeTChan :: TChan a -> a -> STM ()
    """  #66 (line in Coconut source)
    return _coconut_tail_call_of((bind))(readTVar(chan.write), (lambda hole: (bind)(newTVar(_TNil())  #67 (line in Coconut source)
        , (lambda new_hole: (seqM)(writeTVar(hole, _TCons(value, new_hole)), writeTVar(  #68 (line in Coconut source)
            chan.write, new_hole))))))  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeTChan)  #63 (line in Coconut source)


@_coconut_tco  #74 (line in Coconut source)
def _head(chan: TChan) -> STM:  #74 (line in Coconut source)
    """The node at chan's read end."""  #75 (line in Coconut source)
    return _coconut_tail_call_of((bind))(readTVar(chan.read),  #76 (line in Coconut source)
        (lambda node: error(  #77 (line in Coconut source)
            "reading from a TChan created by newBroadcastTChan; use dupTChan first"  #78 (line in Coconut source)
        ) if node is _broadcast_read else readTVar(node)))  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_head)  #74 (line in Coconut source)


if TYPE_CHECKING:  #83 (line in Coconut source)
    @_coconut_tco  #83 (line in Coconut source)
    def _take(chan: TChan, node: _TList, wrap: _coconut.typing.Callable[[T.Any], T.Any], otherwise: STM) -> STM:  #83 (line in Coconut source)
        """Advances chan past its next item, giving wrap(item), or gives otherwise if chan is empty."""  #83 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #83 (line in Coconut source)
            if _coconut.isinstance(node, _TCons) or _coconut.isinstance(node, _TNil):  #83 (line in Coconut source)
                pass  #83 (line in Coconut source)
            else:  #83 (line in Coconut source)
                _coconut.match_must_be_total(node)  #83 (line in Coconut source)
        if _coconut.isinstance(node, _TCons):  #86 (line in Coconut source)
            x = node.head  #87 (line in Coconut source)
            rest = node.tail  #87 (line in Coconut source)
            return ((seqM)(writeTVar(chan.read, rest), STM.__pure__(wrap(x))))  #87 (line in Coconut source)
        if _coconut.isinstance(node, _TNil):  #89 (line in Coconut source)
            return otherwise  #89 (line in Coconut source)


        raise _coconut.NotImplementedError  #83 (line in Coconut source)
else:  #83 (line in Coconut source)
    @_coconut_tco  #83 (line in Coconut source)
    @_coconut_match_params('2 chan, node, wrap, otherwise', {"chan": 'TChan', "node": '_TList', "wrap": '_coconut.typing.Callable[[T.Any], T.Any]', "otherwise": 'STM', "return": 'STM'})  #83 (line in Coconut source)
    def _take(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #83 (line in Coconut source)
        """Advances chan past its next item, giving wrap(item), or gives otherwise if chan is empty."""  #83 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #83 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #83 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #83 (line in Coconut source)
        if not _coconut_match_check_0:  #86 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("chan" not in _coconut_match_kwargs) and ("wrap" not in _coconut_match_kwargs):  #86 (line in Coconut source)
                _coconut_match_set_name_chan = _coconut_match_args[0]  #86 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #86 (line in Coconut source)
                _coconut_match_set_name_wrap = _coconut_match_args[2]  #86 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, _TCons):  #86 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is _TCons and _coconut.len(_coconut_match_temp_0) == 2 else _coconut_match_data_fields(_coconut_match_temp_0, _TCons, '_TCons', 2)  #86 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #86 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_1[0]  #86 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_1[1]  #86 (line in Coconut source)
                        if not _coconut_match_kwargs:  #86 (line in Coconut source)
                            _coconut_match_check_0 = True  #86 (line in Coconut source)
            if _coconut_match_check_0:  #86 (line in Coconut source)
                chan = _coconut_match_set_name_chan  #86 (line in Coconut source)
                x = _coconut_match_set_name_x  #86 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #86 (line in Coconut source)
                wrap = _coconut_match_set_name_wrap  #86 (line in Coconut source)

                return _coconut_tail_call_of((seqM))(writeTVar(chan.read, rest), STM.__pure__(wrap(x)))  #87 (line in Coconut source)

        if not _coconut_match_check_0:  #89 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("otherwise" in _coconut_match_kwargs)):  #89 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1]  #89 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("otherwise")  #89 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, _TNil):  #89 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is _TNil and _coconut.len(_coconut_match_temp_2) == 0 else _coconut_match_data_fields(_coconut_match_temp_2, _TNil, '_TNil', 0)  #89 (line in Coconut source)
                    _coconut_match_set_name_otherwise = _coconut_match_temp_3  #89 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #89 (line in Coconut source)
                        if not _coconut_match_kwargs:  #89 (line in Coconut source)
                            _coconut_match_check_0 = True  #89 (line in Coconut source)
            if _coconut_match_check_0:  #89 (line in Coconut source)
                otherwise = _coconut_match_set_name_otherwise  #89 (line in Coconut source)

                return otherwise  #89 (line in Coconut source)



        if _coconut_match_check_0 is False:  #83 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _take', _coconut_match_args, _coconut_match_kwargs)  #83 (line in Coconut source)




_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #92 (line in Coconut source)

@_coconut_tco  #96 (line in Coconut source)
def readTChan(chan: TChan[_coconut_typevar_A_2]) -> STM[_coconut_typevar_A_2]:  #92 (line in Coconut source)
    """
    readTChan :: TChan a -> STM a
    -- retries while chan is empty
    """  #96 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_head(chan), _coconut_complex_partial(_take, {0: chan, 2: ident, 3: retry}, 4, ()))  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readTChan)  #92 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #100 (line in Coconut source)

@_coconut_tco  #103 (line in Coconut source)
def tryReadTChan(chan: TChan[_coconut_typevar_A_3]) -> STM[Maybe[_coconut_typevar_A_3]]:  #100 (line in Coconut source)
    """
    tryReadTChan :: TChan a -> STM (Maybe a)
    """  #103 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_head(chan), _coconut_complex_partial(_take, {0: chan, 2: Just, 3: STM.__pure__(nothing)}, 4, ()))  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryReadTChan)  #100 (line in Coconut source)


if TYPE_CHECKING:  #107 (line in Coconut source)
    @_coconut_tco  #107 (line in Coconut source)
    def _peek(node: _TList, wrap: _coconut.typing.Callable[[T.Any], T.Any], otherwise: STM) -> STM:  #107 (line in Coconut source)
        """The next item in a channel whose read end is node, as wrap(item), or otherwise if it's empty."""  #107 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #107 (line in Coconut source)
            if _coconut.isinstance(node, _TCons) or _coconut.isinstance(node, _TNil):  #107 (line in Coconut source)
                pass  #107 (line in Coconut source)
            else:  #107 (line in Coconut source)
                _coconut.match_must_be_total(node)  #107 (line in Coconut source)
        if _coconut.isinstance(node, _TCons):  #110 (line in Coconut source)
            x = node.head  #110 (line in Coconut source)
            return STM.__pure__(wrap(x))  #110 (line in Coconut source)
        if _coconut.isinstance(node, _TNil):  #111 (line in Coconut source)
            return otherwise  #111 (line in Coconut source)


        raise _coconut.NotImplementedError  #107 (line in Coconut source)
else:  #107 (line in Coconut source)
    @_coconut_tco  #107 (line in Coconut source)
    @_coconut_match_params('1 node, wrap, otherwise', {"node": '_TList', "wrap": '_coconut.typing.Callable[[T.Any], T.Any]', "otherwise": 'STM', "return": 'STM'})  #107 (line in Coconut source)
    def _peek(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #107 (line in Coconut source)
        """The next item in a channel whose read end is node, as wrap(item), or otherwise if it's empty."""  #107 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #107 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #107 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #107 (line in Coconut source)
        if not _coconut_match_check_1:  #110 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("wrap" not in _coconut_match_kwargs):  #110 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #110 (line in Coconut source)
                _coconut_match_set_name_wrap = _coconut_match_args[1]  #110 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, _TCons):  #110 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_temp_5 if _coconut_type(_coconut_match_temp_5) is _TCons and _coconut.len(_coconut_match_temp_5) == 2 else _coconut_match_data_fields(_coconut_match_temp_5, _TCons, '_TCons', 2)  #110 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #110 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_6[0]  #110 (line in Coconut source)
                        if not _coconut_match_kwargs:  #110 (line in Coconut source)
                            _coconut_match_check_1 = True  #110 (line in Coconut source)
            if _coconut_match_check_1:  #110 (line in Coconut source)
                x = _coconut_match_set_name_x  #110 (line in Coconut source)
                wrap = _coconut_match_set_name_wrap  #110 (line in Coconut source)

                return _coconut_tail_call_of(STM.__pure__)(wrap(x))  #110 (line in Coconut source)

        if not _coconut_match_check_1:  #111 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("otherwise" in _coconut_match_kwargs)):  #111 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0]  #111 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("otherwise")  #111 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, _TNil):  #111 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_temp_7 if _coconut_type(_coconut_match_temp_7) is _TNil and _coconut.len(_coconut_match_temp_7) == 0 else _coconut_match_data_fields(_coconut_match_temp_7, _TNil, '_TNil', 0)  #111 (line in Coconut source)
                    _coconut_match_set_name_otherwise = _coconut_match_temp_8  #111 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #111 (line in Coconut source)
                        if not _coconut_match_kwargs:  #111 (line in Coconut source)
                            _coconut_match_check_1 = True  #111 (line in Coconut source)
            if _coconut_match_check_1:  #111 (line in Coconut source)
                otherwise = _coconut_match_set_name_otherwise  #111 (line in Coconut source)

                return otherwise  #111 (line in Coconut source)



        if _coconut_match_check_1 is False:  #107 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _peek', _coconut_match_args, _coconut_match_kwargs)  #107 (line in Coconut source)




_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #114 (line in Coconut source)

@_coconut_tco  #118 (line in Coconut source)
def peekTChan(chan: TChan[_coconut_typevar_A_4]) -> STM[_coconut_typevar_A_4]:  #114 (line in Coconut source)
    """
    peekTChan :: TChan a -> STM a
    -- the next item, without removing it; retries while chan is empty
    """  #118 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_head(chan), _coconut_complex_partial(_peek, {1: ident, 2: retry}, 3, ()))  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(peekTChan)  #114 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #122 (line in Coconut source)

@_coconut_tco  #125 (line in Coconut source)
def tryPeekTChan(chan: TChan[_coconut_typevar_A_5]) -> STM[Maybe[_coconut_typevar_A_5]]:  #122 (line in Coconut source)
    """
    tryPeekTChan :: TChan a -> STM (Maybe a)
    """  #125 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_head(chan), _coconut_complex_partial(_peek, {1: Just, 2: STM.__pure__(nothing)}, 3, ()))  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryPeekTChan)  #122 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #129 (line in Coconut source)

@_coconut_tco  #134 (line in Coconut source)
def dupTChan(chan: TChan[_coconut_typevar_A_6]) -> STM[TChan[_coconut_typevar_A_6]]:  #129 (line in Coconut source)
    """
    dupTChan :: TChan a -> STM (TChan a)
    -- a new, empty channel that gets every item written to chan from now on
    --  (as chan does)
    """  #134 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_coconut_complex_partial(TChan, {1: chan.write}, 2, ()), (bind)(readTVar(chan.write), newTVar))  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dupTChan)  #129 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #138 (line in Coconut source)

@_coconut_tco  #142 (line in Coconut source)
def cloneTChan(chan: TChan[_coconut_typevar_A_7]) -> STM[TChan[_coconut_typevar_A_7]]:  #138 (line in Coconut source)
    """
    cloneTChan :: TChan a -> STM (TChan a)
    -- like dupTChan, but the new channel starts with chan's unread items
    """  #142 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_coconut_complex_partial(TChan, {1: chan.write}, 2, ()), (bind)(readTVar(chan.read), newTVar))  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cloneTChan)  #138 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #146 (line in Coconut source)

@_coconut_tco  #150 (line in Coconut source)
def unGetTChan(chan: TChan[_coconut_typevar_A_8], value: _coconut_typevar_A_8) -> STM[Unit]:  #146 (line in Coconut source)
    """
    unGetTChan :: TChan a -> a -> STM ()
    -- puts value back at the read end of chan
    """  #150 (line in Coconut source)
    return _coconut_tail_call_of((bind))(  #151 (line in Coconut source)
        (bind)(  #153 (line in Coconut source)
        readTVar(chan.read),  #152 (line in Coconut source)
        (lambda node: newTVar(_TCons(value, node)))),  #153 (line in Coconut source)
        _coconut_partial(writeTVar, chan.read))  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unGetTChan)  #146 (line in Coconut source)


@_coconut_tco  #158 (line in Coconut source)
def isEmptyTChan(chan: TChan[T.Any]) -> STM[bool]:  #158 (line in Coconut source)
    """
    isEmptyTChan :: TChan a -> STM Bool
    """  #161 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_coconut_complex_partial(isinstance, {1: _TNil}, 2, ()), _head(chan))  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isEmptyTChan)  #158 (line in Coconut source)


__all__ = [  #165 (line in Coconut source)
    "TChan",  #166 (line in Coconut source)
    "newTChan",  #167 (line in Coconut source)
    "newTChanIO",  #168 (line in Coconut source)
    "newBroadcastTChan",  #169 (line in Coconut source)
    "newBroadcastTChanIO",  #170 (line in Coconut source)
    "writeTChan",  #171 (line in Coconut source)
    "readTChan",  #172 (line in Coconut source)
    "tryReadTChan",  #173 (line in Coconut source)
    "peekTChan",  #174 (line in Coconut source)
    "tryPeekTChan",  #175 (line in Coconut source)
    "dupTChan",  #176 (line in Coconut source)
    "cloneTChan",  #177 (line in Coconut source)
    "unGetTChan",  #178 (line in Coconut source)
    "isEmptyTChan"]  #179 (line in Coconut source)
