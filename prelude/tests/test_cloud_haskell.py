#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x57beb8c

# Compiled with Coconut version 3.4.0-post_dev130
# This file was compiled from ../../prelude-source/tests/test_cloud_haskell.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Control.Distributed.Process, on nodes in one program."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev130', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_unionable, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_lazy_list, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_chain, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotated, _coconut_lazy_annotated_method, _coconut_lazy_annotated_in, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



import enum  #3 (line in Coconut source)
if TYPE_CHECKING:  #4 (line in Coconut source)
    import typing as T  #4 (line in Coconut source)
else:  #4 (line in Coconut source)
    try:  #4 (line in Coconut source)
        T = _coconut.typing  #4 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #4 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #4 (line in Coconut source)
from decimal import Decimal  #5 (line in Coconut source)
from fractions import Fraction  #6 (line in Coconut source)

import pytest  #8 (line in Coconut source)

import prelude.Network.Transport.InMemory as InMemory  #10 (line in Coconut source)
import prelude.Network.Transport.TCP as TCP  #11 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude")  # NOQA (all of it is tested)  #12 (line in Coconut source)
from prelude import *  # NOQA (all of it is tested)  #12 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (all of it is tested)  #12 (line in Coconut source)
from prelude.Control.Concurrent import forkIO  #13 (line in Coconut source)
from prelude.Control.Concurrent import threadDelay  #13 (line in Coconut source)
from prelude.Control.Concurrent.MVar import newEmptyMVar  #14 (line in Coconut source)
from prelude.Control.Concurrent.MVar import putMVar  #14 (line in Coconut source)
from prelude.Control.Concurrent.MVar import takeMVar  #14 (line in Coconut source)
_coconut_star_import_1 = _coconut_star_import(_coconut.globals(), "prelude.Control.Distributed.Process")  # NOQA (all of it is tested)  #15 (line in Coconut source)
from prelude.Control.Distributed.Process import *  # NOQA (all of it is tested)  #15 (line in Coconut source)
_coconut_star_import_1.finish()  # NOQA (all of it is tested)  #15 (line in Coconut source)
from prelude.Control.Distributed.Process.Backend.SimpleLocalnet import initializeBackend  #16 (line in Coconut source)
from prelude.Control.Distributed.Process.Backend.SimpleLocalnet import startMaster  #16 (line in Coconut source)
from prelude.Control.Distributed.Process.Backend.SimpleLocalnet import startSlave  #16 (line in Coconut source)
from prelude.Control.Distributed.Process.Backend.SimpleLocalnet import terminateSlave  #16 (line in Coconut source)
from prelude.Control.Distributed.Process.Closure import bindCP  #19 (line in Coconut source)
from prelude.Control.Distributed.Process.Closure import cpRelay  #19 (line in Coconut source)
from prelude.Control.Distributed.Process.Closure import idCP  #19 (line in Coconut source)
from prelude.Control.Distributed.Process.Closure import mkClosure  #19 (line in Coconut source)
from prelude.Control.Distributed.Process.Closure import mkStatic  #19 (line in Coconut source)
from prelude.Control.Distributed.Process.Closure import mkStaticClosure  #19 (line in Coconut source)
from prelude.Control.Distributed.Process.Closure import remotable  #19 (line in Coconut source)
from prelude.Control.Distributed.Process.Closure import returnCP  #19 (line in Coconut source)
from prelude.Control.Distributed.Process.Closure import seqCP  #19 (line in Coconut source)
from prelude.Control.Distributed.Process.Closure import splitCP  #19 (line in Coconut source)
from prelude.Control.Distributed.Process.Node import closeLocalNode  #23 (line in Coconut source)
from prelude.Control.Distributed.Process.Node import initRemoteTable  #23 (line in Coconut source)
from prelude.Control.Distributed.Process.Node import LocalNode  #23 (line in Coconut source)
from prelude.Control.Distributed.Process.Node import newLocalNode  #23 (line in Coconut source)
from prelude.Control.Distributed.Process.Node import runProcess  #23 (line in Coconut source)
from prelude.Control.Distributed.Process.Serializable import decode  #26 (line in Coconut source)
from prelude.Control.Distributed.Process.Serializable import encode  #26 (line in Coconut source)
from prelude.Control.Distributed.Process.Serializable import fits  #26 (line in Coconut source)
from prelude.Control.Monad import forever  #27 (line in Coconut source)
from prelude.Control.Monad import replicateM  #27 (line in Coconut source)
from prelude.Control.Distributed.Static import closureApply  #28 (line in Coconut source)
from prelude.Control.Distributed.Static import closureCompose  #28 (line in Coconut source)
from prelude.Control.Distributed.Static import closureSplit  #28 (line in Coconut source)
from prelude.Control.Distributed.Static import registerStatic  #28 (line in Coconut source)
from prelude.Control.Distributed.Static import staticClosure  #28 (line in Coconut source)
from prelude.Control.Distributed.Static import staticFlip  #28 (line in Coconut source)
from prelude.Control.Distributed.Static import staticLabel  #28 (line in Coconut source)
from prelude.Control.Distributed.Static import unclosure  #28 (line in Coconut source)
from prelude.Control.Distributed.Static import unstatic  #28 (line in Coconut source)
from prelude.Control.Monad.STM import atomically  #39 (line in Coconut source)
from prelude.Control.Monad.STM import newTVarIO  #39 (line in Coconut source)
from prelude.Control.Monad.STM import readTVar  #39 (line in Coconut source)
from prelude.Control.Monad.STM import retry  #39 (line in Coconut source)
from prelude.Control.Monad.STM import writeTVar  #39 (line in Coconut source)
from prelude.Data.List.NonEmpty import NonEmpty  #40 (line in Coconut source)
from prelude.Numeric.Natural import Natural  #41 (line in Coconut source)
from prelude.System.Timeout import timeout  #42 (line in Coconut source)
from prelude.tests.helpers import raised  #43 (line in Coconut source)


# What can be sent:


class Color(enum.Enum):  #49 (line in Coconut source)
    RED = 1  #50 (line in Coconut source)
    GREEN = 2  #51 (line in Coconut source)


class Ping(_coconut.NamedTuple("Ping", [("sender", 'ProcessId')])):  #54 (line in Coconut source)
    __slots__ = ()  #54 (line in Coconut source)
    _coconut_is_data = True  #54 (line in Coconut source)
    __match_args__ = ('sender',)  #54 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #54 (line in Coconut source)
    def __eq__(self, other):  #54 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #54 (line in Coconut source)
    def __hash__(self):  #54 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #54 (line in Coconut source)
    if not TYPE_CHECKING:  #54 (line in Coconut source)
        sender: ProcessId  #54 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #54 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #54 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #54 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #54 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #54 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (sender,) = _coconut.data_field_getters(1)  #54 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #54 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('sender',))  #54 (line in Coconut source)
