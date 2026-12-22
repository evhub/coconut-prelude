#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc6bc6c04

# Compiled with Coconut version 3.4.0-post_dev6
# This file was compiled from ../../prelude-source/tests/test_free_split.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Control.Monad.Free and Data.List.Split."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev6', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #3 (line in Coconut source)
    import typing as T  #3 (line in Coconut source)
else:  #3 (line in Coconut source)
    try:  #3 (line in Coconut source)
        T = _coconut.typing  #3 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #3 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #3 (line in Coconut source)

from prelude.base.classes import fmap  #5 (line in Coconut source)
from prelude.base.classes import pure  #5 (line in Coconut source)
from prelude.base.classes import bind  #5 (line in Coconut source)
from prelude.base.types import Right  #6 (line in Coconut source)
from prelude.base.types import Left  #6 (line in Coconut source)
from prelude.base.io import IO  #7 (line in Coconut source)
from prelude.base.io import unIO  #7 (line in Coconut source)
from prelude.base.show import show  #8 (line in Coconut source)
from prelude.base.foldable import forM_  #9 (line in Coconut source)
from prelude.base.do_notation import do  #10 (line in Coconut source)
from prelude.Control.Monad.State import State  #11 (line in Coconut source)
from prelude.Control.Monad.State import runState  #11 (line in Coconut source)
import prelude.Control.Monad.Writer as W  #12 (line in Coconut source)
from prelude.Control.Monad.Free import Free  #13 (line in Coconut source)
from prelude.Control.Monad.Free import Pure  #13 (line in Coconut source)
from prelude.Control.Monad.Free import liftF  #13 (line in Coconut source)
from prelude.Control.Monad.Free import resume  #13 (line in Coconut source)
from prelude.Control.Monad.Free import foldFree  #13 (line in Coconut source)
from prelude.Control.Monad.Free import iterM  #13 (line in Coconut source)
from prelude.Control.Monad.Free import iter  #13 (line in Coconut source)
from prelude.Control.Monad.Free import retract  #13 (line in Coconut source)
from prelude.Control.Monad.Free import hoistFree  #13 (line in Coconut source)
from prelude.Data.List.Split import split  #24 (line in Coconut source)
from prelude.Data.List.Split import oneOf  #24 (line in Coconut source)
from prelude.Data.List.Split import onSublist  #24 (line in Coconut source)
from prelude.Data.List.Split import whenElt  #24 (line in Coconut source)
from prelude.Data.List.Split import dropDelims  #24 (line in Coconut source)
from prelude.Data.List.Split import keepDelimsL  #24 (line in Coconut source)
from prelude.Data.List.Split import keepDelimsR  #24 (line in Coconut source)
from prelude.Data.List.Split import condense  #24 (line in Coconut source)
from prelude.Data.List.Split import dropInitBlank  #24 (line in Coconut source)
from prelude.Data.List.Split import dropFinalBlank  #24 (line in Coconut source)
from prelude.Data.List.Split import dropInnerBlanks  #24 (line in Coconut source)
from prelude.Data.List.Split import dropBlanks  #24 (line in Coconut source)
from prelude.Data.List.Split import startsWith  #24 (line in Coconut source)
from prelude.Data.List.Split import endsWith  #24 (line in Coconut source)
from prelude.Data.List.Split import splitOn  #24 (line in Coconut source)
from prelude.Data.List.Split import splitOneOf  #24 (line in Coconut source)
from prelude.Data.List.Split import splitWhen  #24 (line in Coconut source)
from prelude.Data.List.Split import endBy  #24 (line in Coconut source)
from prelude.Data.List.Split import endByOneOf  #24 (line in Coconut source)
from prelude.Data.List.Split import wordsBy  #24 (line in Coconut source)
from prelude.Data.List.Split import linesBy  #24 (line in Coconut source)
from prelude.Data.List.Split import chunksOf  #24 (line in Coconut source)
from prelude.Data.List.Split import splitPlaces  #24 (line in Coconut source)
from prelude.Data.List.Split import splitPlacesBlanks  #24 (line in Coconut source)
from prelude.Data.List.Split import divvy  #24 (line in Coconut source)


# A small teletype language


class Say(_coconut.typing.NamedTuple("Say", [("msg", 'str'), ("next", 'T.Any')])):  #56 (line in Coconut source)
    __slots__ = ()  #56 (line in Coconut source)
    _coconut_is_data = True  #56 (line in Coconut source)
    __match_args__ = ('msg', 'next')  #56 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #56 (line in Coconut source)
    def __eq__(self, other):  #56 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #56 (line in Coconut source)
    def __hash__(self):  #56 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #56 (line in Coconut source)
    if not TYPE_CHECKING:  #56 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #56 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #56 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #56 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #56 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (msg, next,) = _coconut.data_field_getters(2)  #56 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #56 (line in Coconut source)

    @_coconut_tco  #57 (line in Coconut source)
    def __fmap__(self, func: T.Any) -> Say:  #57 (line in Coconut source)
        return _coconut_tail_call_of(Say)(self.msg, func(self.next))  #57 (line in Coconut source)



class Ask(_coconut.typing.NamedTuple("Ask", [("cont", 'T.Any')])):  #60 (line in Coconut source)
    __slots__ = ()  #60 (line in Coconut source)
    _coconut_is_data = True  #60 (line in Coconut source)
    __match_args__ = ('cont',)  #60 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #60 (line in Coconut source)
    def __eq__(self, other):  #60 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #60 (line in Coconut source)
    def __hash__(self):  #60 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #60 (line in Coconut source)
    if not TYPE_CHECKING:  #60 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #60 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #60 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #60 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #60 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (cont,) = _coconut.data_field_getters(1)  #60 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #60 (line in Coconut source)

    @_coconut_tco  #61 (line in Coconut source)
    def __fmap__(self, func: T.Any) -> Ask:  #61 (line in Coconut source)
        return _coconut_tail_call_of(Ask)(_coconut_base_compose(self.cont, (func, 0, False)))  #61 (line in Coconut source)



