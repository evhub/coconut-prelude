#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd61562b8

# Compiled with Coconut version 3.3.1-post_dev12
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
import os as _coconut_os
_coconut_header_info = ('3.3.1-post_dev12', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #7 (line in Coconut source)

from prelude.base.classes import seqM  #9 (line in Coconut source)
from prelude.base.classes import bind  #9 (line in Coconut source)
from prelude.base.classes import fmap  #9 (line in Coconut source)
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
    else:  #15 (line in Coconut source)
        _coconut_union_variants = ('_TNil', '_TCons')  #15 (line in Coconut source)
_coconut_union__TList.__name__ = _coconut_union__TList.__qualname__ = _coconut_py_str('_TList')  #15 (line in Coconut source)
class _TNil(_coconut_union__TList, _coconut.collections.namedtuple("_TNil", ()), _coconut.union_variant):  #21 (line in Coconut source)
    __slots__ = ()  #21 (line in Coconut source)
    _coconut_is_data = True  #21 (line in Coconut source)
    __match_args__ = ()  #21 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #21 (line in Coconut source)
    def __eq__(self, other):  #21 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #21 (line in Coconut source)
    def __hash__(self):  #21 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #21 (line in Coconut source)
    if not TYPE_CHECKING:  #21 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #21 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #21 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #21 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #21 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #21 (line in Coconut source)

class _TCons(_coconut_union__TList, _coconut.typing.NamedTuple("_TCons", [("head", 'T.Any'), ("tail", 'TVar')]), _coconut.union_variant):  #22 (line in Coconut source)
    __slots__ = ()  #22 (line in Coconut source)
    _coconut_is_data = True  #22 (line in Coconut source)
    __match_args__ = ('head', 'tail')  #22 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #22 (line in Coconut source)
    def __eq__(self, other):  #22 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #22 (line in Coconut source)
    def __hash__(self):  #22 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #22 (line in Coconut source)
    if not TYPE_CHECKING:  #22 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #22 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #22 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #22 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #22 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (head, tail,) = _coconut.data_field_getters(2)  #22 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #22 (line in Coconut source)



if TYPE_CHECKING:  #15 (line in Coconut source)
    _TList = _TNil | _TCons  #15 (line in Coconut source)
else:  #15 (line in Coconut source)
    _coconut_union__TList.__union_variants__ = (_TNil, _TCons)  #15 (line in Coconut source)
    _TList = _coconut_union__TList  #15 (line in Coconut source)

class TChan(_coconut.typing.NamedTuple("TChan", [("read", 'TVar'), ("write", 'TVar')])):  #25 (line in Coconut source)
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
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #25 (line in Coconut source)
    def __hash__(self):  #25 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #25 (line in Coconut source)
    if not TYPE_CHECKING:  #25 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #25 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #25 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #25 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (read, write,) = _coconut.data_field_getters(2)  #25 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #25 (line in Coconut source)

    def __repr__(self) -> str:  #32 (line in Coconut source)
        return "<TChan>"  #32 (line in Coconut source)


#: newTChan :: STM (TChan a)

newTChan: STM = (bind)(newTVar(_TNil()), (lambda hole: (bind)(newTVar(hole), (lambda read: (fmap)(_coconut_partial(TChan, read), newTVar(hole))))))  #36 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #36 (line in Coconut source)

@_coconut_tco  #38 (line in Coconut source)
def _new_tchan(hole: TVar) -> TChan:  #38 (line in Coconut source)
    return _coconut_tail_call_of(TChan)(TVar(hole), TVar(hole))  #38 (line in Coconut source)


#: newTChanIO :: IO (TChan a)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_new_tchan)  #38 (line in Coconut source)


newTChanIO: IO = IO(lambda: _new_tchan(TVar(_TNil())))  #42 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #42 (line in Coconut source)

#: the read end of a broadcast channel, which can't be read
_broadcast_read = TVar(_TNil())  #45 (line in Coconut source)

#: newBroadcastTChan :: STM (TChan a)
#: -- a write-only channel, whose items only its duplicates (dupTChan) see
newBroadcastTChan: STM = (bind)(newTVar(_TNil()), (lambda hole: (bind)(newTVar(_broadcast_read), (lambda read: (fmap)(_coconut_partial(TChan, read), newTVar(hole))))))  #49 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #49 (line in Coconut source)

#: newBroadcastTChanIO :: IO (TChan a)
newBroadcastTChanIO: IO = IO(lambda: TChan(TVar(_broadcast_read), TVar(TVar(_TNil()))))  #54 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #54 (line in Coconut source)


@_coconut_tco  #57 (line in Coconut source)
def writeTChan(chan: TChan, value: T.Any) -> STM:  #57 (line in Coconut source)
    """
    writeTChan :: TChan a -> a -> STM ()
    """  #60 (line in Coconut source)
    return _coconut_tail_call_of((bind))(readTVar(chan.write), (lambda hole: (bind)(newTVar(_TNil()), (lambda new_hole: (seqM)(writeTVar(hole, _TCons(value, new_hole)), writeTVar(chan.write, new_hole))))))  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeTChan)  #57 (line in Coconut source)