class Pong(_coconut.NamedTuple("Pong", [("number", 'int'), ("name", 'str')])):  #55 (line in Coconut source)
    __slots__ = ()  #55 (line in Coconut source)
    _coconut_is_data = True  #55 (line in Coconut source)
    __match_args__ = ('number', 'name')  #55 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #55 (line in Coconut source)
    def __eq__(self, other):  #55 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #55 (line in Coconut source)
    def __hash__(self):  #55 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #55 (line in Coconut source)
    if not TYPE_CHECKING:  #55 (line in Coconut source)
        number: int  #55 (line in Coconut source)
        name: str  #55 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #55 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #55 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #55 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #55 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #55 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (number, name,) = _coconut.data_field_getters(2)  #55 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #55 (line in Coconut source)
    def __new__(cls, number: int, name: str=""):  #55 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (number, name))  #55 (line in Coconut source)
    if not TYPE_CHECKING:  #55 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #55 (line in Coconut source)
        _field_defaults = {"name": __new__.__defaults__[0]}  #55 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('number', 'name'))  #55 (line in Coconut source)


class _coconut_union_Shape(_coconut.union_base):  #58 (line in Coconut source)
    __slots__ = ()  #58 (line in Coconut source)
    if TYPE_CHECKING:  #58 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Circle], _coconut.typing.Type[Square]], ...]]'  #58 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Shape]]'  #58 (line in Coconut source)
    else:  #58 (line in Coconut source)
        _coconut_union_variants = ('Circle', 'Square')  #58 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Shape = _coconut.class_named(_coconut_py_str('Shape'))(_coconut_union_Shape)  #58 (line in Coconut source)
class Circle(_coconut_union_Shape, _coconut.NamedTuple("Circle", [("radius", 'float')]), _coconut.union_variant):  #59 (line in Coconut source)
    __slots__ = ()  #59 (line in Coconut source)
    _coconut_is_data = True  #59 (line in Coconut source)
    __match_args__ = ('radius',)  #59 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #59 (line in Coconut source)
    def __eq__(self, other):  #59 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #59 (line in Coconut source)
    def __hash__(self):  #59 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #59 (line in Coconut source)
    if not TYPE_CHECKING:  #59 (line in Coconut source)
        radius: float  #59 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #59 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #59 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #59 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #59 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #59 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (radius,) = _coconut.data_field_getters(1)  #59 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #59 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('radius',))  #59 (line in Coconut source)
class Square(_coconut_union_Shape, _coconut.NamedTuple("Square", [("side", 'float')]), _coconut.union_variant):  #60 (line in Coconut source)
    __slots__ = ()  #60 (line in Coconut source)
    _coconut_is_data = True  #60 (line in Coconut source)
    __match_args__ = ('side',)  #60 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #60 (line in Coconut source)
    def __eq__(self, other):  #60 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #60 (line in Coconut source)
    def __hash__(self):  #60 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #60 (line in Coconut source)
    if not TYPE_CHECKING:  #60 (line in Coconut source)
        side: float  #60 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #60 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #60 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #60 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #60 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #60 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (side,) = _coconut.data_field_getters(1)  #60 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #60 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('side',))  #60 (line in Coconut source)


if TYPE_CHECKING:  #58 (line in Coconut source)
    Shape: _coconut.typing.TypeAlias = Circle | Square  #58 (line in Coconut source)
else:  #58 (line in Coconut source)
    _coconut_union_Shape.__union_variants__ = (Circle, Square)  #58 (line in Coconut source)
    _coconut_union_Shape.__union__ = _coconut_union_Shape  #58 (line in Coconut source)
    Shape = _coconut_union_Shape  #58 (line in Coconut source)

def test_values_are_the_same_afterwards() -> None:  #63 (line in Coconut source)
    values = [  #64 (line in Coconut source)
        None, True, 5, -10**30, 1.5, "ü", b"\xff", (), (1,), [1, [2,]], (1, "a", [None,]),  #65 (line in Coconut source)
        frozenset({1, 2}), frozendict({"a": (1, 2)}), Just(Just(1)), nothing, Left("x"),  #66 (line in Coconut source)
        Pong(1), Pong(2, "b"), Circle(1.5), [Square(2.0),], Color.GREEN, Fraction(1, 3),  #67 (line in Coconut source)
        Decimal("1.50"), Natural(5), LT(), NonEmpty(1, [2, 3])]  #68 (line in Coconut source)
    back = [decode(encode(x)) for x in values]  #70 (line in Coconut source)
    assert back == values, TYPE_CHECKING or _coconut_assert_msg('back == values', 'back', back, 'values', values)  #71 (line in Coconut source)
    assert [type(x) for x in back] == [type(x) for x in values]  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_values_are_the_same_afterwards)  #63 (line in Coconut source)


def test_what_cannot_be_sent() -> None:  #75 (line in Coconut source)
    class Local(_coconut.NamedTuple("Local", [("x", 'int')])):  #76 (line in Coconut source)
        __slots__ = ()  #76 (line in Coconut source)
        _coconut_is_data = True  #76 (line in Coconut source)
        __match_args__ = ('x',)  #76 (line in Coconut source)
        def __add__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
        def __mul__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
        def __rmul__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
        __ne__ = _coconut.object.__ne__  #76 (line in Coconut source)
        def __eq__(self, other):  #76 (line in Coconut source)
            return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #76 (line in Coconut source)
        def __hash__(self):  #76 (line in Coconut source)
            return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #76 (line in Coconut source)
        if not TYPE_CHECKING:  #76 (line in Coconut source)
            x: int  #76 (line in Coconut source)
            _make = _coconut.classmethod(_coconut.data_fields_make)  #76 (line in Coconut source)
            _replace = _coconut.data_fields_replace  #76 (line in Coconut source)
            _asdict = _coconut.data_fields_asdict  #76 (line in Coconut source)
            __repr__ = _coconut.data_fields_repr  #76 (line in Coconut source)
            __replace__ = _coconut.data_copy_replace  #76 (line in Coconut source)
            if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #76 (line in Coconut source)
            __reduce__ = _coconut_data_reduce  #76 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), {"int": lambda: int}, data_fields=('x',))  #76 (line in Coconut source)
    assert (  #77 (line in Coconut source)
        [type(raised(lambda: encode(x))) for x in [print, Local(1), object()]]  #78 (line in Coconut source)
        == [TypeError,] * 3)  #79 (line in Coconut source)
    odd = [b"", b"\xff"] + [  #81 (line in Coconut source)
        encode(Pong(1)).replace(b"Pong", name) for name in (b"Pung", b"LT()", b"Gone")]  #82 (line in Coconut source)
    assert None not in [raised(lambda: decode(x)) for x in odd]  #84 (line in Coconut source)
    # Nothing is imported, or called, unless it's a type that's been sent:
    gone = encode(Pong(1)).replace(b"test_cloud_haskell", b"test_cloud_haskelx")  #86 (line in Coconut source)
    assert raised(lambda: decode(gone)) is not None  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_what_cannot_be_sent)  #75 (line in Coconut source)