@_coconut_tco  #64 (line in Coconut source)
def say(msg: str) -> T.Any:  #64 (line in Coconut source)
    return _coconut_tail_call_of(liftF)(Say(msg, ()))  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(say)  #64 (line in Coconut source)


ask: T.Any = liftF(Ask(ident))  #67 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #67 (line in Coconut source)


@do  #70 (line in Coconut source)
def greeter() -> T.Any:  #71 (line in Coconut source)
    name = yield ask  #72 (line in Coconut source)
    yield say("hello " + name)  #73 (line in Coconut source)
    other = yield ask  #74 (line in Coconut source)
    yield say("bye " + other)  #75 (line in Coconut source)
    return len(name)  #76 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(greeter)  #70 (line in Coconut source)


@_coconut_tco  #79 (line in Coconut source)
def to_state(instr: T.Any) -> State:  #79 (line in Coconut source)
    """Run instructions against (inputs, outputs)."""  #80 (line in Coconut source)
    _coconut_case_match_to_0 = instr  #81 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #82 (line in Coconut source)
    if TYPE_CHECKING:  #82 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #82 (line in Coconut source)
        msg = _coconut_sentinel  #82 (line in Coconut source)
        nxt = _coconut_sentinel  #82 (line in Coconut source)
    _coconut_match_temp_0 = Say  #82 (line in Coconut source)
    if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, _coconut_match_temp_0)):  #82 (line in Coconut source)
        _coconut_match_temp_1 = _coconut.getattr(_coconut_match_temp_0, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_0)  #82 (line in Coconut source)
        _coconut_case_match_check_0 = True  #82 (line in Coconut source)
    if _coconut_case_match_check_0:  #82 (line in Coconut source)
        _coconut_case_match_check_0 = False  #82 (line in Coconut source)
        if not _coconut_case_match_check_0:  #82 (line in Coconut source)
            _coconut_match_set_name_msg = _coconut_sentinel  #82 (line in Coconut source)
            _coconut_match_set_name_nxt = _coconut_sentinel  #82 (line in Coconut source)
            if _coconut_match_temp_1:  #82 (line in Coconut source)
                if TYPE_CHECKING:  #82 (line in Coconut source)
                    assert _coconut.isinstance(_coconut_case_match_to_0, Say)  #82 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_case_match_to_0  #82 (line in Coconut source)
                else:  #82 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_tuple_getitem(_coconut_case_match_to_0, _coconut_all_fields)  #82 (line in Coconut source)
                if _coconut.len(_coconut_match_temp_2) >= 2:  #82 (line in Coconut source)
                    _coconut_match_set_name_msg = _coconut_match_temp_2[0]  #82 (line in Coconut source)
                    _coconut_match_set_name_nxt = _coconut_match_temp_2[1]  #82 (line in Coconut source)
                    _coconut_match_temp_3 = (_coconut.len(_coconut_match_temp_2) <= 2 if _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) <= 2 else _coconut.len(_coconut_match_temp_2) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {}) and _coconut_match_temp_2[i] == _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_0, "__match_args__") else _coconut.len(_coconut_match_temp_2) == 2  #82 (line in Coconut source)
                    if _coconut_match_temp_3:  #82 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #82 (line in Coconut source)
            if _coconut_case_match_check_0:  #82 (line in Coconut source)
                if _coconut_match_set_name_msg is not _coconut_sentinel:  #82 (line in Coconut source)
                    msg = _coconut_match_set_name_msg  #82 (line in Coconut source)
                if _coconut_match_set_name_nxt is not _coconut_sentinel:  #82 (line in Coconut source)
                    nxt = _coconut_match_set_name_nxt  #82 (line in Coconut source)

        if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #82 (line in Coconut source)
            if not _coconut_match_temp_1:  #82 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_self_match(Say, _coconut_case_match_to_0)  #82 (line in Coconut source)
                _coconut_case_match_check_0 = True  #82 (line in Coconut source)
            if _coconut_case_match_check_0:  #82 (line in Coconut source)
                _coconut_case_match_check_0 = False  #82 (line in Coconut source)
                if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #82 (line in Coconut source)
                    if _coconut_match_temp_4:  #82 (line in Coconut source)
                        raise _coconut.TypeError("too many positional args in class match (pattern requires 2; 'Say' only supports 1)")  #82 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #82 (line in Coconut source)

                if not _coconut_case_match_check_0:  #82 (line in Coconut source)
                    _coconut_match_set_name_msg = _coconut_sentinel  #82 (line in Coconut source)
                    _coconut_match_set_name_nxt = _coconut_sentinel  #82 (line in Coconut source)
                    if not _coconut_match_temp_4:  #82 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut.getattr(Say, '__match_args__', ())  # type: _coconut.typing.Any  #82 (line in Coconut source)
                        if _coconut_type(_coconut_match_temp_5) is not _coconut.tuple:  #82 (line in Coconut source)
                            raise _coconut.TypeError("Say.__match_args__ must be a tuple")  #82 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_5) < 2:  #82 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 2; 'Say' only supports %s)" % (_coconut.len(_coconut_match_temp_5),))  #82 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_5[0], _coconut_sentinel)  #82 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_5[1], _coconut_sentinel)  #82 (line in Coconut source)
                        if (_coconut_match_temp_6 is not _coconut_sentinel) and (_coconut_match_temp_7 is not _coconut_sentinel):  #82 (line in Coconut source)
                            _coconut_match_set_name_msg = _coconut_match_temp_6  #82 (line in Coconut source)
                            _coconut_match_set_name_nxt = _coconut_match_temp_7  #82 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #82 (line in Coconut source)
                    if _coconut_case_match_check_0:  #82 (line in Coconut source)
                        if _coconut_match_set_name_msg is not _coconut_sentinel:  #82 (line in Coconut source)
                            msg = _coconut_match_set_name_msg  #82 (line in Coconut source)
                        if _coconut_match_set_name_nxt is not _coconut_sentinel:  #82 (line in Coconut source)
                            nxt = _coconut_match_set_name_nxt  #82 (line in Coconut source)




    if _coconut_case_match_check_0 is True:  #82 (line in Coconut source)
        return _coconut_tail_call_of(State)(lambda s: (nxt, (s[0], s[1] + [msg,])))  #83 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #84 (line in Coconut source)
        if TYPE_CHECKING:  #84 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #84 (line in Coconut source)
            cont = _coconut_sentinel  #84 (line in Coconut source)
        _coconut_match_temp_8 = Ask  #84 (line in Coconut source)
        if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, _coconut_match_temp_8)):  #84 (line in Coconut source)
            _coconut_match_temp_9 = _coconut.getattr(_coconut_match_temp_8, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_8)  #84 (line in Coconut source)
            _coconut_case_match_check_0 = True  #84 (line in Coconut source)
        if _coconut_case_match_check_0:  #84 (line in Coconut source)
            _coconut_case_match_check_0 = False  #84 (line in Coconut source)
            if not _coconut_case_match_check_0:  #84 (line in Coconut source)
                _coconut_match_set_name_cont = _coconut_sentinel  #84 (line in Coconut source)
                if _coconut_match_temp_9:  #84 (line in Coconut source)
                    if TYPE_CHECKING:  #84 (line in Coconut source)
                        assert _coconut.isinstance(_coconut_case_match_to_0, Ask)  #84 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_case_match_to_0  #84 (line in Coconut source)
                    else:  #84 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_tuple_getitem(_coconut_case_match_to_0, _coconut_all_fields)  #84 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_10) >= 1:  #84 (line in Coconut source)
                        _coconut_match_set_name_cont = _coconut_match_temp_10[0]  #84 (line in Coconut source)
                        _coconut_match_temp_11 = (_coconut.len(_coconut_match_temp_10) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_10) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {}) and _coconut_match_temp_10[i] == _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_0, "__match_args__") else _coconut.len(_coconut_match_temp_10) == 1  #84 (line in Coconut source)
                        if _coconut_match_temp_11:  #84 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #84 (line in Coconut source)
                if _coconut_case_match_check_0:  #84 (line in Coconut source)
                    if _coconut_match_set_name_cont is not _coconut_sentinel:  #84 (line in Coconut source)
                        cont = _coconut_match_set_name_cont  #84 (line in Coconut source)

            if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #84 (line in Coconut source)
                if not _coconut_match_temp_9:  #84 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_self_match(Ask, _coconut_case_match_to_0)  #84 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #84 (line in Coconut source)
                if _coconut_case_match_check_0:  #84 (line in Coconut source)
                    _coconut_case_match_check_0 = False  #84 (line in Coconut source)
                    if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #84 (line in Coconut source)
                        _coconut_match_set_name_cont = _coconut_sentinel  #84 (line in Coconut source)
                        if _coconut_match_temp_12:  #84 (line in Coconut source)
                            _coconut_match_set_name_cont = _coconut_case_match_to_0  #84 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #84 (line in Coconut source)
                        if _coconut_case_match_check_0:  #84 (line in Coconut source)
                            if _coconut_match_set_name_cont is not _coconut_sentinel:  #84 (line in Coconut source)
                                cont = _coconut_match_set_name_cont  #84 (line in Coconut source)

                    if not _coconut_case_match_check_0:  #84 (line in Coconut source)
                        _coconut_match_set_name_cont = _coconut_sentinel  #84 (line in Coconut source)
                        if not _coconut_match_temp_12:  #84 (line in Coconut source)
                            _coconut_match_temp_13 = _coconut.getattr(Ask, '__match_args__', ())  # type: _coconut.typing.Any  #84 (line in Coconut source)
                            if _coconut_type(_coconut_match_temp_13) is not _coconut.tuple:  #84 (line in Coconut source)
                                raise _coconut.TypeError("Ask.__match_args__ must be a tuple")  #84 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_13) < 1:  #84 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Ask' only supports %s)" % (_coconut.len(_coconut_match_temp_13),))  #84 (line in Coconut source)
                            _coconut_match_temp_14 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_13[0], _coconut_sentinel)  #84 (line in Coconut source)
                            if _coconut_match_temp_14 is not _coconut_sentinel:  #84 (line in Coconut source)
                                _coconut_match_set_name_cont = _coconut_match_temp_14  #84 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #84 (line in Coconut source)
                        if _coconut_case_match_check_0:  #84 (line in Coconut source)
                            if _coconut_match_set_name_cont is not _coconut_sentinel:  #84 (line in Coconut source)
                                cont = _coconut_match_set_name_cont  #84 (line in Coconut source)




        if _coconut_case_match_check_0 is True:  #84 (line in Coconut source)
            return _coconut_tail_call_of(State)(lambda s: (cont(s[0][0]), (s[0][1:], s[1])))  #85 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #81 (line in Coconut source)
        if TYPE_CHECKING:  #81 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #81 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Say):  #81 (line in Coconut source)
                _coconut.match_already_handled()  #81 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_0, Ask):  #81 (line in Coconut source)
                _coconut.match_already_handled()  #81 (line in Coconut source)
            else:  #81 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #81 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #81 (line in Coconut source)

    raise TypeError(instr)  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(to_state)  #79 (line in Coconut source)