@_coconut_tco  #66 (line in Coconut source)
def _head(chan: TChan) -> STM:  #66 (line in Coconut source)
    """The node at chan's read end."""  #67 (line in Coconut source)
    return _coconut_tail_call_of((bind))(readTVar(chan.read), (lambda node: error("reading from a TChan created by newBroadcastTChan; use dupTChan first") if node is _broadcast_read else readTVar(node)))  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_head)  #66 (line in Coconut source)


if TYPE_CHECKING:  #75 (line in Coconut source)
    @_coconut_tco  #75 (line in Coconut source)
    def _take(chan: TChan, node: _TList, wrap: _coconut.typing.Callable[[T.Any], T.Any], otherwise: STM) -> STM:  #75 (line in Coconut source)
        """Advances chan past its next item, giving wrap(item), or gives otherwise if chan is empty."""  #75 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #75 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(chan: TChan, node: _TList, wrap: _coconut.typing.Callable[[T.Any], T.Any], otherwise: STM) -> None:  #75 (line in Coconut source)
        if _coconut.isinstance(node, _TCons):  #75 (line in Coconut source)
            pass  #75 (line in Coconut source)
        elif _coconut.isinstance(node, _TNil):  #75 (line in Coconut source)
            pass  #75 (line in Coconut source)
        else:  #75 (line in Coconut source)
            _coconut.match_must_be_total(node)  #75 (line in Coconut source)