def test_what_fits() -> None:  #90 (line in Coconut source)
    assert fits(int, 1) and not fits(int, "a") and not fits(str, 1)  #91 (line in Coconut source)
    assert fits(Pong, Pong(1)) and not fits(Pong, Circle(1.0))  #92 (line in Coconut source)
    assert (  #93 (line in Coconut source)
        fits(Shape, Circle(1.0))  #94 (line in Coconut source)
        and fits(Circle, Circle(1.0))  #95 (line in Coconut source)
        and not fits(Circle, Square(1.0)))  #96 (line in Coconut source)
    _coconut_type_expr_0 = lambda: not TYPE_CHECKING and (_coconut.typing.Tuple[int, str])  #98 (line in Coconut source)
    _coconut_type_expr_1 = lambda: not TYPE_CHECKING and (_coconut.typing.Tuple[int, str])  #98 (line in Coconut source)
    assert fits(_coconut.Annotated['(_coconut.tuple[int, str])', _coconut_type_expr_0], (1, "a")) and not fits(_coconut.Annotated['(_coconut.tuple[int, str])', _coconut_type_expr_1], (1, 2))  #98 (line in Coconut source)
    _coconut_type_expr_2 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[int]  #99 (line in Coconut source)
    _coconut_type_expr_3 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[int]  #99 (line in Coconut source)
    assert fits(_coconut.Annotated['_coconut.typing.Sequence[int]', _coconut_type_expr_2], [1,]) and not fits(_coconut.Annotated['_coconut.typing.Sequence[int]', _coconut_type_expr_3], ["a",])  #99 (line in Coconut source)
    _coconut_type_expr_4 = lambda: not TYPE_CHECKING and _coconut.typing.Union[int, str]  #100 (line in Coconut source)
    _coconut_type_expr_5 = lambda: not TYPE_CHECKING and _coconut.typing.Union[int, str]  #100 (line in Coconut source)
    assert fits(T.Any, 1) and fits(_coconut.Annotated['_coconut.typing.Union[int, str]', _coconut_type_expr_4], "a") and not fits(_coconut.Annotated['_coconut.typing.Union[int, str]', _coconut_type_expr_5], 1.5)  #100 (line in Coconut source)
    assert fits(Unit, ()) and not fits(Unit, (1,))  #101 (line in Coconut source)
    assert fits(Maybe[int], Just(1)) and not fits(Maybe[int], Just("a"))  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_what_fits)  #90 (line in Coconut source)


@remotable  #105 (line in Coconut source)
@_coconut_lazy_annotated  #106 (line in Coconut source)
def plus(x: int, y: int) -> int:  #106 (line in Coconut source)
    return x + y  #106 (line in Coconut source)



@remotable  #109 (line in Coconut source)
@_coconut_lazy_annotated  #110 (line in Coconut source)
def double(x: int) -> int:  #110 (line in Coconut source)
    return x * 2  #110 (line in Coconut source)



@remotable  #113 (line in Coconut source)
@_coconut_lazy_annotated  #114 (line in Coconut source)
def hello() -> str:  #114 (line in Coconut source)
    return "hello"  #114 (line in Coconut source)



def test_static_closures() -> None:  #117 (line in Coconut source)
    table = registerStatic("three", 3)(initRemoteTable)  #118 (line in Coconut source)

    @_coconut_tco  #120 (line in Coconut source)
    def value(clos: T.Any) -> T.Any:  #120 (line in Coconut source)
        return _coconut_tail_call_of(unclosure)(table, decode(encode(clos)))  #120 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(value, None, lambda: {"T": lambda: T})  #120 (line in Coconut source)


    assert value(mkClosure(plus)(1, 2)) == Right(3)  #122 (line in Coconut source)
    assert value(mkStaticClosure(double)).x(4) == 8  #123 (line in Coconut source)
    assert value(staticClosure(staticLabel("three"))) == Right(3)  #124 (line in Coconut source)
    assert (  #125 (line in Coconut source)
        value(closureApply(mkStaticClosure(double), staticClosure(staticLabel("three"))))  #126 (line in Coconut source)
        == Right(6))  #127 (line in Coconut source)
    assert (  #129 (line in Coconut source)
        value(closureCompose(mkStaticClosure(double), mkStaticClosure(double))).x(1) == 4)  #130 (line in Coconut source)
    assert (  #132 (line in Coconut source)
        value(closureSplit(mkStaticClosure(double), mkStaticClosure(double))).x((1, 2))  #133 (line in Coconut source)
        == (2, 4))  #134 (line in Coconut source)
    assert unstatic(table, staticFlip(mkStatic(double))).__fmap__(callable) == Right(  #136 (line in Coconut source)
        True)  #137 (line in Coconut source)
    assert unstatic(table, staticLabel("four")) == Left("Invalid static label 'four'")  #139 (line in Coconut source)
    assert (isinstance)(raised(lambda: mkClosure(test_what_fits)), ValueError)  #140 (line in Coconut source)


# Processes:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_static_closures)  #117 (line in Coconut source)


def run(action: IO[T.Any]) -> T.Any:  #146 (line in Coconut source)
    done = unIO(timeout(30000000, action))  #147 (line in Coconut source)
    assert (isinstance)(done, Just), "waited for too long"  #148 (line in Coconut source)
    return done.x  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(run)  #146 (line in Coconut source)


@_coconut_tco  #152 (line in Coconut source)
def _tcp() -> IO[T.Any]:  #152 (line in Coconut source)
    return _coconut_tail_call_of(TCP.createTransport(  #152 (line in Coconut source)
        TCP.defaultTCPAddr("127.0.0.1", "0"), TCP.defaultTCPParameters  #153 (line in Coconut source)
        ).__fmap__)(_coconut_lambda_partial(either, lambda exc: error(str(exc)), ident))  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tcp)  #152 (line in Coconut source)


@pytest.fixture(params=["memory", "tcp"])  #157 (line in Coconut source)
def nodes(request):  #158 (line in Coconut source)
    transport = run(InMemory.createTransport if request.param == "memory" else _tcp())  #159 (line in Coconut source)
    made = [run(newLocalNode(transport, initRemoteTable)) for _ in range(2)]  #160 (line in Coconut source)
    yield made  #161 (line in Coconut source)
    consume(map(_coconut_base_compose(closeLocalNode, (run, 0, False)), made))  #162 (line in Coconut source)
    run(transport.closeTransport)  #163 (line in Coconut source)



@_coconut_tco  #166 (line in Coconut source)
def on(node: LocalNode, proc: Process[T.Any]) -> T.Any:  #166 (line in Coconut source)
    """What a process gives on some node."""  #167 (line in Coconut source)
    done = run(newEmptyMVar)  #168 (line in Coconut source)
    run(runProcess(node, proc.__bind__(lambda x: liftIO(putMVar(done, x)))))  #169 (line in Coconut source)
    return _coconut_tail_call_of(run)(takeMVar(done))  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(on)  #166 (line in Coconut source)


@remotable  #173 (line in Coconut source)
@_coconut_tco  #174 (line in Coconut source)
@_coconut_lazy_annotated  #174 (line in Coconut source)
def ponger(n: int) -> Process[T.Any]:  #174 (line in Coconut source)
    return _coconut_tail_call_of(receiveWait([  #174 (line in Coconut source)
        match(Ping, lambda ping: send(ping.sender, Pong(n))),  #175 (line in Coconut source)
        ]).__bind__)(lambda _: ponger(n + 1))  #176 (line in Coconut source)