def test_Free_interpreters() -> None:  #89 (line in Coconut source)
    assert runState(foldFree(to_state, greeter()), (["ann", "bob"], [])) == (3, ([], ["hello ann", "bye bob"]))  #90 (line in Coconut source)

# iter folds with a pure algebra: count the instructions
    def count_instrs(instr: T.Any) -> int:  #93 (line in Coconut source)
        _coconut_case_match_to_1 = instr  #94 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #95 (line in Coconut source)
        if TYPE_CHECKING:  #95 (line in Coconut source)
            _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #95 (line in Coconut source)
            n = _coconut_sentinel  #95 (line in Coconut source)
        _coconut_match_temp_15 = Say  #95 (line in Coconut source)
        if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_1, _coconut_match_temp_15)):  #95 (line in Coconut source)
            _coconut_match_temp_16 = _coconut.getattr(_coconut_match_temp_15, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_15)  #95 (line in Coconut source)
            _coconut_case_match_check_1 = True  #95 (line in Coconut source)
        if _coconut_case_match_check_1:  #95 (line in Coconut source)
            _coconut_case_match_check_1 = False  #95 (line in Coconut source)
            if not _coconut_case_match_check_1:  #95 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #95 (line in Coconut source)
                if _coconut_match_temp_16:  #95 (line in Coconut source)
                    if TYPE_CHECKING:  #95 (line in Coconut source)
                        assert _coconut.isinstance(_coconut_case_match_to_1, Say)  #95 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_case_match_to_1  #95 (line in Coconut source)
                    else:  #95 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_tuple_getitem(_coconut_case_match_to_1, _coconut_all_fields)  #95 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_17) >= 2:  #95 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_17[1]  #95 (line in Coconut source)
                        _coconut_match_temp_18 = (_coconut.len(_coconut_match_temp_17) <= 2 if _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__")) <= 2 else _coconut.len(_coconut_match_temp_17) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_1, "_coconut_data_defaults", {}) and _coconut_match_temp_17[i] == _coconut.getattr(_coconut_case_match_to_1, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_1, "__match_args__") else _coconut.len(_coconut_match_temp_17) == 2  #95 (line in Coconut source)
                        if _coconut_match_temp_18:  #95 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #95 (line in Coconut source)
                if _coconut_case_match_check_1:  #95 (line in Coconut source)
                    if _coconut_match_set_name_n is not _coconut_sentinel:  #95 (line in Coconut source)
                        n = _coconut_match_set_name_n  #95 (line in Coconut source)

            if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #95 (line in Coconut source)
                if not _coconut_match_temp_16:  #95 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_self_match(Say, _coconut_case_match_to_1)  #95 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #95 (line in Coconut source)
                if _coconut_case_match_check_1:  #95 (line in Coconut source)
                    _coconut_case_match_check_1 = False  #95 (line in Coconut source)
                    if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #95 (line in Coconut source)
                        if _coconut_match_temp_19:  #95 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 2; 'Say' only supports 1)")  #95 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #95 (line in Coconut source)

                    if not _coconut_case_match_check_1:  #95 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_sentinel  #95 (line in Coconut source)
                        if not _coconut_match_temp_19:  #95 (line in Coconut source)
                            _coconut_match_temp_20 = _coconut.getattr(Say, '__match_args__', ())  # type: _coconut.typing.Any  #95 (line in Coconut source)
                            if _coconut_type(_coconut_match_temp_20) is not _coconut.tuple:  #95 (line in Coconut source)
                                raise _coconut.TypeError("Say.__match_args__ must be a tuple")  #95 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_20) < 2:  #95 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 2; 'Say' only supports %s)" % (_coconut.len(_coconut_match_temp_20),))  #95 (line in Coconut source)
                            _coconut_match_temp_21 = _coconut.getattr(_coconut_case_match_to_1, _coconut_match_temp_20[0], _coconut_sentinel)  #95 (line in Coconut source)
                            _coconut_match_temp_22 = _coconut.getattr(_coconut_case_match_to_1, _coconut_match_temp_20[1], _coconut_sentinel)  #95 (line in Coconut source)
                            if (_coconut_match_temp_21 is not _coconut_sentinel) and (_coconut_match_temp_22 is not _coconut_sentinel):  #95 (line in Coconut source)
                                _coconut_match_set_name_n = _coconut_match_temp_22  #95 (line in Coconut source)
                                _coconut_case_match_check_1 = True  #95 (line in Coconut source)
                        if _coconut_case_match_check_1:  #95 (line in Coconut source)
                            if _coconut_match_set_name_n is not _coconut_sentinel:  #95 (line in Coconut source)
                                n = _coconut_match_set_name_n  #95 (line in Coconut source)




        if _coconut_case_match_check_1 is True:  #95 (line in Coconut source)
            return n + 1  #96 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #97 (line in Coconut source)
            if TYPE_CHECKING:  #97 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #97 (line in Coconut source)
                cont = _coconut_sentinel  #97 (line in Coconut source)
            _coconut_match_temp_23 = Ask  #97 (line in Coconut source)
            if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_1, _coconut_match_temp_23)):  #97 (line in Coconut source)
                _coconut_match_temp_24 = _coconut.getattr(_coconut_match_temp_23, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_23, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_23)  #97 (line in Coconut source)
                _coconut_case_match_check_1 = True  #97 (line in Coconut source)
            if _coconut_case_match_check_1:  #97 (line in Coconut source)
                _coconut_case_match_check_1 = False  #97 (line in Coconut source)
                if not _coconut_case_match_check_1:  #97 (line in Coconut source)
                    _coconut_match_set_name_cont = _coconut_sentinel  #97 (line in Coconut source)
                    if _coconut_match_temp_24:  #97 (line in Coconut source)
                        if TYPE_CHECKING:  #97 (line in Coconut source)
                            assert _coconut.isinstance(_coconut_case_match_to_1, Ask)  #97 (line in Coconut source)
                            _coconut_match_temp_25 = _coconut_case_match_to_1  #97 (line in Coconut source)
                        else:  #97 (line in Coconut source)
                            _coconut_match_temp_25 = _coconut_tuple_getitem(_coconut_case_match_to_1, _coconut_all_fields)  #97 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_25) >= 1:  #97 (line in Coconut source)
                            _coconut_match_set_name_cont = _coconut_match_temp_25[0]  #97 (line in Coconut source)
                            _coconut_match_temp_26 = (_coconut.len(_coconut_match_temp_25) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_25) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_1, "_coconut_data_defaults", {}) and _coconut_match_temp_25[i] == _coconut.getattr(_coconut_case_match_to_1, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_1, "__match_args__") else _coconut.len(_coconut_match_temp_25) == 1  #97 (line in Coconut source)
                            if _coconut_match_temp_26:  #97 (line in Coconut source)
                                _coconut_case_match_check_1 = True  #97 (line in Coconut source)
                    if _coconut_case_match_check_1:  #97 (line in Coconut source)
                        if _coconut_match_set_name_cont is not _coconut_sentinel:  #97 (line in Coconut source)
                            cont = _coconut_match_set_name_cont  #97 (line in Coconut source)

                if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #97 (line in Coconut source)
                    if not _coconut_match_temp_24:  #97 (line in Coconut source)
                        _coconut_match_temp_27 = _coconut_self_match(Ask, _coconut_case_match_to_1)  #97 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #97 (line in Coconut source)
                    if _coconut_case_match_check_1:  #97 (line in Coconut source)
                        _coconut_case_match_check_1 = False  #97 (line in Coconut source)
                        if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #97 (line in Coconut source)
                            _coconut_match_set_name_cont = _coconut_sentinel  #97 (line in Coconut source)
                            if _coconut_match_temp_27:  #97 (line in Coconut source)
                                _coconut_match_set_name_cont = _coconut_case_match_to_1  #97 (line in Coconut source)
                                _coconut_case_match_check_1 = True  #97 (line in Coconut source)
                            if _coconut_case_match_check_1:  #97 (line in Coconut source)
                                if _coconut_match_set_name_cont is not _coconut_sentinel:  #97 (line in Coconut source)
                                    cont = _coconut_match_set_name_cont  #97 (line in Coconut source)

                        if not _coconut_case_match_check_1:  #97 (line in Coconut source)
                            _coconut_match_set_name_cont = _coconut_sentinel  #97 (line in Coconut source)
                            if not _coconut_match_temp_27:  #97 (line in Coconut source)
                                _coconut_match_temp_28 = _coconut.getattr(Ask, '__match_args__', ())  # type: _coconut.typing.Any  #97 (line in Coconut source)
                                if _coconut_type(_coconut_match_temp_28) is not _coconut.tuple:  #97 (line in Coconut source)
                                    raise _coconut.TypeError("Ask.__match_args__ must be a tuple")  #97 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_28) < 1:  #97 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Ask' only supports %s)" % (_coconut.len(_coconut_match_temp_28),))  #97 (line in Coconut source)
                                _coconut_match_temp_29 = _coconut.getattr(_coconut_case_match_to_1, _coconut_match_temp_28[0], _coconut_sentinel)  #97 (line in Coconut source)
                                if _coconut_match_temp_29 is not _coconut_sentinel:  #97 (line in Coconut source)
                                    _coconut_match_set_name_cont = _coconut_match_temp_29  #97 (line in Coconut source)
                                    _coconut_case_match_check_1 = True  #97 (line in Coconut source)
                            if _coconut_case_match_check_1:  #97 (line in Coconut source)
                                if _coconut_match_set_name_cont is not _coconut_sentinel:  #97 (line in Coconut source)
                                    cont = _coconut_match_set_name_cont  #97 (line in Coconut source)




            if _coconut_case_match_check_1 is True:  #97 (line in Coconut source)
                return cont("someone") + 1  #98 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #94 (line in Coconut source)
            if TYPE_CHECKING:  #94 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #94 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, Say):  #94 (line in Coconut source)
                    _coconut.match_already_handled()  #94 (line in Coconut source)
                elif _coconut.isinstance(_coconut_case_match_to_1, Ask):  #94 (line in Coconut source)
                    _coconut.match_already_handled()  #94 (line in Coconut source)
                else:  #94 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_1)  #94 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_1)  #94 (line in Coconut source)

        raise TypeError(instr)  #99 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(count_instrs, None, {"T": lambda: T, "int": lambda: int})  #93 (line in Coconut source)


    assert iter(count_instrs, fmap(lambda _: 0, greeter())) == 4  #101 (line in Coconut source)