else:  #75 (line in Coconut source)
    @_coconut_tco  #75 (line in Coconut source)
    @_coconut_mark_as_match  #76 (line in Coconut source)
    def _take(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #75 (line in Coconut source)
        """Advances chan past its next item, giving wrap(item), or gives otherwise if chan is empty."""  #75 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #75 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #75 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #75 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #75 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #75 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #75 (line in Coconut source)
        if not _coconut_match_check_0:  #78 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #78 (line in Coconut source)
            _coconut_match_set_name_chan = _coconut_sentinel  #78 (line in Coconut source)
            _coconut_match_set_name_wrap = _coconut_sentinel  #78 (line in Coconut source)
            if TYPE_CHECKING:  #78 (line in Coconut source)
                chan = _coconut_sentinel  #78 (line in Coconut source)
                wrap = _coconut_sentinel  #78 (line in Coconut source)
                x = _coconut_sentinel  #78 (line in Coconut source)
                rest = _coconut_sentinel  #78 (line in Coconut source)
            if (_coconut_match_args_len == 4) and ("chan" not in _coconut_match_kwargs) and ("wrap" not in _coconut_match_kwargs):  #78 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("chan")  #78 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1]  #78 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("wrap")  #78 (line in Coconut source)
                _coconut_match_set_name_chan = _coconut_match_temp_0  #78 (line in Coconut source)
                _coconut_match_temp_3 = _TCons  #78 (line in Coconut source)
                _coconut_match_set_name_wrap = _coconut_match_temp_2  #78 (line in Coconut source)
                if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_1, _coconut_match_temp_3)):  #78 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut.getattr(_coconut_match_temp_3, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_3)  #78 (line in Coconut source)
                    if not _coconut_match_kwargs:  #78 (line in Coconut source)
                        _coconut_match_check_0 = True  #78 (line in Coconut source)
            if _coconut_match_check_0:  #78 (line in Coconut source)
                _coconut_match_check_0 = False  #78 (line in Coconut source)
                if not _coconut_match_check_0:  #78 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #78 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_sentinel  #78 (line in Coconut source)
                    if _coconut_match_temp_4:  #78 (line in Coconut source)
                        if TYPE_CHECKING:  #78 (line in Coconut source)
                            assert _coconut.isinstance(_coconut_match_temp_1, _TCons)  #78 (line in Coconut source)
                            _coconut_match_temp_5 = _coconut_match_temp_1  #78 (line in Coconut source)
                        else:  #78 (line in Coconut source)
                            _coconut_match_temp_5 = _coconut_tuple_getitem(_coconut_match_temp_1, _coconut_all_fields)  #78 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_5) >= 2:  #78 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_5[0]  #78 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_5[1]  #78 (line in Coconut source)
                            _coconut_match_temp_6 = (_coconut.len(_coconut_match_temp_5) <= 2 if _coconut.len(_coconut.getattr(_coconut_match_temp_1, "__match_args__")) <= 2 else _coconut.len(_coconut_match_temp_5) <= _coconut.len(_coconut.getattr(_coconut_match_temp_1, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_1, "_coconut_data_defaults", {}) and _coconut_match_temp_5[i] == _coconut.getattr(_coconut_match_temp_1, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_match_temp_1, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_1, "__match_args__") else _coconut.len(_coconut_match_temp_5) == 2  #78 (line in Coconut source)
                            if _coconut_match_temp_6:  #78 (line in Coconut source)
                                _coconut_match_check_0 = True  #78 (line in Coconut source)
                    if _coconut_match_check_0:  #78 (line in Coconut source)
                        if _coconut_match_set_name_x is not _coconut_sentinel:  #78 (line in Coconut source)
                            x = _coconut_match_set_name_x  #78 (line in Coconut source)
                        if _coconut_match_set_name_rest is not _coconut_sentinel:  #78 (line in Coconut source)
                            rest = _coconut_match_set_name_rest  #78 (line in Coconut source)

                if not _coconut_match_check_0 and not TYPE_CHECKING:  #78 (line in Coconut source)
                    if not _coconut_match_temp_4:  #78 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_self_match(_TCons, _coconut_match_temp_1)  # type: _coconut.bool  #78 (line in Coconut source)
                        _coconut_match_check_0 = True  #78 (line in Coconut source)
                    if _coconut_match_check_0:  #78 (line in Coconut source)
                        _coconut_match_check_0 = False  #78 (line in Coconut source)
                        if not _coconut_match_check_0 and not TYPE_CHECKING:  #78 (line in Coconut source)
                            if _coconut_match_temp_7:  #78 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_TCons' only supports 1)")  #78 (line in Coconut source)
                                _coconut_match_check_0 = True  #78 (line in Coconut source)

                        if not _coconut_match_check_0:  #78 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_sentinel  #78 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_sentinel  #78 (line in Coconut source)
                            if not _coconut_match_temp_7:  #78 (line in Coconut source)
                                _coconut_match_temp_8 = _coconut.getattr(_TCons, '__match_args__', ())  # type: _coconut.typing.Any  #78 (line in Coconut source)
                                if not _coconut.isinstance(_coconut_match_temp_8, _coconut.tuple):  #78 (line in Coconut source)
                                    raise _coconut.TypeError("_TCons.__match_args__ must be a tuple")  #78 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_8) < 2:  #78 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_TCons' only supports %s)" % (_coconut.len(_coconut_match_temp_8),))  #78 (line in Coconut source)
                                _coconut_match_temp_9 = _coconut.getattr(_coconut_match_temp_1, _coconut_match_temp_8[0], _coconut_sentinel)  #78 (line in Coconut source)
                                _coconut_match_temp_10 = _coconut.getattr(_coconut_match_temp_1, _coconut_match_temp_8[1], _coconut_sentinel)  #78 (line in Coconut source)
                                if (_coconut_match_temp_9 is not _coconut_sentinel) and (_coconut_match_temp_10 is not _coconut_sentinel):  #78 (line in Coconut source)
                                    _coconut_match_set_name_x = _coconut_match_temp_9  #78 (line in Coconut source)
                                    _coconut_match_set_name_rest = _coconut_match_temp_10  #78 (line in Coconut source)
                                    _coconut_match_check_0 = True  #78 (line in Coconut source)
                            if _coconut_match_check_0:  #78 (line in Coconut source)
                                if _coconut_match_set_name_x is not _coconut_sentinel:  #78 (line in Coconut source)
                                    x = _coconut_match_set_name_x  #78 (line in Coconut source)
                                if _coconut_match_set_name_rest is not _coconut_sentinel:  #78 (line in Coconut source)
                                    rest = _coconut_match_set_name_rest  #78 (line in Coconut source)




            if _coconut_match_check_0:  #78 (line in Coconut source)
                if _coconut_match_set_name_chan is not _coconut_sentinel:  #78 (line in Coconut source)
                    chan = _coconut_match_set_name_chan  #78 (line in Coconut source)
                if _coconut_match_set_name_wrap is not _coconut_sentinel:  #78 (line in Coconut source)
                    wrap = _coconut_match_set_name_wrap  #78 (line in Coconut source)

            if _coconut_match_check_0:  #78 (line in Coconut source)

                    return _coconut_tail_call_of((seqM))(writeTVar(chan.read, rest), STM.__pure__(wrap(x)))  #78 (line in Coconut source)

        if not _coconut_match_check_0:  #79 (line in Coconut source)
            if TYPE_CHECKING or ((3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("otherwise" in _coconut_match_kwargs_store))) and (_coconut.isinstance(_coconut_match_args[1], _TNil)):  #79 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #79 (line in Coconut source)
                _coconut_match_set_name_otherwise = _coconut_sentinel  #79 (line in Coconut source)
                if TYPE_CHECKING:  #79 (line in Coconut source)
                    otherwise = _coconut_sentinel  #79 (line in Coconut source)
                if (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("otherwise" in _coconut_match_kwargs)):  #79 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[1]  #79 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("otherwise")  #79 (line in Coconut source)
                    _coconut_match_temp_13 = _TNil  #79 (line in Coconut source)
                    _coconut_match_set_name_otherwise = _coconut_match_temp_12  #79 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_11, _coconut_match_temp_13)):  #79 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut.getattr(_coconut_match_temp_13, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_13)  #79 (line in Coconut source)
                        if not _coconut_match_kwargs:  #79 (line in Coconut source)
                            _coconut_match_check_0 = True  #79 (line in Coconut source)
                if _coconut_match_check_0:  #79 (line in Coconut source)
                    _coconut_match_check_0 = False  #79 (line in Coconut source)
                    if not _coconut_match_check_0:  #79 (line in Coconut source)
                        if _coconut_match_temp_14:  #79 (line in Coconut source)
                            if TYPE_CHECKING:  #79 (line in Coconut source)
                                assert _coconut.isinstance(_coconut_match_temp_11, _TNil)  #79 (line in Coconut source)
                            _coconut_match_temp_15 = (_coconut_tuple_len(_coconut_match_temp_11) <= 0 if _coconut.len(_coconut.getattr(_coconut_match_temp_11, "__match_args__")) <= 0 else _coconut_tuple_len(_coconut_match_temp_11) <= _coconut.len(_coconut.getattr(_coconut_match_temp_11, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_11, "_coconut_data_defaults", {}) and _coconut_tuple_getitem(_coconut_match_temp_11, i) == _coconut.getattr(_coconut_match_temp_11, "_coconut_data_defaults", {})[i] for i in _coconut.range(0, _coconut.len(_coconut.getattr(_coconut_match_temp_11, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_11, "__match_args__") else _coconut_tuple_len(_coconut_match_temp_11) == 0  #79 (line in Coconut source)
                            if _coconut_match_temp_15:  #79 (line in Coconut source)
                                _coconut_match_check_0 = True  #79 (line in Coconut source)

                    if not _coconut_match_check_0 and not TYPE_CHECKING:  #79 (line in Coconut source)
                        if not _coconut_match_temp_14:  #79 (line in Coconut source)
                            _coconut_match_temp_16 = _coconut_self_match(_TNil, _coconut_match_temp_11)  # type: _coconut.bool  #79 (line in Coconut source)
                            _coconut_match_check_0 = True  #79 (line in Coconut source)
                        if _coconut_match_check_0:  #79 (line in Coconut source)
                            _coconut_match_check_0 = False  #79 (line in Coconut source)
                            if not _coconut_match_check_0 and not TYPE_CHECKING:  #79 (line in Coconut source)
                                if _coconut_match_temp_16:  #79 (line in Coconut source)
                                    _coconut_match_check_0 = True  #79 (line in Coconut source)

                            if not _coconut_match_check_0:  #79 (line in Coconut source)
                                if not _coconut_match_temp_16:  #79 (line in Coconut source)
                                    _coconut_match_temp_17 = _coconut.getattr(_TNil, '__match_args__', ())  # type: _coconut.typing.Any  #79 (line in Coconut source)
                                    if not _coconut.isinstance(_coconut_match_temp_17, _coconut.tuple):  #79 (line in Coconut source)
                                        raise _coconut.TypeError("_TNil.__match_args__ must be a tuple")  #79 (line in Coconut source)
                                    if _coconut.len(_coconut_match_temp_17) < 0:  #79 (line in Coconut source)
                                        raise _coconut.TypeError("too many positional args in class match (pattern requires 0; '_TNil' only supports %s)" % (_coconut.len(_coconut_match_temp_17),))  #79 (line in Coconut source)
                                    _coconut_match_check_0 = True  #79 (line in Coconut source)




                if _coconut_match_check_0:  #79 (line in Coconut source)
                    if _coconut_match_set_name_otherwise is not _coconut_sentinel:  #79 (line in Coconut source)
                        otherwise = _coconut_match_set_name_otherwise  #79 (line in Coconut source)

            if _coconut_match_check_0:  #79 (line in Coconut source)

                    return otherwise  #79 (line in Coconut source)



        if _coconut_match_check_0 is False:  #75 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _take:', _coconut_match_args)  #75 (line in Coconut source)




@_coconut_tco  #82 (line in Coconut source)
def readTChan(chan: TChan) -> STM:  #82 (line in Coconut source)
    """
    readTChan :: TChan a -> STM a
    -- retries while chan is empty
    """  #86 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_head(chan), _coconut_complex_partial(_take, {0: chan, 2: ident, 3: retry}, 4, ()))  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readTChan)  #82 (line in Coconut source)


@_coconut_tco  #90 (line in Coconut source)
def tryReadTChan(chan: TChan) -> STM:  #90 (line in Coconut source)
    """
    tryReadTChan :: TChan a -> STM (Maybe a)
    """  #93 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_head(chan), _coconut_complex_partial(_take, {0: chan, 2: Just, 3: STM.__pure__(nothing)}, 4, ()))  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryReadTChan)  #90 (line in Coconut source)


if TYPE_CHECKING:  #97 (line in Coconut source)
    @_coconut_tco  #97 (line in Coconut source)
    def _peek(node: _TList, wrap: _coconut.typing.Callable[[T.Any], T.Any], otherwise: STM) -> STM:  #97 (line in Coconut source)
        """The next item in a channel whose read end is node, as wrap(item), or otherwise if it's empty."""  #97 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #97 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_1(node: _TList, wrap: _coconut.typing.Callable[[T.Any], T.Any], otherwise: STM) -> None:  #97 (line in Coconut source)
        if _coconut.isinstance(node, _TCons):  #97 (line in Coconut source)
            pass  #97 (line in Coconut source)
        elif _coconut.isinstance(node, _TNil):  #97 (line in Coconut source)
            pass  #97 (line in Coconut source)
        else:  #97 (line in Coconut source)
            _coconut.match_must_be_total(node)  #97 (line in Coconut source)

else:  #97 (line in Coconut source)
    @_coconut_tco  #97 (line in Coconut source)
    @_coconut_mark_as_match  #98 (line in Coconut source)
    def _peek(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #97 (line in Coconut source)
        """The next item in a channel whose read end is node, as wrap(item), or otherwise if it's empty."""  #97 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #97 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #97 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #97 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #97 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #97 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #97 (line in Coconut source)
        if not _coconut_match_check_1:  #100 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #100 (line in Coconut source)
            _coconut_match_set_name_wrap = _coconut_sentinel  #100 (line in Coconut source)
            if TYPE_CHECKING:  #100 (line in Coconut source)
                wrap = _coconut_sentinel  #100 (line in Coconut source)
                x = _coconut_sentinel  #100 (line in Coconut source)
            if (_coconut_match_args_len == 3) and ("wrap" not in _coconut_match_kwargs):  #100 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #100 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("wrap")  #100 (line in Coconut source)
                _coconut_match_temp_20 = _TCons  #100 (line in Coconut source)
                _coconut_match_set_name_wrap = _coconut_match_temp_19  #100 (line in Coconut source)
                if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_18, _coconut_match_temp_20)):  #100 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut.getattr(_coconut_match_temp_20, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_20)  #100 (line in Coconut source)
                    if not _coconut_match_kwargs:  #100 (line in Coconut source)
                        _coconut_match_check_1 = True  #100 (line in Coconut source)
            if _coconut_match_check_1:  #100 (line in Coconut source)
                _coconut_match_check_1 = False  #100 (line in Coconut source)
                if not _coconut_match_check_1:  #100 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #100 (line in Coconut source)
                    if _coconut_match_temp_21:  #100 (line in Coconut source)
                        if TYPE_CHECKING:  #100 (line in Coconut source)
                            assert _coconut.isinstance(_coconut_match_temp_18, _TCons)  #100 (line in Coconut source)
                            _coconut_match_temp_22 = _coconut_match_temp_18  #100 (line in Coconut source)
                        else:  #100 (line in Coconut source)
                            _coconut_match_temp_22 = _coconut_tuple_getitem(_coconut_match_temp_18, _coconut_all_fields)  #100 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_22) >= 2:  #100 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_22[0]  #100 (line in Coconut source)
                            _coconut_match_temp_23 = (_coconut.len(_coconut_match_temp_22) <= 2 if _coconut.len(_coconut.getattr(_coconut_match_temp_18, "__match_args__")) <= 2 else _coconut.len(_coconut_match_temp_22) <= _coconut.len(_coconut.getattr(_coconut_match_temp_18, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_18, "_coconut_data_defaults", {}) and _coconut_match_temp_22[i] == _coconut.getattr(_coconut_match_temp_18, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_match_temp_18, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_18, "__match_args__") else _coconut.len(_coconut_match_temp_22) == 2  #100 (line in Coconut source)
                            if _coconut_match_temp_23:  #100 (line in Coconut source)
                                _coconut_match_check_1 = True  #100 (line in Coconut source)
                    if _coconut_match_check_1:  #100 (line in Coconut source)
                        if _coconut_match_set_name_x is not _coconut_sentinel:  #100 (line in Coconut source)
                            x = _coconut_match_set_name_x  #100 (line in Coconut source)

                if not _coconut_match_check_1 and not TYPE_CHECKING:  #100 (line in Coconut source)
                    if not _coconut_match_temp_21:  #100 (line in Coconut source)
                        _coconut_match_temp_24 = _coconut_self_match(_TCons, _coconut_match_temp_18)  # type: _coconut.bool  #100 (line in Coconut source)
                        _coconut_match_check_1 = True  #100 (line in Coconut source)
                    if _coconut_match_check_1:  #100 (line in Coconut source)
                        _coconut_match_check_1 = False  #100 (line in Coconut source)
                        if not _coconut_match_check_1 and not TYPE_CHECKING:  #100 (line in Coconut source)
                            if _coconut_match_temp_24:  #100 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_TCons' only supports 1)")  #100 (line in Coconut source)
                                _coconut_match_check_1 = True  #100 (line in Coconut source)

                        if not _coconut_match_check_1:  #100 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_sentinel  #100 (line in Coconut source)
                            if not _coconut_match_temp_24:  #100 (line in Coconut source)
                                _coconut_match_temp_25 = _coconut.getattr(_TCons, '__match_args__', ())  # type: _coconut.typing.Any  #100 (line in Coconut source)
                                if not _coconut.isinstance(_coconut_match_temp_25, _coconut.tuple):  #100 (line in Coconut source)
                                    raise _coconut.TypeError("_TCons.__match_args__ must be a tuple")  #100 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_25) < 2:  #100 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_TCons' only supports %s)" % (_coconut.len(_coconut_match_temp_25),))  #100 (line in Coconut source)
                                _coconut_match_temp_26 = _coconut.getattr(_coconut_match_temp_18, _coconut_match_temp_25[0], _coconut_sentinel)  #100 (line in Coconut source)
                                _coconut_match_temp_27 = _coconut.getattr(_coconut_match_temp_18, _coconut_match_temp_25[1], _coconut_sentinel)  #100 (line in Coconut source)
                                if (_coconut_match_temp_26 is not _coconut_sentinel) and (_coconut_match_temp_27 is not _coconut_sentinel):  #100 (line in Coconut source)
                                    _coconut_match_set_name_x = _coconut_match_temp_26  #100 (line in Coconut source)
                                    _coconut_match_check_1 = True  #100 (line in Coconut source)
                            if _coconut_match_check_1:  #100 (line in Coconut source)
                                if _coconut_match_set_name_x is not _coconut_sentinel:  #100 (line in Coconut source)
                                    x = _coconut_match_set_name_x  #100 (line in Coconut source)




            if _coconut_match_check_1:  #100 (line in Coconut source)
                if _coconut_match_set_name_wrap is not _coconut_sentinel:  #100 (line in Coconut source)
                    wrap = _coconut_match_set_name_wrap  #100 (line in Coconut source)

            if _coconut_match_check_1:  #100 (line in Coconut source)

                    return _coconut_tail_call_of(STM.__pure__)(wrap(x))  #100 (line in Coconut source)

        if not _coconut_match_check_1:  #101 (line in Coconut source)
            if TYPE_CHECKING or ((2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("otherwise" in _coconut_match_kwargs_store))) and (_coconut.isinstance(_coconut_match_args[0], _TNil)):  #101 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #101 (line in Coconut source)
                _coconut_match_set_name_otherwise = _coconut_sentinel  #101 (line in Coconut source)
                if TYPE_CHECKING:  #101 (line in Coconut source)
                    otherwise = _coconut_sentinel  #101 (line in Coconut source)
                if (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("otherwise" in _coconut_match_kwargs)):  #101 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_args[0]  #101 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("otherwise")  #101 (line in Coconut source)
                    _coconut_match_temp_30 = _TNil  #101 (line in Coconut source)
                    _coconut_match_set_name_otherwise = _coconut_match_temp_29  #101 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_28, _coconut_match_temp_30)):  #101 (line in Coconut source)
                        _coconut_match_temp_31 = _coconut.getattr(_coconut_match_temp_30, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_30, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_30)  #101 (line in Coconut source)
                        if not _coconut_match_kwargs:  #101 (line in Coconut source)
                            _coconut_match_check_1 = True  #101 (line in Coconut source)
                if _coconut_match_check_1:  #101 (line in Coconut source)
                    _coconut_match_check_1 = False  #101 (line in Coconut source)
                    if not _coconut_match_check_1:  #101 (line in Coconut source)
                        if _coconut_match_temp_31:  #101 (line in Coconut source)
                            if TYPE_CHECKING:  #101 (line in Coconut source)
                                assert _coconut.isinstance(_coconut_match_temp_28, _TNil)  #101 (line in Coconut source)
                            _coconut_match_temp_32 = (_coconut_tuple_len(_coconut_match_temp_28) <= 0 if _coconut.len(_coconut.getattr(_coconut_match_temp_28, "__match_args__")) <= 0 else _coconut_tuple_len(_coconut_match_temp_28) <= _coconut.len(_coconut.getattr(_coconut_match_temp_28, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_28, "_coconut_data_defaults", {}) and _coconut_tuple_getitem(_coconut_match_temp_28, i) == _coconut.getattr(_coconut_match_temp_28, "_coconut_data_defaults", {})[i] for i in _coconut.range(0, _coconut.len(_coconut.getattr(_coconut_match_temp_28, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_28, "__match_args__") else _coconut_tuple_len(_coconut_match_temp_28) == 0  #101 (line in Coconut source)
                            if _coconut_match_temp_32:  #101 (line in Coconut source)
                                _coconut_match_check_1 = True  #101 (line in Coconut source)

                    if not _coconut_match_check_1 and not TYPE_CHECKING:  #101 (line in Coconut source)
                        if not _coconut_match_temp_31:  #101 (line in Coconut source)
                            _coconut_match_temp_33 = _coconut_self_match(_TNil, _coconut_match_temp_28)  # type: _coconut.bool  #101 (line in Coconut source)
                            _coconut_match_check_1 = True  #101 (line in Coconut source)
                        if _coconut_match_check_1:  #101 (line in Coconut source)
                            _coconut_match_check_1 = False  #101 (line in Coconut source)
                            if not _coconut_match_check_1 and not TYPE_CHECKING:  #101 (line in Coconut source)
                                if _coconut_match_temp_33:  #101 (line in Coconut source)
                                    _coconut_match_check_1 = True  #101 (line in Coconut source)

                            if not _coconut_match_check_1:  #101 (line in Coconut source)
                                if not _coconut_match_temp_33:  #101 (line in Coconut source)
                                    _coconut_match_temp_34 = _coconut.getattr(_TNil, '__match_args__', ())  # type: _coconut.typing.Any  #101 (line in Coconut source)
                                    if not _coconut.isinstance(_coconut_match_temp_34, _coconut.tuple):  #101 (line in Coconut source)
                                        raise _coconut.TypeError("_TNil.__match_args__ must be a tuple")  #101 (line in Coconut source)
                                    if _coconut.len(_coconut_match_temp_34) < 0:  #101 (line in Coconut source)
                                        raise _coconut.TypeError("too many positional args in class match (pattern requires 0; '_TNil' only supports %s)" % (_coconut.len(_coconut_match_temp_34),))  #101 (line in Coconut source)
                                    _coconut_match_check_1 = True  #101 (line in Coconut source)




                if _coconut_match_check_1:  #101 (line in Coconut source)
                    if _coconut_match_set_name_otherwise is not _coconut_sentinel:  #101 (line in Coconut source)
                        otherwise = _coconut_match_set_name_otherwise  #101 (line in Coconut source)

            if _coconut_match_check_1:  #101 (line in Coconut source)

                    return otherwise  #101 (line in Coconut source)



        if _coconut_match_check_1 is False:  #97 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _peek:', _coconut_match_args)  #97 (line in Coconut source)




@_coconut_tco  #104 (line in Coconut source)
def peekTChan(chan: TChan) -> STM:  #104 (line in Coconut source)
    """
    peekTChan :: TChan a -> STM a
    -- the next item, without removing it; retries while chan is empty
    """  #108 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_head(chan), _coconut_complex_partial(_peek, {1: ident, 2: retry}, 3, ()))  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(peekTChan)  #104 (line in Coconut source)


@_coconut_tco  #112 (line in Coconut source)
def tryPeekTChan(chan: TChan) -> STM:  #112 (line in Coconut source)
    """
    tryPeekTChan :: TChan a -> STM (Maybe a)
    """  #115 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_head(chan), _coconut_complex_partial(_peek, {1: Just, 2: STM.__pure__(nothing)}, 3, ()))  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryPeekTChan)  #112 (line in Coconut source)


def dupTChan(chan: TChan) -> STM:  #119 (line in Coconut source)
    """
    dupTChan :: TChan a -> STM (TChan a)
    -- a new, empty channel that gets every item written to chan from now on
    --  (as chan does)
    """  #124 (line in Coconut source)
    return (fmap)(_coconut_complex_partial(TChan, {1: chan.write}, 2, ()), (bind)(readTVar(chan.write), newTVar))  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dupTChan)  #119 (line in Coconut source)


def cloneTChan(chan: TChan) -> STM:  #128 (line in Coconut source)
    """
    cloneTChan :: TChan a -> STM (TChan a)
    -- like dupTChan, but the new channel starts with chan's unread items
    """  #132 (line in Coconut source)
    return (fmap)(_coconut_complex_partial(TChan, {1: chan.write}, 2, ()), (bind)(readTVar(chan.read), newTVar))  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cloneTChan)  #128 (line in Coconut source)


@_coconut_tco  #136 (line in Coconut source)
def unGetTChan(chan: TChan, value: T.Any) -> STM:  #136 (line in Coconut source)
    """
    unGetTChan :: TChan a -> a -> STM ()
    -- puts value back at the read end of chan
    """  #140 (line in Coconut source)
    return _coconut_tail_call_of((bind))((bind)(readTVar(chan.read), (lambda node: newTVar(_TCons(value, node)))), _coconut_partial(writeTVar, chan.read))  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unGetTChan)  #136 (line in Coconut source)


def isEmptyTChan(chan: TChan) -> STM:  #144 (line in Coconut source)
    """
    isEmptyTChan :: TChan a -> STM Bool
    """  #147 (line in Coconut source)
    return (fmap)(_coconut_complex_partial(isinstance, {1: _TNil}, 2, ()), _head(chan))  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isEmptyTChan)  #144 (line in Coconut source)


__all__ = ["TChan", "newTChan", "newTChanIO", "newBroadcastTChan", "newBroadcastTChanIO", "writeTChan", "readTChan", "tryReadTChan", "peekTChan", "tryPeekTChan", "dupTChan", "cloneTChan", "unGetTChan", "isEmptyTChan"]  #151 (line in Coconut source)