@remotable  #179 (line in Coconut source)
@_coconut_tco  #180 (line in Coconut source)
@_coconut_lazy_annotated  #180 (line in Coconut source)
def nothing_to_do() -> Process[Unit]:  #180 (line in Coconut source)
    return _coconut_tail_call_of(Process.__pure__)(())  #180 (line in Coconut source)



@remotable  #183 (line in Coconut source)
@_coconut_tco  #184 (line in Coconut source)
@_coconut_lazy_annotated  #184 (line in Coconut source)
def waiting() -> Process[Unit]:  #184 (line in Coconut source)
    return _coconut_tail_call_of(expect)(Unit)  #184 (line in Coconut source)



@remotable  #187 (line in Coconut source)
@_coconut_tco  #188 (line in Coconut source)
@_coconut_lazy_annotated  #188 (line in Coconut source)
def failing(message: str) -> Process[Unit]:  #188 (line in Coconut source)
    return _coconut_tail_call_of(liftIO)(IO(lambda: error(message)))  #188 (line in Coconut source)



@remotable  #191 (line in Coconut source)
@do  #192 (line in Coconut source)
@_coconut_lazy_annotated  #193 (line in Coconut source)
async def answer(x: int) -> Process[int]:  #193 (line in Coconut source)
    await say("nobody sees this")  #194 (line in Coconut source)
    return pure(x * 6)  #195 (line in Coconut source)



def test_spawning(nodes) -> None:  #198 (line in Coconut source)
    one, two = nodes  #199 (line in Coconut source)

    @do  #201 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Process": lambda: not TYPE_CHECKING and Process, "T": lambda: not TYPE_CHECKING and T})  #202 (line in Coconut source)
    async def talk() -> Process[T.Any]:  #202 (line in Coconut source)
        us = await getSelfPid  #203 (line in Coconut source)
        them = await spawn(two.localNodeId, mkClosure(ponger)(1))  #204 (line in Coconut source)
        await mapM_(lambda _: send(them, Ping(us)), range(3))  #205 (line in Coconut source)
        pongs = await replicateM(3, expect(Pong))  #206 (line in Coconut source)
        return pure((us.processNodeId, them.processNodeId, list(pongs)))  #207 (line in Coconut source)


    here, there, pongs = on(one, talk())  #209 (line in Coconut source)
    assert (here, there) == (one.localNodeId, two.localNodeId) and here != there  #210 (line in Coconut source)
    assert pongs == [Pong(1), Pong(2), Pong(3)]  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_spawning)  #198 (line in Coconut source)


def test_calling(nodes) -> None:  #214 (line in Coconut source)
    one, two = nodes  #215 (line in Coconut source)
    run(runProcess(two, forget_logger()))  #216 (line in Coconut source)
    assert on(one, call(two.localNodeId, mkClosure(answer)(7))) == 42  #217 (line in Coconut source)
    assert (  #218 (line in Coconut source)
        on(one, call(one.localNodeId, seqCP(mkClosure(nothing_to_do)(), returnCP("a"))))  #219 (line in Coconut source)
        == "a")  #220 (line in Coconut source)
    assert on(one, call(two.localNodeId, bindCP(returnCP(1), idCP))) == 1  #222 (line in Coconut source)
    assert (  #223 (line in Coconut source)
        on(one, call(two.localNodeId, bindCP(returnCP((1, 2)), splitCP(idCP, idCP))))  #224 (line in Coconut source)
        == (1, 2))  #225 (line in Coconut source)
    failed = raised(lambda: on(one, call(two.localNodeId, mkClosure(failing)("oops"))))  #227 (line in Coconut source)
    assert "remote process died" in str(failed) and "oops" in str(failed)  #228 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_calling)  #214 (line in Coconut source)


@_coconut_tco  #231 (line in Coconut source)
def forget_logger() -> Process[Unit]:  #231 (line in Coconut source)
    return _coconut_tail_call_of(whereis("logger").__bind__)(  #231 (line in Coconut source)
        lambda pid: unregister("logger") if (isinstance)(pid, Just) else pure(()))  #232 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forget_logger)  #231 (line in Coconut source)


def test_closures_of_functions_that_nobody_has(nodes) -> None:  #236 (line in Coconut source)
    unknown = Closure(staticLabel("nobody:knows"), b"")  #237 (line in Coconut source)

    @do  #239 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Process": lambda: not TYPE_CHECKING and Process, "T": lambda: not TYPE_CHECKING and T})  #240 (line in Coconut source)
    async def start() -> Process[T.Any]:  #240 (line in Coconut source)
        them, ref = await spawnMonitor(nodes[1].localNodeId, unknown)  #241 (line in Coconut source)
        gone = await expect(ProcessMonitorNotification)  #242 (line in Coconut source)
        return pure(gone.reason)  #243 (line in Coconut source)


    reason = on(nodes[0], start())  #245 (line in Coconut source)
    assert (  #246 (line in Coconut source)
        "could not resolve closure" in reason.reason.lower()  #247 (line in Coconut source)
        or "Invalid static label" in reason.reason)  #248 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_closures_of_functions_that_nobody_has)  #236 (line in Coconut source)


def test_monitors(nodes) -> None:  #252 (line in Coconut source)
    one, two = nodes  #253 (line in Coconut source)

    @do  #255 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T, "Process": lambda: not TYPE_CHECKING and Process})  #256 (line in Coconut source)
    async def watch(proc: T.Any) -> Process[T.Any]:  #256 (line in Coconut source)
        them, ref = await spawnMonitor(two.localNodeId, proc)  #257 (line in Coconut source)
        gone = await expect(ProcessMonitorNotification)  #258 (line in Coconut source)
        # (and once it's ended, it was never there)
        again = await monitor(them)  #260 (line in Coconut source)
        later = await expect(ProcessMonitorNotification)  #261 (line in Coconut source)
        return pure((  #262 (line in Coconut source)
                gone.ref == ref and gone.pid == them,  #264 (line in Coconut source)
                gone.reason,  #265 (line in Coconut source)
                later.ref == again,  #266 (line in Coconut source)
                later.reason))  #267 (line in Coconut source)


    assert on(one, watch(mkClosure(nothing_to_do)())) == (  #271 (line in Coconut source)
        True,  #272 (line in Coconut source)
        DiedNormal(),  #273 (line in Coconut source)
        True,  #274 (line in Coconut source)
        DiedUnknownId())  #275 (line in Coconut source)
    ok, reason, _, _ = on(one, watch(mkClosure(failing)("oops")))  #277 (line in Coconut source)
    assert ok and reason == DiedException("ErrorCall: oops")  #278 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_monitors)  #252 (line in Coconut source)