# iterM into Writer
    @_coconut_tco  #104 (line in Coconut source)
    def to_writer(instr: T.Any) -> T.Any:  #104 (line in Coconut source)
        _coconut_case_match_to_2 = instr  #105 (line in Coconut source)
        _coconut_case_match_check_2 = False  # type: _coconut.bool  #106 (line in Coconut source)
        if TYPE_CHECKING:  #106 (line in Coconut source)
            _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #106 (line in Coconut source)
            msg = _coconut_sentinel  #106 (line in Coconut source)
            nxt = _coconut_sentinel  #106 (line in Coconut source)
        _coconut_match_temp_30 = Say  #106 (line in Coconut source)
        if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_2, _coconut_match_temp_30)):  #106 (line in Coconut source)
            _coconut_match_temp_31 = _coconut.getattr(_coconut_match_temp_30, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_30, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_30)  #106 (line in Coconut source)
            _coconut_case_match_check_2 = True  #106 (line in Coconut source)
        if _coconut_case_match_check_2:  #106 (line in Coconut source)
            _coconut_case_match_check_2 = False  #106 (line in Coconut source)
            if not _coconut_case_match_check_2:  #106 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_sentinel  #106 (line in Coconut source)
                _coconut_match_set_name_nxt = _coconut_sentinel  #106 (line in Coconut source)
                if _coconut_match_temp_31:  #106 (line in Coconut source)
                    if TYPE_CHECKING:  #106 (line in Coconut source)
                        assert _coconut.isinstance(_coconut_case_match_to_2, Say)  #106 (line in Coconut source)
                        _coconut_match_temp_32 = _coconut_case_match_to_2  #106 (line in Coconut source)
                    else:  #106 (line in Coconut source)
                        _coconut_match_temp_32 = _coconut_tuple_getitem(_coconut_case_match_to_2, _coconut_all_fields)  #106 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_32) >= 2:  #106 (line in Coconut source)
                        _coconut_match_set_name_msg = _coconut_match_temp_32[0]  #106 (line in Coconut source)
                        _coconut_match_set_name_nxt = _coconut_match_temp_32[1]  #106 (line in Coconut source)
                        _coconut_match_temp_33 = (_coconut.len(_coconut_match_temp_32) <= 2 if _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) <= 2 else _coconut.len(_coconut_match_temp_32) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {}) and _coconut_match_temp_32[i] == _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_2, "__match_args__") else _coconut.len(_coconut_match_temp_32) == 2  #106 (line in Coconut source)
                        if _coconut_match_temp_33:  #106 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #106 (line in Coconut source)
                if _coconut_case_match_check_2:  #106 (line in Coconut source)
                    if _coconut_match_set_name_msg is not _coconut_sentinel:  #106 (line in Coconut source)
                        msg = _coconut_match_set_name_msg  #106 (line in Coconut source)
                    if _coconut_match_set_name_nxt is not _coconut_sentinel:  #106 (line in Coconut source)
                        nxt = _coconut_match_set_name_nxt  #106 (line in Coconut source)

            if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #106 (line in Coconut source)
                if not _coconut_match_temp_31:  #106 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_self_match(Say, _coconut_case_match_to_2)  #106 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #106 (line in Coconut source)
                if _coconut_case_match_check_2:  #106 (line in Coconut source)
                    _coconut_case_match_check_2 = False  #106 (line in Coconut source)
                    if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #106 (line in Coconut source)
                        if _coconut_match_temp_34:  #106 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 2; 'Say' only supports 1)")  #106 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #106 (line in Coconut source)

                    if not _coconut_case_match_check_2:  #106 (line in Coconut source)
                        _coconut_match_set_name_msg = _coconut_sentinel  #106 (line in Coconut source)
                        _coconut_match_set_name_nxt = _coconut_sentinel  #106 (line in Coconut source)
                        if not _coconut_match_temp_34:  #106 (line in Coconut source)
                            _coconut_match_temp_35 = _coconut.getattr(Say, '__match_args__', ())  # type: _coconut.typing.Any  #106 (line in Coconut source)
                            if _coconut_type(_coconut_match_temp_35) is not _coconut.tuple:  #106 (line in Coconut source)
                                raise _coconut.TypeError("Say.__match_args__ must be a tuple")  #106 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_35) < 2:  #106 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 2; 'Say' only supports %s)" % (_coconut.len(_coconut_match_temp_35),))  #106 (line in Coconut source)
                            _coconut_match_temp_36 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_35[0], _coconut_sentinel)  #106 (line in Coconut source)
                            _coconut_match_temp_37 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_35[1], _coconut_sentinel)  #106 (line in Coconut source)
                            if (_coconut_match_temp_36 is not _coconut_sentinel) and (_coconut_match_temp_37 is not _coconut_sentinel):  #106 (line in Coconut source)
                                _coconut_match_set_name_msg = _coconut_match_temp_36  #106 (line in Coconut source)
                                _coconut_match_set_name_nxt = _coconut_match_temp_37  #106 (line in Coconut source)
                                _coconut_case_match_check_2 = True  #106 (line in Coconut source)
                        if _coconut_case_match_check_2:  #106 (line in Coconut source)
                            if _coconut_match_set_name_msg is not _coconut_sentinel:  #106 (line in Coconut source)
                                msg = _coconut_match_set_name_msg  #106 (line in Coconut source)
                            if _coconut_match_set_name_nxt is not _coconut_sentinel:  #106 (line in Coconut source)
                                nxt = _coconut_match_set_name_nxt  #106 (line in Coconut source)




        if _coconut_case_match_check_2 is True:  #106 (line in Coconut source)
            return _coconut_tail_call_of((bind))(W.tell([msg,]), (lambda _: nxt))  #107 (line in Coconut source)
        if _coconut_case_match_check_2 is False:  #108 (line in Coconut source)
            if TYPE_CHECKING:  #108 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #108 (line in Coconut source)
                cont = _coconut_sentinel  #108 (line in Coconut source)
            _coconut_match_temp_38 = Ask  #108 (line in Coconut source)
            if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_2, _coconut_match_temp_38)):  #108 (line in Coconut source)
                _coconut_match_temp_39 = _coconut.getattr(_coconut_match_temp_38, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_38, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_38)  #108 (line in Coconut source)
                _coconut_case_match_check_2 = True  #108 (line in Coconut source)
            if _coconut_case_match_check_2:  #108 (line in Coconut source)
                _coconut_case_match_check_2 = False  #108 (line in Coconut source)
                if not _coconut_case_match_check_2:  #108 (line in Coconut source)
                    _coconut_match_set_name_cont = _coconut_sentinel  #108 (line in Coconut source)
                    if _coconut_match_temp_39:  #108 (line in Coconut source)
                        if TYPE_CHECKING:  #108 (line in Coconut source)
                            assert _coconut.isinstance(_coconut_case_match_to_2, Ask)  #108 (line in Coconut source)
                            _coconut_match_temp_40 = _coconut_case_match_to_2  #108 (line in Coconut source)
                        else:  #108 (line in Coconut source)
                            _coconut_match_temp_40 = _coconut_tuple_getitem(_coconut_case_match_to_2, _coconut_all_fields)  #108 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_40) >= 1:  #108 (line in Coconut source)
                            _coconut_match_set_name_cont = _coconut_match_temp_40[0]  #108 (line in Coconut source)
                            _coconut_match_temp_41 = (_coconut.len(_coconut_match_temp_40) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_40) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {}) and _coconut_match_temp_40[i] == _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_2, "__match_args__") else _coconut.len(_coconut_match_temp_40) == 1  #108 (line in Coconut source)
                            if _coconut_match_temp_41:  #108 (line in Coconut source)
                                _coconut_case_match_check_2 = True  #108 (line in Coconut source)
                    if _coconut_case_match_check_2:  #108 (line in Coconut source)
                        if _coconut_match_set_name_cont is not _coconut_sentinel:  #108 (line in Coconut source)
                            cont = _coconut_match_set_name_cont  #108 (line in Coconut source)

                if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #108 (line in Coconut source)
                    if not _coconut_match_temp_39:  #108 (line in Coconut source)
                        _coconut_match_temp_42 = _coconut_self_match(Ask, _coconut_case_match_to_2)  #108 (line in Coconut source)
                        _coconut_case_match_check_2 = True  #108 (line in Coconut source)
                    if _coconut_case_match_check_2:  #108 (line in Coconut source)
                        _coconut_case_match_check_2 = False  #108 (line in Coconut source)
                        if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #108 (line in Coconut source)
                            _coconut_match_set_name_cont = _coconut_sentinel  #108 (line in Coconut source)
                            if _coconut_match_temp_42:  #108 (line in Coconut source)
                                _coconut_match_set_name_cont = _coconut_case_match_to_2  #108 (line in Coconut source)
                                _coconut_case_match_check_2 = True  #108 (line in Coconut source)
                            if _coconut_case_match_check_2:  #108 (line in Coconut source)
                                if _coconut_match_set_name_cont is not _coconut_sentinel:  #108 (line in Coconut source)
                                    cont = _coconut_match_set_name_cont  #108 (line in Coconut source)

                        if not _coconut_case_match_check_2:  #108 (line in Coconut source)
                            _coconut_match_set_name_cont = _coconut_sentinel  #108 (line in Coconut source)
                            if not _coconut_match_temp_42:  #108 (line in Coconut source)
                                _coconut_match_temp_43 = _coconut.getattr(Ask, '__match_args__', ())  # type: _coconut.typing.Any  #108 (line in Coconut source)
                                if _coconut_type(_coconut_match_temp_43) is not _coconut.tuple:  #108 (line in Coconut source)
                                    raise _coconut.TypeError("Ask.__match_args__ must be a tuple")  #108 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_43) < 1:  #108 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Ask' only supports %s)" % (_coconut.len(_coconut_match_temp_43),))  #108 (line in Coconut source)
                                _coconut_match_temp_44 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_43[0], _coconut_sentinel)  #108 (line in Coconut source)
                                if _coconut_match_temp_44 is not _coconut_sentinel:  #108 (line in Coconut source)
                                    _coconut_match_set_name_cont = _coconut_match_temp_44  #108 (line in Coconut source)
                                    _coconut_case_match_check_2 = True  #108 (line in Coconut source)
                            if _coconut_case_match_check_2:  #108 (line in Coconut source)
                                if _coconut_match_set_name_cont is not _coconut_sentinel:  #108 (line in Coconut source)
                                    cont = _coconut_match_set_name_cont  #108 (line in Coconut source)




            if _coconut_case_match_check_2 is True:  #108 (line in Coconut source)
                return _coconut_tail_call_of(cont)("w")  #109 (line in Coconut source)
        if _coconut_case_match_check_2 is False:  #105 (line in Coconut source)
            if TYPE_CHECKING:  #105 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #105 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_2, Say):  #105 (line in Coconut source)
                    _coconut.match_already_handled()  #105 (line in Coconut source)
                elif _coconut.isinstance(_coconut_case_match_to_2, Ask):  #105 (line in Coconut source)
                    _coconut.match_already_handled()  #105 (line in Coconut source)
                else:  #105 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_2)  #105 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_2)  #105 (line in Coconut source)

        raise TypeError(instr)  #110 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(to_writer, None, {"T": lambda: T})  #104 (line in Coconut source)


    assert W.runWriter(iterM(to_writer, greeter())) == (1, ["hello w", "bye w"])  #112 (line in Coconut source)