def test_unmonitoring_and_killing(nodes) -> None:  #281 (line in Coconut source)
    one, two = nodes  #282 (line in Coconut source)

    @do  #284 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Process": lambda: not TYPE_CHECKING and Process, "T": lambda: not TYPE_CHECKING and T})  #285 (line in Coconut source)
    async def stop() -> Process[T.Any]:  #285 (line in Coconut source)
        them = await spawn(two.localNodeId, mkClosure(waiting)())  #286 (line in Coconut source)
        await unmonitor(await monitor(them))  #287 (line in Coconut source)
        ref = await monitor(them)  #288 (line in Coconut source)
        await kill(them, "enough")  #289 (line in Coconut source)
        gone = await expect(ProcessMonitorNotification)  #290 (line in Coconut source)
        more = await expectTimeout(50000, ProcessMonitorNotification)  #291 (line in Coconut source)
        us = await getSelfPid  #292 (line in Coconut source)
        return pure((gone.ref == ref, gone.reason, show(us), more))  #293 (line in Coconut source)


    ok, reason, us, more = on(one, stop())  #295 (line in Coconut source)
    assert (  #296 (line in Coconut source)
        ok  #297 (line in Coconut source)
        and reason == DiedException(f"killed-by={us},reason=enough")  #298 (line in Coconut source)
        and more == nothing)  #299 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_unmonitoring_and_killing)  #281 (line in Coconut source)


@pytest.mark.parametrize("how", ["ends", "fails"])  #303 (line in Coconut source)
@_coconut_lazy_annotated  #304 (line in Coconut source)
def test_links(nodes, how: str) -> None:  #304 (line in Coconut source)
    one, two = nodes  #305 (line in Coconut source)
    proc = mkClosure(nothing_to_do)() if how == "ends" else mkClosure(failing)("oops")  #306 (line in Coconut source)

    @do  #308 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Process": lambda: not TYPE_CHECKING and Process, "T": lambda: not TYPE_CHECKING and T})  #309 (line in Coconut source)
    async def linked() -> Process[T.Any]:  #309 (line in Coconut source)
        them = await spawnLink(two.localNodeId, proc)  #310 (line in Coconut source)
        await expect(Unit)  #311 (line in Coconut source)
        return pure(them)  #312 (line in Coconut source)


    failed = raised(lambda: on(one, linked()))  #314 (line in Coconut source)
    assert (isinstance)(failed, ProcessLinkException)  #315 (line in Coconut source)
    assert (failed.reason == DiedNormal()) == (how == "ends")  #316 (line in Coconut source)



def test_unlinking_and_supervising(nodes) -> None:  #319 (line in Coconut source)
    one, two = nodes  #320 (line in Coconut source)

    @do  #322 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Process": lambda: not TYPE_CHECKING and Process, "T": lambda: not TYPE_CHECKING and T})  #323 (line in Coconut source)
    async def parent() -> Process[T.Any]:  #323 (line in Coconut source)
        them = await spawn(two.localNodeId, mkClosure(waiting)())  #324 (line in Coconut source)
        await link(them)  #325 (line in Coconut source)
        await unlink(them)  #326 (line in Coconut source)
        await kill(them, "unlinked")  #327 (line in Coconut source)
        return spawnSupervised(two.localNodeId, mkClosure(waiting)())  #328 (line in Coconut source)


    child, _ = on(one, parent())  #330 (line in Coconut source)

    # When a parent ends, so does a process that was linked to it:
    @do  #333 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Process": lambda: not TYPE_CHECKING and Process, "T": lambda: not TYPE_CHECKING and T})  #334 (line in Coconut source)
    async def gone() -> Process[T.Any]:  #334 (line in Coconut source)
        await monitor(child)  #335 (line in Coconut source)
        return expect(ProcessMonitorNotification)  #336 (line in Coconut source)


    reason = on(one, gone()).reason  #338 (line in Coconut source)
    assert reason == DiedUnknownId() or "ended: Died" in reason.reason  #339 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_unlinking_and_supervising)  #319 (line in Coconut source)


def test_exiting(nodes) -> None:  #342 (line in Coconut source)
    one, two = nodes  #343 (line in Coconut source)

    @do  #345 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T, "Process": lambda: not TYPE_CHECKING and Process})  #346 (line in Coconut source)
    async def exits(reason: T.Any) -> Process[T.Any]:  #346 (line in Coconut source)
        us = await getSelfPid  #347 (line in Coconut source)

        @do  #349 (line in Coconut source)
        @_coconut_lazy_annotated_in(None, lambda: {"Process": lambda: not TYPE_CHECKING and Process, "T": lambda: not TYPE_CHECKING and T})  #350 (line in Coconut source)
        async def careful() -> Process[T.Any]:  #350 (line in Coconut source)
            await send(us, "ready")  #351 (line in Coconut source)
            got = await catchExit(int, expect(Unit), lambda who, n: pure((who, n)))  #352 (line in Coconut source)
            return send(us, got)  #353 (line in Coconut source)


        them = await spawnLocal(careful())  #355 (line in Coconut source)
        await expect(str)  #356 (line in Coconut source)
        ref = await monitor(them)  #357 (line in Coconut source)
        await exit(them, reason)  #358 (line in Coconut source)
        gone = await expect(ProcessMonitorNotification)  #359 (line in Coconut source)
        _coconut_type_expr_6 = lambda: not TYPE_CHECKING and (_coconut.typing.Tuple[ProcessId, int])  #360 (line in Coconut source)
        got = await receiveTimeout(0, [match(_coconut.Annotated['(_coconut.tuple[ProcessId, int])', _coconut_type_expr_6], pure),])  #360 (line in Coconut source)
        return pure((us, got, gone.reason))  #361 (line in Coconut source)


    us, got, reason = on(one, exits(5))  #363 (line in Coconut source)
    assert got == Just((us, 5)) and reason == DiedNormal()  #364 (line in Coconut source)
    them, none, stopped = on(one, exits("stop"))  #365 (line in Coconut source)
    assert none == nothing and stopped == DiedException(  #366 (line in Coconut source)
        f"exit-from={show(them)},reason=stop")  #367 (line in Coconut source)
    assert (isinstance)(raised(lambda: on(one, die("x"))), ProcessExitException)  #369 (line in Coconut source)
    assert (isinstance)(raised(lambda: on(one, terminate)), ProcessTerminationException)  #370 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_exiting)  #342 (line in Coconut source)


def test_matching(nodes) -> None:  #373 (line in Coconut source)
    @do  #374 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Process": lambda: not TYPE_CHECKING and Process, "T": lambda: not TYPE_CHECKING and T})  #375 (line in Coconut source)
    async def pick() -> Process[T.Any]:  #375 (line in Coconut source)
        us = await getSelfPid  #376 (line in Coconut source)
        await mapM_(_coconut_partial(send, us), [1, "a", 2, Pong(1), "b", 3.5, Circle(1.0)])  #377 (line in Coconut source)
        await send(us, "end")  #378 (line in Coconut source)
        await receiveWait([matchIf(str, (_coconut_complex_partial(_coconut.operator.eq, {1: "end"}, 2, ())), pure),])  #379 (line in Coconut source)
        big = await receiveWait([matchIf(int, (_coconut_complex_partial(_coconut.operator.gt, {1: 1}, 2, ())), pure),])  #380 (line in Coconut source)
        first = await receiveWait([match(int, pure), match(str, pure)])  #381 (line in Coconut source)
        text = await expect(str)  #382 (line in Coconut source)
        shape = await expect(Shape)  #383 (line in Coconut source)
        missing = await receiveTimeout(0, [match(bytes, pure),])  #384 (line in Coconut source)
        later = await receiveTimeout(20000, [match(bytes, pure),])  #385 (line in Coconut source)
        unknown = await receiveWait([matchAny(lambda msg: pure(unwrapMessage(Pong, msg))),])  #386 (line in Coconut source)
        await receiveWait([matchUnknown(pure(())),])  #387 (line in Coconut source)
        last = await expect(T.Any)  #388 (line in Coconut source)
        return pure((big, first, text, shape, missing, later, unknown, last))  #389 (line in Coconut source)


    assert on(nodes[0], pick()) == (  #391 (line in Coconut source)
        2, 1, "a", Circle(1.0), nothing, nothing, Just(Pong(1)), 3.5)  #392 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_matching)  #373 (line in Coconut source)


def test_channels(nodes) -> None:  #396 (line in Coconut source)
    one, two = nodes  #397 (line in Coconut source)

    @do  #399 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Process": lambda: not TYPE_CHECKING and Process, "T": lambda: not TYPE_CHECKING and T})  #400 (line in Coconut source)
    async def talk() -> Process[T.Any]:  #400 (line in Coconut source)
        there, here = await newChan(int)  #401 (line in Coconut source)
        other, there_too = await newChan(int)  #402 (line in Coconut source)
        squares = await spawnChannel(two.localNodeId, mkClosure(squaring)(there))  #403 (line in Coconut source)
        await mapM_(_coconut_partial(sendChan, squares), range(4))  #404 (line in Coconut source)
        got = await replicateM(4, receiveChan(here))  #405 (line in Coconut source)
        await sendChan(other, 1)  #406 (line in Coconut source)
        merged = await mergePortsRR([here, there_too])  #407 (line in Coconut source)
        await mapM_(_coconut_partial(sendChan, squares), [10, 20])  #408 (line in Coconut source)
        # (which are both there once there's this)
        await sendChan(squares, 0)  #410 (line in Coconut source)
        await liftIO(threadDelay(50000))  #411 (line in Coconut source)
        turns = await replicateM(4, receiveChan(merged))  #412 (line in Coconut source)
        biased = await mergePortsBiased([there_too, here])  #413 (line in Coconut source)
        await sendChan(there, 5)  #414 (line in Coconut source)
        await sendChan(other, 6)  #415 (line in Coconut source)
        await sendChan(other, 7)  #416 (line in Coconut source)
        us = await getSelfPid  #417 (line in Coconut source)
        await send(us, "sent")  #418 (line in Coconut source)
        await expect(str)  #419 (line in Coconut source)
        both = await replicateM(3, receiveChan(biased))  #420 (line in Coconut source)
        none = await receiveChanTimeout(0, biased)  #421 (line in Coconut source)
        return pure((list(got), sorted(turns), turns.index(1), list(both), none))  #422 (line in Coconut source)


    got, turns, when_, both, none = on(one, talk())  #424 (line in Coconut source)
    assert got == [0, 1, 4, 9]  #425 (line in Coconut source)
    assert turns == [0, 1, 100, 400] and when_ <= 1  #426 (line in Coconut source)
    assert both == [6, 7, 5] and none == nothing  #427 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_channels)  #396 (line in Coconut source)


@remotable  #430 (line in Coconut source)
@_coconut_lazy_annotated  #431 (line in Coconut source)
def squaring(there: SendPort[int]) -> T.Any:  #431 (line in Coconut source)
    return lambda here: forever(receiveChan(here).__bind__(lambda x: sendChan(there, x * x)))  #432 (line in Coconut source)



def test_ports_can_be_watched(nodes) -> None:  #435 (line in Coconut source)
    @do  #436 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Process": lambda: not TYPE_CHECKING and Process, "T": lambda: not TYPE_CHECKING and T})  #437 (line in Coconut source)
    async def watch() -> Process[T.Any]:  #437 (line in Coconut source)
        there = await spawnChannelLocal(  #438 (line in Coconut source)
            int, lambda here: receiveChan(here).__fmap__(const(())))  #439 (line in Coconut source)
        ref = await monitorPort(there)  #441 (line in Coconut source)
        await sendChan(there, 1)  #442 (line in Coconut source)
        gone = await expect(PortMonitorNotification)  #443 (line in Coconut source)
        return pure((gone.ref == ref, gone.reason))  #444 (line in Coconut source)


    assert on(nodes[0], watch()) == (True, DiedNormal())  #446 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_ports_can_be_watched)  #435 (line in Coconut source)


def test_names(nodes) -> None:  #449 (line in Coconut source)
    one, two = nodes  #450 (line in Coconut source)

    @do  #452 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Process": lambda: not TYPE_CHECKING and Process, "T": lambda: not TYPE_CHECKING and T})  #453 (line in Coconut source)
    async def named() -> Process[T.Any]:  #453 (line in Coconut source)
        us = await getSelfPid  #454 (line in Coconut source)
        before = await whereis("me")  #455 (line in Coconut source)
        await register("me", us)  #456 (line in Coconut source)
        after = await whereis("me")  #457 (line in Coconut source)
        taken = await try_(register("me", us), ProcessRegistrationException)  #458 (line in Coconut source)
        await nsend("me", "hi")  #459 (line in Coconut source)
        hi = await expect(str)  #460 (line in Coconut source)
        await reregister("me", us)  #461 (line in Coconut source)
        await unregister("me")  #462 (line in Coconut source)
        missing = await try_(unregister("me"), ProcessRegistrationException)  #463 (line in Coconut source)
        await registerRemoteAsync(two.localNodeId, "far", us)  #464 (line in Coconut source)
        reply = await expect(RegisterReply)  #465 (line in Coconut source)
        await nsendRemote(two.localNodeId, "far", 5)  #466 (line in Coconut source)
        five = await expect(int)  #467 (line in Coconut source)
        await whereisRemoteAsync(two.localNodeId, "far")  #468 (line in Coconut source)
        there = await expect(WhereIsReply)  #469 (line in Coconut source)
        ends: T.Any = await getProcessInfo(us)  #470 (line in Coconut source)
        return pure((  #471 (line in Coconut source)
            before,  #472 (line in Coconut source)
            after == Just(us),  #473 (line in Coconut source)
            (isinstance)(taken, Left),  #474 (line in Coconut source)
            hi,  #475 (line in Coconut source)
            (isinstance)(missing, Left),  #476 (line in Coconut source)
            reply == RegisterReply("far", True, Just(us)), five, there.pid == Just(us),  #477 (line in Coconut source)
            ends.x.infoRegisteredNames))  #478 (line in Coconut source)


    assert on(one, named()) == (nothing, True, True, "hi", True, True, 5, True, [])  #481 (line in Coconut source)

    # Once a process has ended, its name is free, on other nodes too:
    @do  #484 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Process": lambda: not TYPE_CHECKING and Process, "T": lambda: not TYPE_CHECKING and T})  #485 (line in Coconut source)
    async def freed() -> Process[T.Any]:  #485 (line in Coconut source)
        await whereisRemoteAsync(two.localNodeId, "far")  #486 (line in Coconut source)
        there = await expect(WhereIsReply)  #487 (line in Coconut source)
        return pure(()) if there.pid == nothing else freed()  #488 (line in Coconut source)


    on(one, freed())  #490 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_names)  #449 (line in Coconut source)