# retract runs a program whose instructions are actions
    assert unIO(retract(fmap(lambda x: x + 1, liftF(IO(lambda: 41))))) == 42  #115 (line in Coconut source)

# hoistFree translates instructions
    shout = hoistFree(lambda i: Say(i.msg.upper(), i.next) if (isinstance)(i, Say) else i, greeter())  #118 (line in Coconut source)
    assert runState(foldFree(to_state, shout), (["a", "b"], []))[1][1] == ["HELLO A", "BYE B"]  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Free_interpreters)  #89 (line in Coconut source)


def test_Free_structure() -> None:  #122 (line in Coconut source)
    assert resume((bind)(pure(1), (lambda x: pure(x + 1)))) == Right(2)  #123 (line in Coconut source)
    step = resume(say("hi"))  #124 (line in Coconut source)
    assert (isinstance)(step, Left) and step.x.msg == "hi"  #125 (line in Coconut source)
    assert show(liftF(Say("x", 1))) == 'Free (Say "x" (Pure 1))'  #126 (line in Coconut source)
    assert show(Pure(3)) == "Pure 3"  #127 (line in Coconut source)
    assert Free(Say("x", Pure(1))) == liftF(Say("x", 1))  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Free_structure)  #122 (line in Coconut source)


def test_Free_is_stack_safe() -> None:  #131 (line in Coconut source)
    long = (bind)(forM_(range(20000), lambda i: say(str(i))), (lambda _: pure("done")))  #132 (line in Coconut source)
    result, (_, out) = runState(foldFree(to_state, long), ([], []))  #133 (line in Coconut source)
    assert result == "done" and len(out) == 20000 and out[-1] == "19999"  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Free_is_stack_safe)  #131 (line in Coconut source)