def test_information(nodes) -> None:  #493 (line in Coconut source)
    one, two = nodes  #494 (line in Coconut source)

    @do  #496 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Process": lambda: not TYPE_CHECKING and Process, "T": lambda: not TYPE_CHECKING and T})  #497 (line in Coconut source)
    async def ask_() -> Process[T.Any]:  #497 (line in Coconut source)
        us = await getSelfPid  #498 (line in Coconut source)
        them = await spawnLocal(expect(Unit))  #499 (line in Coconut source)
        await mapM_(_coconut_partial(send, them), [1, 2, 3])  #500 (line in Coconut source)
        await monitor(them)  #501 (line in Coconut source)
        await link(them)  #502 (line in Coconut source)
        info: T.Any = await getProcessInfo(them)  #503 (line in Coconut source)
        await unlink(them)  #504 (line in Coconut source)
        stats = await getLocalNodeStats  #505 (line in Coconut source)
        far = await getNodeStats(two.localNodeId)  #506 (line in Coconut source)
        nobody = await getProcessInfo(nullProcessId(one.localNodeId))  #507 (line in Coconut source)
        await kill(them, "done")  #508 (line in Coconut source)
        return pure((info.x, us, stats, far, nobody))  #509 (line in Coconut source)


    info, us, stats, far, nobody = on(one, ask_())  #511 (line in Coconut source)
    assert info.infoMessageQueueLength == 3 and info.infoLinks == [us,]  #512 (line in Coconut source)
    assert (  #513 (line in Coconut source)
        [pid for pid, _ in info.infoMonitors] == [us,]  #514 (line in Coconut source)
        and info.infoNode == one.localNodeId)  #515 (line in Coconut source)
    assert stats.nodeStatsMonitors == 1 and stats.nodeStatsRegisteredNames == 1  #517 (line in Coconut source)
    assert stats.nodeStatsProcesses == 3, TYPE_CHECKING or _coconut_assert_msg('stats.nodeStatsProcesses == 3', 'stats.nodeStatsProcesses', stats.nodeStatsProcesses)  #518 (line in Coconut source)
    assert far.x.nodeStatsNode == two.localNodeId and nobody == nothing  #519 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_information)  #493 (line in Coconut source)


def test_passing_messages_on(nodes) -> None:  #522 (line in Coconut source)
    one, two = nodes  #523 (line in Coconut source)

    @do  #525 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Process": lambda: not TYPE_CHECKING and Process, "T": lambda: not TYPE_CHECKING and T})  #526 (line in Coconut source)
    async def through() -> Process[T.Any]:  #526 (line in Coconut source)
        us = await getSelfPid  #527 (line in Coconut source)
        there = await spawn(two.localNodeId, cpRelay(us))  #528 (line in Coconut source)
        some = await spawnLocal(proxy(int, us, lambda n: pure(n > 1)))  #529 (line in Coconut source)
        rest = await spawnLocal(  #530 (line in Coconut source)
            delegate(us, lambda msg: unwrapMessage(str, msg) == Just("b")))  #531 (line in Coconut source)
        await send(there, "a")  #533 (line in Coconut source)
        a = await expect(str)  #534 (line in Coconut source)
        await mapM_(_coconut_partial(send, some), [1, "x", 2])  #535 (line in Coconut source)
        n = await expect(int)  #536 (line in Coconut source)
        await mapM_(_coconut_partial(send, rest), ["a", "b"])  #537 (line in Coconut source)
        b = await expect(str)  #538 (line in Coconut source)
        await mapM_(_coconut_complex_partial(kill, {1: "done"}, 2, ()), [there, some, rest])  #539 (line in Coconut source)
        return pure((a, n, b))  #540 (line in Coconut source)


    assert on(one, through()) == ("a", 2, "b")  #542 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_passing_messages_on)  #522 (line in Coconut source)


def test_nodes_that_go_away(nodes) -> None:  #545 (line in Coconut source)
    one, two = nodes  #546 (line in Coconut source)

    @do  #548 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Process": lambda: not TYPE_CHECKING and Process, "T": lambda: not TYPE_CHECKING and T})  #549 (line in Coconut source)
    async def watch() -> Process[T.Any]:  #549 (line in Coconut source)
        us = await getSelfPid  #550 (line in Coconut source)
        them = await spawn(two.localNodeId, mkClosure(ponger)(0))  #551 (line in Coconut source)
        await send(them, Ping(us))  #552 (line in Coconut source)
        await expect(Pong)  #553 (line in Coconut source)
        node = await monitorNode(two.localNodeId)  #554 (line in Coconut source)
        other = await monitor(them)  #555 (line in Coconut source)
        await liftIO(closeLocalNode(two))  #556 (line in Coconut source)
        gone = await expect(NodeMonitorNotification)  #557 (line in Coconut source)
        ended = await expect(ProcessMonitorNotification)  #558 (line in Coconut source)
        # Nothing is there any more:
        nobody = await spawn(two.localNodeId, mkClosure(nothing_to_do)())  #560 (line in Coconut source)
        stats = await getNodeStats(two.localNodeId)  #561 (line in Coconut source)
        return pure((  #562 (line in Coconut source)
                gone.ref == node,  #564 (line in Coconut source)
                ended.ref == other,  #565 (line in Coconut source)
                nobody == nullProcessId(two.localNodeId),  #566 (line in Coconut source)
                stats))  #567 (line in Coconut source)


    a, b, c, stats = on(one, watch())  #571 (line in Coconut source)
    assert a and b and c and stats == Left(DiedDisconnect())  #572 (line in Coconut source)
    assert raised(lambda: run(runProcess(two, pure(())))) is not None  #573 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_nodes_that_go_away)  #545 (line in Coconut source)


def test_connections_that_are_lost() -> None:  #576 (line in Coconut source)
    transport, internals = run(InMemory.createTransportExposeInternals)  #577 (line in Coconut source)
    one, two = [run(newLocalNode(transport, initRemoteTable)) for _ in range(2)]  #578 (line in Coconut source)
    ends = one.localNodeId.nodeAddress, two.localNodeId.nodeAddress  #579 (line in Coconut source)

    @do  #581 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Process": lambda: not TYPE_CHECKING and Process, "T": lambda: not TYPE_CHECKING and T})  #582 (line in Coconut source)
    async def talk() -> Process[T.Any]:  #582 (line in Coconut source)
        us = await getSelfPid  #583 (line in Coconut source)
        them = await spawn(two.localNodeId, mkClosure(ponger)(0))  #584 (line in Coconut source)
        await send(them, Ping(us))  #585 (line in Coconut source)
        await expect(Pong)  #586 (line in Coconut source)
        await monitor(them)  #587 (line in Coconut source)
        await liftIO(InMemory.breakConnection(internals, *ends, "a mouse"))  #588 (line in Coconut source)
        gone = await expect(ProcessMonitorNotification)  #589 (line in Coconut source)
        # A process doesn't get anything more, unless this one says so:
        await send(them, Ping(us))  #591 (line in Coconut source)
        none = await expectTimeout(50000, Pong)  #592 (line in Coconut source)
        await reconnect(them)  #593 (line in Coconut source)
        await send(them, Ping(us))  #594 (line in Coconut source)
        return expectTimeout(1000000, Pong).__fmap__(lambda pong: (gone.reason, none, pong))  #595 (line in Coconut source)


    reason, none, pong = on(one, talk())  #597 (line in Coconut source)
    assert reason == DiedDisconnect() and none == nothing  #598 (line in Coconut source)
    # (which has its own connection back, that's lost as well)
    assert pong == nothing, TYPE_CHECKING or _coconut_assert_msg('pong == nothing', 'pong', pong, 'nothing', nothing)  #600 (line in Coconut source)
    consume(map(_coconut_base_compose(closeLocalNode, (run, 0, False)), [one, two]))  #601 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_connections_that_are_lost)  #576 (line in Coconut source)