def test_split_combinators() -> None:  #137 (line in Coconut source)
    assert split(oneOf(",;"), "a,b;c") == ["a", ",", "b", ";", "c"]  #138 (line in Coconut source)
    assert split(condense(oneOf(" ")), "a  b") == ["a", "  ", "b"]  #139 (line in Coconut source)
    assert split(keepDelimsL(oneOf("xyz")), "aazbxyzcxd") == ["aa", "zb", "x", "y", "zc", "xd"]  #140 (line in Coconut source)
    assert split(keepDelimsR(oneOf("xyz")), "aazbxyzcxd") == ["aaz", "bx", "y", "z", "cx", "d"]  #141 (line in Coconut source)
    assert split(onSublist("xyz"), "aazbxyzcxd") == ["aazb", "xyz", "cxd"]  #142 (line in Coconut source)
    assert split(whenElt(lambda x: x < 0), [2, 4, -3, 6, -9, 1]) == [[2, 4], [-3,], [6,], [-9,], [1,]]  #143 (line in Coconut source)
    assert split(dropDelims(oneOf(":")), "::b:::a") == ["", "", "b", "", "", "a"]  #144 (line in Coconut source)
    assert split(condense(dropDelims(oneOf(":"))), "::b:::a") == ["", "b", "a"]  #145 (line in Coconut source)
    assert split(dropInnerBlanks(dropDelims(oneOf(":"))), "::b:::a") == ["", "b", "a"]  #146 (line in Coconut source)
    assert split(dropInitBlank(dropDelims(oneOf(":"))), ":a:") == ["a", ""]  #147 (line in Coconut source)
    assert split(dropFinalBlank(dropDelims(oneOf(":"))), ":a:") == ["", "a"]  #148 (line in Coconut source)
    assert split(dropBlanks(dropDelims(oneOf(":"))), "::b:::a::") == ["b", "a"]  #149 (line in Coconut source)
    assert split(startsWith("ab"), "abcabd") == ["abc", "abd"]  #150 (line in Coconut source)
    assert split(endsWith("."), "a.b.c") == ["a.", "b.", "c"]  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_split_combinators)  #137 (line in Coconut source)


def test_split_functions() -> None:  #154 (line in Coconut source)
    assert splitOn(",", "a,b,,c") == ["a", "b", "", "c"]  #155 (line in Coconut source)
    assert splitOn("..", "a..b...c....d..") == ["a", "b", ".c", "", "d", ""]  #156 (line in Coconut source)
    assert splitOn([0,], [1, 0, 2, 0, 0]) == [[1,], [2,], [], []]  #157 (line in Coconut source)
    assert splitOn("", "abc") == ["", "a", "b", "c"]  #158 (line in Coconut source)
    assert splitOneOf(";.,", "foo,bar;baz.glurk") == ["foo", "bar", "baz", "glurk"]  #159 (line in Coconut source)
    assert splitWhen(lambda x: x < 0, [1, 3, -4, 5, 7, -9, 0, 2]) == [[1, 3], [5, 7], [0, 2]]  #160 (line in Coconut source)
    assert endBy(";", "foo;bar;baz;") == ["foo", "bar", "baz"]  #161 (line in Coconut source)
    assert endByOneOf(";,", "foo;bar,baz;") == ["foo", "bar", "baz"]  #162 (line in Coconut source)
    assert wordsBy(lambda c: c == "x", "dogxxxcatxbirdxx") == ["dog", "cat", "bird"]  #163 (line in Coconut source)
    assert linesBy(lambda c: c == "x", "dogxxxcatxbirdxx") == ["dog", "", "", "cat", "bird", ""]  #164 (line in Coconut source)
    assert chunksOf(3, "abcdefgh") == ["abc", "def", "gh"] and chunksOf(2, range(5)) == [[0, 1], [2, 3], [4,]]  #165 (line in Coconut source)
    assert splitPlaces([2, 3, 4], range(1, 21)) == [[1, 2], [3, 4, 5], [6, 7, 8, 9]]  #166 (line in Coconut source)
    assert splitPlaces([4, 9], range(1, 11)) == [[1, 2, 3, 4], [5, 6, 7, 8, 9, 10]]  #167 (line in Coconut source)
    assert splitPlaces([4, 9, 3], range(1, 11)) == [[1, 2, 3, 4], [5, 6, 7, 8, 9, 10]]  #168 (line in Coconut source)
    assert splitPlacesBlanks([4, 9, 3], range(1, 11)) == [[1, 2, 3, 4], [5, 6, 7, 8, 9, 10], []]  #169 (line in Coconut source)
    assert divvy(5, 5, range(1, 21)) == [[1, 2, 3, 4, 5], [6, 7, 8, 9, 10], [11, 12, 13, 14, 15], [16, 17, 18, 19, 20]]  #170 (line in Coconut source)
    assert divvy(5, 2, range(1, 11)) == [[1, 2, 3, 4, 5], [3, 4, 5, 6, 7], [5, 6, 7, 8, 9]]  #171 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_split_functions)  #154 (line in Coconut source)