def test_calls_in_processes_of_their_own(nodes) -> None:  #604 (line in Coconut source)
    @do  #605 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Process": lambda: not TYPE_CHECKING and Process, "T": lambda: not TYPE_CHECKING and T})  #606 (line in Coconut source)
    async def calls() -> Process[T.Any]:  #606 (line in Coconut source)
        us = await getSelfPid  #607 (line in Coconut source)
        await send(us, "ours")  #608 (line in Coconut source)
        inner = await callLocal(getSelfPid.__bind__(  #609 (line in Coconut source)
            lambda pid: receiveTimeout(0, [match(str, pure),]).__fmap__(lambda x: (pid, x))))  #610 (line in Coconut source)
        failed = await try_(callLocal(liftIO(IO(lambda: error("oops")))), Exception)  #612 (line in Coconut source)
        return pure((inner[0] != us, inner[1], str(failed.x)))  #613 (line in Coconut source)


    assert on(nodes[0], calls()) == (True, nothing, "oops")  #615 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_calls_in_processes_of_their_own)  #604 (line in Coconut source)


def test_stm_in_a_match(nodes) -> None:  #618 (line in Coconut source)
    @do  #619 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Process": lambda: not TYPE_CHECKING and Process, "T": lambda: not TYPE_CHECKING and T})  #620 (line in Coconut source)
    async def waits() -> Process[T.Any]:  #620 (line in Coconut source)
        us = await getSelfPid  #621 (line in Coconut source)
        tvar = await liftIO(newTVarIO(0))  #622 (line in Coconut source)
        await spawnLocal(liftIO(atomically(writeTVar(tvar, 5))))  #623 (line in Coconut source)
        n = await receiveWait([  #624 (line in Coconut source)
            match(str, _coconut_base_compose(len, (pure, 0, False))),  #625 (line in Coconut source)
            matchSTM(readTVar(tvar).__bind__(lambda n: (  #626 (line in Coconut source)
                retry if n == 0 else pure(n)))  #627 (line in Coconut source)
            , pure)])  #628 (line in Coconut source)
        await send(us, "abc")  #630 (line in Coconut source)
        await liftIO(threadDelay(20000))  #631 (line in Coconut source)
        first = await receiveWait(  #632 (line in Coconut source)
            [match(str, _coconut_base_compose(len, (pure, 0, False))), matchSTM(readTVar(tvar), pure)])  #633 (line in Coconut source)
        await send(us, "abcd")  #635 (line in Coconut source)
        second = await receiveWait(  #636 (line in Coconut source)
            [matchSTM(readTVar(tvar), pure), match(str, _coconut_base_compose(len, (pure, 0, False)))])  #637 (line in Coconut source)
        return pure((n, first, second))  #639 (line in Coconut source)


    assert on(nodes[0], waits()) == (5, 3, 5)  #641 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_stm_in_a_match)  #618 (line in Coconut source)


def test_logging(nodes, capsys) -> None:  #644 (line in Coconut source)
    @do  #645 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Process": lambda: not TYPE_CHECKING and Process, "T": lambda: not TYPE_CHECKING and T})  #646 (line in Coconut source)
    async def logs() -> Process[T.Any]:  #646 (line in Coconut source)
        await say("hello")  #647 (line in Coconut source)
        there, here = await newChan(Unit)  #648 (line in Coconut source)
        await nsend("logger", there)  #649 (line in Coconut source)
        return receiveChan(here)  #650 (line in Coconut source)


    on(nodes[0], logs())  #652 (line in Coconut source)
    assert capsys.readouterr().err.endswith(": hello\n")  #653 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_logging)  #644 (line in Coconut source)


def test_masters_and_slaves(capsys) -> None:  #656 (line in Coconut source)
    # (another port than the usual one, since there could be others around)
    backends = [  #658 (line in Coconut source)
        run(initializeBackend("127.0.0.1", "0", initRemoteTable, ("224.0.0.99", 29419)))  #659 (line in Coconut source)
        for _ in range(2)]  #660 (line in Coconut source)
    found = run(newEmptyMVar)  #662 (line in Coconut source)

    @do  #664 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T, "Process": lambda: not TYPE_CHECKING and Process, "Unit": lambda: not TYPE_CHECKING and Unit})  #665 (line in Coconut source)
    async def master(slaves: T.Any) -> Process[Unit]:  #665 (line in Coconut source)
        await mapM_(lambda nid: call(nid, mkClosure(introduce)()), slaves)  #666 (line in Coconut source)
        await mapM_(terminateSlave, slaves)  #667 (line in Coconut source)
        return liftIO(putMVar(found, len(slaves)))  #668 (line in Coconut source)


    @do  #670 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T})  #671 (line in Coconut source)
    async def both() -> IO[T.Any]:  #671 (line in Coconut source)
        done = await newEmptyMVar  #672 (line in Coconut source)
        await forkIO(startSlave(backends[1]).__bind__(lambda _: putMVar(done, ())))  #673 (line in Coconut source)
        await threadDelay(200000)  #674 (line in Coconut source)
        await startMaster(backends[0], master)  #675 (line in Coconut source)
        n = await takeMVar(found)  #676 (line in Coconut source)
        return pure(0) if n == 0 else takeMVar(done).__fmap__(const(n))  #677 (line in Coconut source)


    slaves = run(both())  #679 (line in Coconut source)
    consume(map(lambda b: run(b.closeBackend), backends))  #680 (line in Coconut source)
    if slaves == 0:  #681 (line in Coconut source)
        pytest.skip("there's no multicast here")  #682 (line in Coconut source)
    assert slaves == 1 and "I'm a slave" in capsys.readouterr().err  #683 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_masters_and_slaves)  #656 (line in Coconut source)


@remotable  #686 (line in Coconut source)
@_coconut_tco  #687 (line in Coconut source)
@_coconut_lazy_annotated  #687 (line in Coconut source)
def introduce() -> Process[Unit]:  #687 (line in Coconut source)
    return _coconut_tail_call_of(say)("I'm a slave")  #687 (line in Coconut source)
