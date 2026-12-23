#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x76f56c88

# Compiled with Coconut version 3.4.0-post_dev35
# This file was compiled from ../../../prelude-source/Hedgehog/Internal/State.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Hedgehog.Internal.State: testing something with state, by comparing it with a
model of what it should do.

A Command generates its input from the model's state, executes an action, and has
callbacks: Require says when it can be used, Update changes the model, and
Ensure checks the result. sequential and parallel generate lists of these
actions, which executeSequential and executeParallel run:

    data Put(value: int)

    put = Command(
        state => Just(Gen.int(Range.linear(0, 100)).__fmap__(Put)),
        input_ => evalIO(writeIORef(ref, input_.value)),
        [Update((state, input_, output) => input_.value)],
    )

    @property
    async def prop_ref():
        actions = await forAll(sequential(Range.linear(1, 100), 0, [put, get]))
        await evalIO(writeIORef(ref, 0))
        return executeSequential(0, actions)

What an action gives isn't known until it's run, so in the model it's a Var:
of a Symbolic name while the actions are generated, and a Concrete value when
they're run. An input can have the Vars of earlier outputs anywhere in it (in
its fields, or in lists, tuples, sets, and dicts), and an execute function gets
their values with concrete.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev35', '39', True)
_coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
_coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #31 (line in Coconut source)
    import typing as T  #31 (line in Coconut source)
else:  #31 (line in Coconut source)
    try:  #31 (line in Coconut source)
        T = _coconut.typing  #31 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #31 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #31 (line in Coconut source)
import collections.abc as _abc  #32 (line in Coconut source)

from prelude.base.io import IO  #34 (line in Coconut source)
from prelude.base.types import Just  #35 (line in Coconut source)
from prelude.base.types import Maybe  #35 (line in Coconut source)
from prelude.base.types import Right  #35 (line in Coconut source)
from prelude.base.types import Unit  #35 (line in Coconut source)
from prelude.base.types import nothing  #35 (line in Coconut source)
from prelude.Control.Concurrent.Async import concurrently  #36 (line in Coconut source)
from prelude.Hedgehog.Internal import Program as _P  #37 (line in Coconut source)
from prelude.Hedgehog.Internal import Seed as _Seed  #37 (line in Coconut source)
from prelude.Hedgehog.Internal import Tree as _Tree  #37 (line in Coconut source)
from prelude.Hedgehog.Internal.Gen import Gen  #38 (line in Coconut source)
from prelude.Hedgehog.Internal.Gen import GenT  #38 (line in Coconut source)
from prelude.Hedgehog.Internal.Gen import element_  #38 (line in Coconut source)
from prelude.Hedgehog.Internal.Gen import ensure  #38 (line in Coconut source)
from prelude.Hedgehog.Internal.Gen import freeze  #38 (line in Coconut source)
from prelude.Hedgehog.Internal.Gen import integral_  #38 (line in Coconut source)
from prelude.Hedgehog.Internal.Gen import just  #38 (line in Coconut source)
from prelude.Hedgehog.Internal.Gen import sized  #38 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import Annotation  #39 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import PropertyT  #39 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import ShownLater  #39 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import asPropertyT  #39 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import success  #39 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import _exception_message  #39 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import _fail_at  #39 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import _log  #39 (line in Coconut source)
from prelude.Hedgehog.Internal.Show import showPretty  #42 (line in Coconut source)
from prelude.Hedgehog.Internal.Source import Span  #43 (line in Coconut source)
from prelude.Hedgehog.Internal.Source import getCaller  #43 (line in Coconut source)
from prelude.Hedgehog.Range import Range  #44 (line in Coconut source)
from prelude.Hedgehog.Range import lowerBound  #44 (line in Coconut source)


# Variables:


class Symbolic(_coconut.typing.NamedTuple("Symbolic", [("name", 'int')])):  #50 (line in Coconut source)
    """
    data Symbolic a = Symbolic Name
    -- the result of an action that hasn't been run
    """  #54 (line in Coconut source)
    __slots__ = ()  #50 (line in Coconut source)
    _coconut_is_data = True  #50 (line in Coconut source)
    __match_args__ = ('name',)  #50 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #50 (line in Coconut source)
    def __eq__(self, other):  #50 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #50 (line in Coconut source)
    def __hash__(self):  #50 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #50 (line in Coconut source)
    if not TYPE_CHECKING:  #50 (line in Coconut source)
        name: int  #50 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #50 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #50 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #50 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #50 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #50 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #50 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #50 (line in Coconut source)

    def __show__(self) -> str:  #55 (line in Coconut source)
        return str(self.name)  #55 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #55 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #58 (line in Coconut source)
if TYPE_CHECKING:  #58 (line in Coconut source)
    class _coconut_data_fields_Concrete(_coconut.typing.Tuple['_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #58 (line in Coconut source)
        __match_args__ = ('value',)  #58 (line in Coconut source)
        def __new__(cls, value: '_coconut_typevar_A_0'):  #58 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #58 (line in Coconut source)
        @_coconut.property  #58 (line in Coconut source)
        def value(self) -> '_coconut_typevar_A_0':  #58 (line in Coconut source)
            raise _coconut.NotImplementedError()  #58 (line in Coconut source)
else:  #58 (line in Coconut source)
    class _coconut_data_fields_Concrete(_coconut.typing.NamedTuple("Concrete", [("value", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #58 (line in Coconut source)
        __slots__ = ()  #58 (line in Coconut source)
class Concrete(_coconut_data_fields_Concrete[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #58 (line in Coconut source)
    """
    newtype Concrete a = Concrete a
    -- the result of one that has
    """  #62 (line in Coconut source)


    __slots__ = ()  #58 (line in Coconut source)
    _coconut_is_data = True  #58 (line in Coconut source)
    __match_args__ = ('value',)  #58 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #58 (line in Coconut source)
    def __eq__(self, other):  #58 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #58 (line in Coconut source)
    def __hash__(self):  #58 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #58 (line in Coconut source)
    if not TYPE_CHECKING:  #58 (line in Coconut source)
        value: _coconut_typevar_A_0  #58 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #58 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #58 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #58 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #58 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #58 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #58 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #58 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value',))  #58 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #65 (line in Coconut source)
if TYPE_CHECKING:  #65 (line in Coconut source)
    class _coconut_data_fields_Var(_coconut.typing.Tuple['_coconut.typing.Union[Symbolic, Concrete[_coconut_typevar_A_1]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #65 (line in Coconut source)
        __match_args__ = ('var',)  #65 (line in Coconut source)
        def __new__(cls, var: '_coconut.typing.Union[Symbolic, Concrete[_coconut_typevar_A_1]]'):  #65 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #65 (line in Coconut source)
        @_coconut.property  #65 (line in Coconut source)
        def var(self) -> '_coconut.typing.Union[Symbolic, Concrete[_coconut_typevar_A_1]]':  #65 (line in Coconut source)
            raise _coconut.NotImplementedError()  #65 (line in Coconut source)
else:  #65 (line in Coconut source)
    class _coconut_data_fields_Var(_coconut.typing.NamedTuple("Var", [("var", '_coconut.typing.Union[Symbolic, Concrete[_coconut_typevar_A_1]]')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #65 (line in Coconut source)
        __slots__ = ()  #65 (line in Coconut source)
class Var(_coconut_data_fields_Var[_coconut_typevar_A_1], _coconut.typing.Generic[_coconut_typevar_A_1]):  #65 (line in Coconut source)
    """
    newtype Var a v = Var (v a)
    -- the result of an action, which might not be known yet
    """  #69 (line in Coconut source)


    __slots__ = ()  #65 (line in Coconut source)
    _coconut_is_data = True  #65 (line in Coconut source)
    __match_args__ = ('var',)  #65 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #65 (line in Coconut source)
    def __eq__(self, other):  #65 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #65 (line in Coconut source)
    def __hash__(self):  #65 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #65 (line in Coconut source)
    if not TYPE_CHECKING:  #65 (line in Coconut source)
        var: _coconut.typing.Union[Symbolic, Concrete[_coconut_typevar_A_1]]  #65 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #65 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #65 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #65 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #65 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #65 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (var,) = _coconut.data_field_getters(1)  #65 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #65 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('var',))  #65 (line in Coconut source)

_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #72 (line in Coconut source)
if TYPE_CHECKING:  #72 (line in Coconut source)
    class _coconut_data_fields_Opaque(_coconut.typing.Tuple['_coconut_typevar_A_2'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_2]):  #72 (line in Coconut source)
        __match_args__ = ('unOpaque',)  #72 (line in Coconut source)
        def __new__(cls, unOpaque: '_coconut_typevar_A_2'):  #72 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #72 (line in Coconut source)
        @_coconut.property  #72 (line in Coconut source)
        def unOpaque(self) -> '_coconut_typevar_A_2':  #72 (line in Coconut source)
            raise _coconut.NotImplementedError()  #72 (line in Coconut source)
else:  #72 (line in Coconut source)
    class _coconut_data_fields_Opaque(_coconut.typing.NamedTuple("Opaque", [("unOpaque", '_coconut_typevar_A_2')]), _coconut.typing.Generic[_coconut_typevar_A_2]):  #72 (line in Coconut source)
        __slots__ = ()  #72 (line in Coconut source)
class Opaque(_coconut_data_fields_Opaque[_coconut_typevar_A_2], _coconut.typing.Generic[_coconut_typevar_A_2]):  #72 (line in Coconut source)
    """
    newtype Opaque a = Opaque {unOpaque :: a}
    -- a result that show doesn't work for
    """  #76 (line in Coconut source)
    __slots__ = ()  #72 (line in Coconut source)
    _coconut_is_data = True  #72 (line in Coconut source)
    __match_args__ = ('unOpaque',)  #72 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #72 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #72 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #72 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #72 (line in Coconut source)
    def __eq__(self, other):  #72 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #72 (line in Coconut source)
    def __hash__(self):  #72 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #72 (line in Coconut source)
    if not TYPE_CHECKING:  #72 (line in Coconut source)
        unOpaque: _coconut_typevar_A_2  #72 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #72 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #72 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #72 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #72 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #72 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unOpaque,) = _coconut.data_field_getters(1)  #72 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #72 (line in Coconut source)

    def __show__(self) -> str:  #77 (line in Coconut source)
        return "Opaque"  #77 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unOpaque',))  #77 (line in Coconut source)

if TYPE_CHECKING:  #80 (line in Coconut source)
    _coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #80 (line in Coconut source)
    def concrete(var: Var[_coconut_typevar_A_3]) -> _coconut_typevar_A_3:  #80 (line in Coconut source)
        """
    concrete :: Var a Concrete -> a
    """  #80 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #80 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(var: Var[_coconut_typevar_A_3]) -> None:  #80 (line in Coconut source)
        if _coconut.isinstance(var, Var):  #80 (line in Coconut source)
            pass  #80 (line in Coconut source)
        else:  #80 (line in Coconut source)
            _coconut.match_must_be_total(var)  #80 (line in Coconut source)

else:  #80 (line in Coconut source)
    @_coconut_match_params('1 var')  #80 (line in Coconut source)
    def concrete(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #80 (line in Coconut source)
        """
    concrete :: Var a Concrete -> a
    """  #80 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #80 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #80 (line in Coconut source)

        if TYPE_CHECKING:  #80 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #80 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #80 (line in Coconut source)
        if not _coconut_match_check_0:  #85 (line in Coconut source)
            if TYPE_CHECKING:  #85 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #85 (line in Coconut source)
                x = _coconut_sentinel  #85 (line in Coconut source)
            if _coconut_match_args_len == 1:  #85 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #85 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Var):  #85 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is Var and _coconut.len(_coconut_match_temp_0) == 1 else _coconut_match_data_fields(_coconut_match_temp_0, Var, 'Var', 1)  #85 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #85 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_temp_1[0]  #85 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_2, Concrete):  #85 (line in Coconut source)
                            _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is Concrete and _coconut.len(_coconut_match_temp_2) == 1 else _coconut_match_data_fields(_coconut_match_temp_2, Concrete, 'Concrete', 1)  #85 (line in Coconut source)
                            if _coconut_match_temp_3 is not None:  #85 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_3[0]  #85 (line in Coconut source)
                                if not _coconut_match_kwargs:  #85 (line in Coconut source)
                                    _coconut_match_check_0 = True  #85 (line in Coconut source)
            if _coconut_match_check_0:  #85 (line in Coconut source)
                x = _coconut_match_set_name_x  #85 (line in Coconut source)

                return x  #85 (line in Coconut source)

        if not _coconut_match_check_0:  #86 (line in Coconut source)
            if TYPE_CHECKING:  #86 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #86 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #86 (line in Coconut source)
                name = _coconut_sentinel  #86 (line in Coconut source)
            if _coconut_match_args_len == 1:  #86 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #86 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Var):  #86 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is Var and _coconut.len(_coconut_match_temp_4) == 1 else _coconut_match_data_fields(_coconut_match_temp_4, Var, 'Var', 1)  #86 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #86 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_5[0]  #86 (line in Coconut source)
                        if not _coconut_match_kwargs:  #86 (line in Coconut source)
                            _coconut_match_check_0 = True  #86 (line in Coconut source)
            if _coconut_match_check_0:  #86 (line in Coconut source)
                name = _coconut_match_set_name_name  #86 (line in Coconut source)

                raise TypeError(f"concrete: {name!r} hasn't been run")  #87 (line in Coconut source)



        if _coconut_match_check_0 is False:  #80 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def concrete[A]:', _coconut_match_args, _coconut_match_kwargs)  #80 (line in Coconut source)




def opaque(var: Var[Opaque[T.Any]]) -> T.Any:  #90 (line in Coconut source)
    """
    opaque :: Var (Opaque a) Concrete -> a
    """  #93 (line in Coconut source)
    return concrete(var).unOpaque  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(opaque)  #90 (line in Coconut source)


if TYPE_CHECKING:  #97 (line in Coconut source)
    Environment = _coconut.TypeAliasType("Environment", 'T.Mapping[int, T.Any]')  # type: _coconut.typing.TypeAlias  #97 (line in Coconut source)
else:  #97 (line in Coconut source)
    Environment = _coconut_type_alias('Environment', 'T.Mapping[int, T.Any]', _coconut.globals())  #97 (line in Coconut source)



if TYPE_CHECKING:  #100 (line in Coconut source)
    @_coconut_tco  #100 (line in Coconut source)
    def mapVars(func: _coconut.typing.Callable[[Var[T.Any]], T.Any], x: T.Any) -> T.Any:  #100 (line in Coconut source)
        """
    btraverse, for replacing every Var in an input.
    """  #100 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #100 (line in Coconut source)
else:  #100 (line in Coconut source)
    @_coconut_tco  #100 (line in Coconut source)
    @_coconut_match_params('0 func, x', {"func": '_coconut.typing.Callable[[Var[T.Any]], T.Any]', "x": 'T.Any', "return": 'T.Any'})  #103 (line in Coconut source)
    def mapVars(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #100 (line in Coconut source)
        """
    btraverse, for replacing every Var in an input.
    """  #100 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #100 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #100 (line in Coconut source)

        if TYPE_CHECKING:  #100 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #100 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #100 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #100 (line in Coconut source)
        if not _coconut_match_check_1:  #105 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #105 (line in Coconut source)
            if TYPE_CHECKING:  #105 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #105 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #105 (line in Coconut source)
                func = _coconut_sentinel  #105 (line in Coconut source)
                x = _coconut_sentinel  #105 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #105 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #105 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #105 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_6  #105 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_7, Var):  #105 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_7  #105 (line in Coconut source)
                    if not _coconut_match_kwargs:  #105 (line in Coconut source)
                        _coconut_match_check_1 = True  #105 (line in Coconut source)
            if _coconut_match_check_1:  #105 (line in Coconut source)
                func = _coconut_match_set_name_func  #105 (line in Coconut source)
                x = _coconut_match_set_name_x  #105 (line in Coconut source)

                return _coconut_tail_call_of(func)(x)  #105 (line in Coconut source)

        if not _coconut_match_check_1:  #106 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #106 (line in Coconut source)
            if TYPE_CHECKING:  #106 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #106 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #106 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #106 (line in Coconut source)
                func = _coconut_sentinel  #106 (line in Coconut source)
                x = _coconut_sentinel  #106 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #106 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #106 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #106 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_8  #106 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_9, tuple):  #106 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_9  #106 (line in Coconut source)
                    if not _coconut_match_kwargs:  #106 (line in Coconut source)
                        _coconut_match_check_1 = True  #106 (line in Coconut source)
            if _coconut_match_check_1:  #106 (line in Coconut source)
                func = _coconut_match_set_name_func  #106 (line in Coconut source)
                x = _coconut_match_set_name_x  #106 (line in Coconut source)
                if (hasattr)(x, "_fields"):  #106 (line in Coconut source)

                    return makedata(type(x), *[mapVars(func, field) for field in tuple.__iter__(x)])  #107 (line in Coconut source)
                else:  #106 (line in Coconut source)
                    _coconut_match_check_1 = False  #106 (line in Coconut source)

        if not _coconut_match_check_1:  #108 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #108 (line in Coconut source)
            if TYPE_CHECKING:  #108 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #108 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #108 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #108 (line in Coconut source)
                func = _coconut_sentinel  #108 (line in Coconut source)
                x = _coconut_sentinel  #108 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #108 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #108 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #108 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_10  #108 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_11, (list, tuple, set, frozenset)):  #108 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_11  #108 (line in Coconut source)
                    if not _coconut_match_kwargs:  #108 (line in Coconut source)
                        _coconut_match_check_1 = True  #108 (line in Coconut source)
            if _coconut_match_check_1:  #108 (line in Coconut source)
                func = _coconut_match_set_name_func  #108 (line in Coconut source)
                x = _coconut_match_set_name_x  #108 (line in Coconut source)

                return _coconut_tail_call_of(type(x))((mapVars(func, y) for y in x))  #108 (line in Coconut source)

        if not _coconut_match_check_1:  #109 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #109 (line in Coconut source)
            if TYPE_CHECKING:  #109 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #109 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #109 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #109 (line in Coconut source)
                func = _coconut_sentinel  #109 (line in Coconut source)
                x = _coconut_sentinel  #109 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #109 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #109 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #109 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_12  #109 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_13, _abc.Mapping):  #109 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_13  #109 (line in Coconut source)
                    if not _coconut_match_kwargs:  #109 (line in Coconut source)
                        _coconut_match_check_1 = True  #109 (line in Coconut source)
            if _coconut_match_check_1:  #109 (line in Coconut source)
                func = _coconut_match_set_name_func  #109 (line in Coconut source)
                x = _coconut_match_set_name_x  #109 (line in Coconut source)

                return {mapVars(func, k): mapVars(func, v) for k, v in x.items()}  #109 (line in Coconut source)

        if not _coconut_match_check_1:  #110 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #110 (line in Coconut source)
            if TYPE_CHECKING:  #110 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #110 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #110 (line in Coconut source)
                x = _coconut_sentinel  #110 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #110 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #110 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_14  #110 (line in Coconut source)
                if not _coconut_match_kwargs:  #110 (line in Coconut source)
                    _coconut_match_check_1 = True  #110 (line in Coconut source)
            if _coconut_match_check_1:  #110 (line in Coconut source)
                x = _coconut_match_set_name_x  #110 (line in Coconut source)

                return x  #110 (line in Coconut source)



        if _coconut_match_check_1 is False:  #100 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def mapVars:', _coconut_match_args, _coconut_match_kwargs)  #100 (line in Coconut source)




if TYPE_CHECKING:  #113 (line in Coconut source)
    @_coconut_tco  #113 (line in Coconut source)
    def variables(x: T.Any) -> frozenset[int]:  #113 (line in Coconut source)
        """The names of the symbolic Vars in an input."""  #113 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #113 (line in Coconut source)
else:  #113 (line in Coconut source)
    @_coconut_tco  #113 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'frozenset[int]'})  #114 (line in Coconut source)
    def variables(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #113 (line in Coconut source)
        """The names of the symbolic Vars in an input."""  #113 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #113 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #113 (line in Coconut source)
        while True:  #113 (line in Coconut source)

            _coconut_match_check_2 = False  # type: _coconut.bool  #113 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #113 (line in Coconut source)

            if TYPE_CHECKING:  #113 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #113 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #113 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #113 (line in Coconut source)
            if not _coconut_match_check_2:  #116 (line in Coconut source)
                if TYPE_CHECKING:  #116 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_sentinel  #116 (line in Coconut source)
                    name = _coconut_sentinel  #116 (line in Coconut source)
                if _coconut_match_args_len == 1:  #116 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[0]  #116 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_15, Var):  #116 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_temp_15 if _coconut_type(_coconut_match_temp_15) is Var and _coconut.len(_coconut_match_temp_15) == 1 else _coconut_match_data_fields(_coconut_match_temp_15, Var, 'Var', 1)  #116 (line in Coconut source)
                        if _coconut_match_temp_16 is not None:  #116 (line in Coconut source)
                            _coconut_match_temp_17 = _coconut_match_temp_16[0]  #116 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_17, Symbolic):  #116 (line in Coconut source)
                                _coconut_match_temp_18 = _coconut_match_temp_17 if _coconut_type(_coconut_match_temp_17) is Symbolic and _coconut.len(_coconut_match_temp_17) == 1 else _coconut_match_data_fields(_coconut_match_temp_17, Symbolic, 'Symbolic', 1)  #116 (line in Coconut source)
                                if _coconut_match_temp_18 is not None:  #116 (line in Coconut source)
                                    _coconut_match_set_name_name = _coconut_match_temp_18[0]  #116 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #116 (line in Coconut source)
                                        _coconut_match_check_2 = True  #116 (line in Coconut source)
                if _coconut_match_check_2:  #116 (line in Coconut source)
                    name = _coconut_match_set_name_name  #116 (line in Coconut source)

                    return frozenset((name,))  #116 (line in Coconut source)

            if not _coconut_match_check_2:  #117 (line in Coconut source)
                if TYPE_CHECKING:  #117 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #117 (line in Coconut source)
                if _coconut_match_args_len == 1:  #117 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[0]  #117 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_19, Var):  #117 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut_match_temp_19 if _coconut_type(_coconut_match_temp_19) is Var and _coconut.len(_coconut_match_temp_19) == 1 else _coconut_match_data_fields(_coconut_match_temp_19, Var, 'Var', 1)  #117 (line in Coconut source)
                        if _coconut_match_temp_20 is not None:  #117 (line in Coconut source)
                            if not _coconut_match_kwargs:  #117 (line in Coconut source)
                                _coconut_match_check_2 = True  #117 (line in Coconut source)
                if _coconut_match_check_2:  #117 (line in Coconut source)

                    return frozenset()  #117 (line in Coconut source)

            if not _coconut_match_check_2:  #118 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #118 (line in Coconut source)
                if TYPE_CHECKING:  #118 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #118 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #118 (line in Coconut source)
                    x = _coconut_sentinel  #118 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #118 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #118 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_21, _abc.Mapping):  #118 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_21  #118 (line in Coconut source)
                        if not _coconut_match_kwargs:  #118 (line in Coconut source)
                            _coconut_match_check_2 = True  #118 (line in Coconut source)
                if _coconut_match_check_2:  #118 (line in Coconut source)
                    x = _coconut_match_set_name_x  #118 (line in Coconut source)

                    try:  #118 (line in Coconut source)
                        _coconut_tre_check_0 = variables is _coconut_recursive_func_0  #118 (line in Coconut source)
                    except _coconut.NameError:  #118 (line in Coconut source)
                        _coconut_tre_check_0 = False  #118 (line in Coconut source)
                    if _coconut_tre_check_0:  #118 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(list(x.items()))  #118 (line in Coconut source)
                        continue  #118 (line in Coconut source)
                    else:  #118 (line in Coconut source)
                        return _coconut_tail_call_of(variables)(list(x.items()))  #118 (line in Coconut source)


            if not _coconut_match_check_2:  #119 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #119 (line in Coconut source)
                if TYPE_CHECKING:  #119 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #119 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #119 (line in Coconut source)
                    x = _coconut_sentinel  #119 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #119 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #119 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_22, tuple):  #119 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_22  #119 (line in Coconut source)
                        if not _coconut_match_kwargs:  #119 (line in Coconut source)
                            _coconut_match_check_2 = True  #119 (line in Coconut source)
                if _coconut_match_check_2:  #119 (line in Coconut source)
                    x = _coconut_match_set_name_x  #119 (line in Coconut source)

                    return frozenset((name for y in tuple.__iter__(x) for name in variables(y)))  #119 (line in Coconut source)

            if not _coconut_match_check_2:  #120 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #120 (line in Coconut source)
                if TYPE_CHECKING:  #120 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #120 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #120 (line in Coconut source)
                    x = _coconut_sentinel  #120 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #120 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #120 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_23, (list, set, frozenset)):  #120 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_23  #120 (line in Coconut source)
                        if not _coconut_match_kwargs:  #120 (line in Coconut source)
                            _coconut_match_check_2 = True  #120 (line in Coconut source)
                if _coconut_match_check_2:  #120 (line in Coconut source)
                    x = _coconut_match_set_name_x  #120 (line in Coconut source)

                    return frozenset((name for y in x for name in variables(y)))  #120 (line in Coconut source)

            if not _coconut_match_check_2:  #121 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #121 (line in Coconut source)
                if TYPE_CHECKING:  #121 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #121 (line in Coconut source)
                if _coconut_match_args_len == 1:  #121 (line in Coconut source)
                    if not _coconut_match_kwargs:  #121 (line in Coconut source)
                        _coconut_match_check_2 = True  #121 (line in Coconut source)
                if _coconut_match_check_2:  #121 (line in Coconut source)

                    return frozenset()  #121 (line in Coconut source)



            if _coconut_match_check_2 is False:  #113 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def variables:', _coconut_match_args, _coconut_match_kwargs)  #113 (line in Coconut source)
            return None  #113 (line in Coconut source)

    _coconut_recursive_func_0 = variables  #113 (line in Coconut source)



@_coconut_tco  #124 (line in Coconut source)
def reify(env: Environment, x: T.Any) -> T.Any:  #124 (line in Coconut source)
    """
    reify :: TraversableB t => Environment -> t Symbolic -> Either EnvironmentError (t Concrete)
    -- raises a KeyError if a Var isn't there
    """  #128 (line in Coconut source)
    return _coconut_tail_call_of(mapVars)(lambda var: Var(Concrete(env[var.var.name])) if (isinstance)(var.var, Symbolic) else var, x)  #129 (line in Coconut source)


# Commands:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reify)  #124 (line in Coconut source)


class _coconut_union_Callback(_coconut.union_base):  #135 (line in Coconut source)
    """
    data Callback input output state
      = Require (state Symbolic -> input Symbolic -> Bool)
      | Update (forall v. state v -> input v -> Var output v -> state v)
      | Ensure (state Concrete -> state Concrete -> input Concrete -> output -> Test ())
    -- Ensure's function gets the states from before and after
    """  #142 (line in Coconut source)
    __slots__ = ()  #135 (line in Coconut source)
    if TYPE_CHECKING:  #135 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Require], _coconut.typing.Type[Update], _coconut.typing.Type[Ensure]], ...]]'  #135 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Callback]]'  #135 (line in Coconut source)
    else:  #135 (line in Coconut source)
        _coconut_union_variants = ('Require', 'Update', 'Ensure')  #135 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Callback'))(_coconut_union_Callback)  #135 (line in Coconut source)
class Require(_coconut_union_Callback, _coconut.typing.NamedTuple("Require", [("func", '_coconut.typing.Callable[[T.Any, T.Any], bool]')]), _coconut.union_variant):  #143 (line in Coconut source)
    __slots__ = ()  #143 (line in Coconut source)
    _coconut_is_data = True  #143 (line in Coconut source)
    __match_args__ = ('func',)  #143 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #143 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #143 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #143 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #143 (line in Coconut source)
    def __eq__(self, other):  #143 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #143 (line in Coconut source)
    def __hash__(self):  #143 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #143 (line in Coconut source)
    if not TYPE_CHECKING:  #143 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any, T.Any], bool]  #143 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #143 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #143 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #143 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #143 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #143 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func,) = _coconut.data_field_getters(1)  #143 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #143 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func',))  #143 (line in Coconut source)
class Update(_coconut_union_Callback, _coconut.typing.NamedTuple("Update", [("func", '_coconut.typing.Callable[[T.Any, T.Any, Var[T.Any]], T.Any]')]), _coconut.union_variant):  #144 (line in Coconut source)
    __slots__ = ()  #144 (line in Coconut source)
    _coconut_is_data = True  #144 (line in Coconut source)
    __match_args__ = ('func',)  #144 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #144 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #144 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #144 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #144 (line in Coconut source)
    def __eq__(self, other):  #144 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #144 (line in Coconut source)
    def __hash__(self):  #144 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #144 (line in Coconut source)
    if not TYPE_CHECKING:  #144 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any, T.Any, Var[T.Any]], T.Any]  #144 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #144 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #144 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #144 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #144 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #144 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func,) = _coconut.data_field_getters(1)  #144 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #144 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func',))  #144 (line in Coconut source)
class Ensure(_coconut_union_Callback, _coconut.typing.NamedTuple("Ensure", [("func", '_coconut.typing.Callable[[T.Any, T.Any, T.Any, T.Any], PropertyT[T.Any, T.Any]]')]), _coconut.union_variant):  #145 (line in Coconut source)
    __slots__ = ()  #145 (line in Coconut source)
    _coconut_is_data = True  #145 (line in Coconut source)
    __match_args__ = ('func',)  #145 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #145 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #145 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #145 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #145 (line in Coconut source)
    def __eq__(self, other):  #145 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #145 (line in Coconut source)
    def __hash__(self):  #145 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #145 (line in Coconut source)
    if not TYPE_CHECKING:  #145 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any, T.Any, T.Any, T.Any], PropertyT[T.Any, T.Any]]  #145 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #145 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #145 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #145 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #145 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #145 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func,) = _coconut.data_field_getters(1)  #145 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #145 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func',))  #145 (line in Coconut source)


if TYPE_CHECKING:  #135 (line in Coconut source)
    Callback = Require | Update | Ensure  #135 (line in Coconut source)
else:  #135 (line in Coconut source)
    _coconut_union_Callback.__union_variants__ = (Require, Update, Ensure)  #135 (line in Coconut source)
    _coconut_union_Callback.__union__ = _coconut_union_Callback  #135 (line in Coconut source)
    Callback = _coconut_union_Callback  #135 (line in Coconut source)

class Command(_coconut.typing.NamedTuple("Command", [("commandGen", '_coconut.typing.Callable[[T.Any], Maybe[Gen[T.Any]]]'), ("commandExecute", '_coconut.typing.Callable[[T.Any], _coconut.typing.Union[PropertyT[T.Any, T.Any], IO[T.Any]]]'), ("commandCallbacks", '_coconut.typing.Sequence[Callback]')])):  #148 (line in Coconut source)
    """
    data Command gen m state = Command
      { commandGen :: state Symbolic -> Maybe (gen (input Symbolic))
      , commandExecute :: input Concrete -> m output
      , commandCallbacks :: [Callback input output state] }
    -- commandGen gives Nothing if the command can't be used in the state
    """  #159 (line in Coconut source)


    __slots__ = ()  #148 (line in Coconut source)
    _coconut_is_data = True  #148 (line in Coconut source)
    __match_args__ = ('commandGen', 'commandExecute', 'commandCallbacks')  #148 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #148 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #148 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #148 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #148 (line in Coconut source)
    def __eq__(self, other):  #148 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #148 (line in Coconut source)
    def __hash__(self):  #148 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #148 (line in Coconut source)
    if not TYPE_CHECKING:  #148 (line in Coconut source)
        commandGen: _coconut.typing.Callable[[T.Any], Maybe[Gen[T.Any]]]  #148 (line in Coconut source)
        commandExecute: _coconut.typing.Callable[[T.Any], _coconut.typing.Union[PropertyT[T.Any, T.Any], IO[T.Any]]]  #148 (line in Coconut source)
        commandCallbacks: _coconut.typing.Sequence[Callback]  #148 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #148 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #148 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #148 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #148 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #148 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (commandGen, commandExecute, commandCallbacks,) = _coconut.data_field_getters(3)  #148 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #148 (line in Coconut source)
    def __new__(cls,  #148 (line in Coconut source)
        commandGen: _coconut.typing.Callable[[T.Any], Maybe[Gen[T.Any]]],  #149 (line in Coconut source)
        commandExecute: _coconut.typing.Callable[[T.Any], _coconut.typing.Union[PropertyT[T.Any, T.Any], IO[T.Any]]],  #150 (line in Coconut source)
        commandCallbacks: _coconut.typing.Sequence[Callback]=()):  #151 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (commandGen, commandExecute, commandCallbacks))  #148 (line in Coconut source)
    if not TYPE_CHECKING:  #148 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0]}  #148 (line in Coconut source)
        _field_defaults = {"commandCallbacks": __new__.__defaults__[0]}  #148 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('commandGen', 'commandExecute', 'commandCallbacks'))  #148 (line in Coconut source)

class Action(_coconut.typing.NamedTuple("Action", [("actionInput", 'T.Any'), ("actionOutput", 'Symbolic'), ("actionCommand", 'Command')])):  #162 (line in Coconut source)
    """
    data Action m state
    -- a command with its input, and a name for its output
    """  #166 (line in Coconut source)
    __slots__ = ()  #162 (line in Coconut source)
    _coconut_is_data = True  #162 (line in Coconut source)
    __match_args__ = ('actionInput', 'actionOutput', 'actionCommand')  #162 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #162 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #162 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #162 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #162 (line in Coconut source)
    def __eq__(self, other):  #162 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #162 (line in Coconut source)
    def __hash__(self):  #162 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #162 (line in Coconut source)
    if not TYPE_CHECKING:  #162 (line in Coconut source)
        actionInput: T.Any  #162 (line in Coconut source)
        actionOutput: Symbolic  #162 (line in Coconut source)
        actionCommand: Command  #162 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #162 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #162 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #162 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #162 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #162 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (actionInput, actionOutput, actionCommand,) = _coconut.data_field_getters(3)  #162 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #162 (line in Coconut source)

    def __show__(self) -> str:  #167 (line in Coconut source)
        return "\n".join(_action_lines(self))  #167 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('actionInput', 'actionOutput', 'actionCommand'))  #167 (line in Coconut source)

def _is_allowed(command: Command, state: T.Any, input_: T.Any) -> bool:  #170 (line in Coconut source)
    return all((c.func(state, input_) for c in command.commandCallbacks if (isinstance)(c, Require)))  #171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_allowed)  #170 (line in Coconut source)


def _updated(command: Command, state: T.Any, input_: T.Any, output: Var[T.Any]) -> T.Any:  #174 (line in Coconut source)
    return reduce(  #175 (line in Coconut source)
        lambda s, c: c.func(s, input_, output), [c for c in command.commandCallbacks if (isinstance)(c, Update)], state)  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_updated)  #174 (line in Coconut source)


def _ensured(command: Command, before: T.Any, after: T.Any, input_: T.Any, output: T.Any) -> PropertyT[T.Any, T.Any]:  #180 (line in Coconut source)
    return (reduce)(  #181 (line in Coconut source)
        lambda acc, func: acc.__bind__(lambda _: func(before, after, input_, output)),  #182 (line in Coconut source)
        [c.func for c in command.commandCallbacks if (isinstance)(c, Ensure)]  #181 (line in Coconut source)
        , success)  #182 (line in Coconut source)


# Generating actions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ensured)  #180 (line in Coconut source)


class _Context(_coconut.typing.NamedTuple("_Context", [("state", 'T.Any'), ("known", 'frozenset[int]')])):  #189 (line in Coconut source)
    """The model's state, and which outputs there are so far."""  #190 (line in Coconut source)

    __slots__ = ()  #189 (line in Coconut source)
    _coconut_is_data = True  #189 (line in Coconut source)
    __match_args__ = ('state', 'known')  #189 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #189 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #189 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #189 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #189 (line in Coconut source)
    def __eq__(self, other):  #189 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #189 (line in Coconut source)
    def __hash__(self):  #189 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #189 (line in Coconut source)
    if not TYPE_CHECKING:  #189 (line in Coconut source)
        state: T.Any  #189 (line in Coconut source)
        known: frozenset[int]  #189 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #189 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #189 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #189 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #189 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #189 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (state, known,) = _coconut.data_field_getters(2)  #189 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #189 (line in Coconut source)

    def after(self, action: Action) -> _Context:  #192 (line in Coconut source)
        return _Context(  #193 (line in Coconut source)
            _updated(action.actionCommand, self.state, action.actionInput, Var(action.actionOutput)),  #194 (line in Coconut source)
            self.known | {action.actionOutput.name})  #195 (line in Coconut source)


    @_coconut_tco  #198 (line in Coconut source)
    def allows(self, action: Action) -> bool:  #198 (line in Coconut source)
        if TYPE_CHECKING:  #199 (line in Coconut source)
            return variables(action.actionInput) <= self.known and _is_allowed(  #199 (line in Coconut source)
                action.actionCommand, self.state, action.actionInput)  #200 (line in Coconut source)
        else:  #199 (line in Coconut source)
            _coconut_tail_operand_0 = variables(action.actionInput) <= self.known  #199 (line in Coconut source)
            if not _coconut_tail_operand_0:  #199 (line in Coconut source)
                return _coconut_tail_operand_0  #199 (line in Coconut source)
            return _coconut_tail_call_of(_is_allowed)(  #199 (line in Coconut source)
                action.actionCommand, self.state, action.actionInput)  #200 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('state', 'known'))  #199 (line in Coconut source)

@_coconut_tco  #204 (line in Coconut source)
def _gen_action(commands: _coconut.typing.Sequence[Command], context: _Context) -> Gen[Action]:  #204 (line in Coconut source)
    """Any action that's allowed."""  #205 (line in Coconut source)
    usable = [  #206 (line in Coconut source)
        (command, g.x) for command in commands for g in [command.commandGen(context.state),] if (isinstance)(g, Just)]  #207 (line in Coconut source)
    output = Symbolic(max(context.known, default=-1) + 1)  #209 (line in Coconut source)
    if TYPE_CHECKING:  #210 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(g.__fmap__(  #210 (line in Coconut source)
            lambda input_: Just(Action(input_, output, command)) if _is_allowed(command, context.state, input_) else nothing)) for  #211 (line in Coconut source)
            [command, g] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #210 (line in Coconut source)
    else:  #210 (line in Coconut source)
        @_coconut_tco  #210 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #210 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #210 (line in Coconut source)
            _coconut_match_check_3 = False  #210 (line in Coconut source)
            if TYPE_CHECKING:  #210 (line in Coconut source)
                _coconut_match_set_name_command = _coconut_sentinel  #210 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_sentinel  #210 (line in Coconut source)
                command = _coconut_sentinel  #210 (line in Coconut source)
                g = _coconut_sentinel  #210 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #210 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #210 (line in Coconut source)
            if _coconut_match_args_len == 1:  #210 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0]  #210 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_24, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_24, _coconut.list) or _coconut.isinstance(_coconut_match_temp_24, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_24) == 2):  #210 (line in Coconut source)
                    _coconut_match_set_name_command = _coconut_match_temp_24[0]  #210 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_24[1]  #210 (line in Coconut source)
                    if not _coconut_match_kwargs:  #210 (line in Coconut source)
                        _coconut_match_check_3 = True  #210 (line in Coconut source)
            if _coconut_match_check_3:  #210 (line in Coconut source)
                command = _coconut_match_set_name_command  #210 (line in Coconut source)
                g = _coconut_match_set_name_g  #210 (line in Coconut source)
            if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_24, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_24, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_24, _coconut.str_like_types)):  #210 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'return just(element_(usable).__bind__(def ((command, g)) => g.__fmap__(\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #210 (line in Coconut source)
            if _coconut_match_check_3 is False:  #210 (line in Coconut source)
                raise _coconut_FunctionMatchError('return just(element_(usable).__bind__(def ((command, g)) => g.__fmap__(', _coconut_match_args, _coconut_match_kwargs)  #210 (line in Coconut source)
            return _coconut_tail_call_of(g.__fmap__)(  #210 (line in Coconut source)
                lambda input_: Just(Action(input_, output, command)) if _is_allowed(command, context.state, input_) else nothing)  #211 (line in Coconut source)

    return _coconut_tail_call_of(just)(element_(usable).__bind__(((lambda _coconut_lambda_arg_0: ([(g.__fmap__(  #210 (line in Coconut source)
        lambda input_: Just(Action(input_, output, command)) if _is_allowed(command, context.state, input_) else nothing)) for  #211 (line in Coconut source)
        [command, g] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)))  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_gen_action)  #204 (line in Coconut source)


@_coconut_tco  #215 (line in Coconut source)
def _gen_frozen(n: int, commands: _coconut.typing.Sequence[Command], context: _Context, done: T.Any) -> Gen[T.Any]:  #215 (line in Coconut source)
    """n actions, each allowed after the ones before it, as generators that only shrink."""  #216 (line in Coconut source)
    if TYPE_CHECKING:  #217 (line in Coconut source)
        _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(_gen_frozen(n - 1, commands, context.after(action), (frozen, done))) for [action, frozen] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #218 (line in Coconut source)
    else:  #217 (line in Coconut source)
        @_coconut_tco  #217 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #217 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #217 (line in Coconut source)
            _coconut_match_check_4 = False  #217 (line in Coconut source)
            if TYPE_CHECKING:  #217 (line in Coconut source)
                _coconut_match_set_name_action = _coconut_sentinel  #217 (line in Coconut source)
                _coconut_match_set_name_frozen = _coconut_sentinel  #217 (line in Coconut source)
                action = _coconut_sentinel  #217 (line in Coconut source)
                frozen = _coconut_sentinel  #217 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #218 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #217 (line in Coconut source)
            if _coconut_match_args_len == 1:  #217 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0]  #217 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_25, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_25, _coconut.list) or _coconut.isinstance(_coconut_match_temp_25, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_25) == 2):  #217 (line in Coconut source)
                    _coconut_match_set_name_action = _coconut_match_temp_25[0]  #217 (line in Coconut source)
                    _coconut_match_set_name_frozen = _coconut_match_temp_25[1]  #217 (line in Coconut source)
                    if not _coconut_match_kwargs:  #217 (line in Coconut source)
                        _coconut_match_check_4 = True  #217 (line in Coconut source)
            if _coconut_match_check_4:  #217 (line in Coconut source)
                action = _coconut_match_set_name_action  #217 (line in Coconut source)
                frozen = _coconut_match_set_name_frozen  #217 (line in Coconut source)
            if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_25, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_25, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_25, _coconut.str_like_types)):  #217 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((action, frozen)) => _gen_frozen(n - 1, commands, context.after(action), (frozen, done))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #217 (line in Coconut source)
            if _coconut_match_check_4 is False:  #217 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((action, frozen)) => _gen_frozen(n - 1, commands, context.after(action), (frozen, done))', _coconut_match_args, _coconut_match_kwargs)  #217 (line in Coconut source)
            return _coconut_tail_call_of(_gen_frozen)(n - 1, commands, context.after(action), (frozen, done))  #218 (line in Coconut source)

    if n <= 0:  #217 (line in Coconut source)
        return _coconut_tail_call_of(GenT.__pure__)(_reversed_stack(done))  #217 (line in Coconut source)
    return _coconut_tail_call_of(freeze(_gen_action(commands, context)).__bind__)(  #217 (line in Coconut source)
        ((lambda _coconut_lambda_arg_0: ([(_gen_frozen(n - 1, commands, context.after(action), (frozen, done))) for [action, frozen] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1))  #218 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_gen_frozen)  #215 (line in Coconut source)


def _reversed_stack(stack: T.Any) -> T.List[T.Any]:  #222 (line in Coconut source)
    return ((list)((map)(_coconut.operator.itemgetter((0)), (takewhile)(((lambda _: _ != ()) if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: _ != ())), iterate(_coconut.operator.itemgetter((1)), stack)))))[::-1]  #223 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reversed_stack)  #222 (line in Coconut source)


@_coconut_tco  #226 (line in Coconut source)
def _gen_actions(r: Range[int], commands: _coconut.typing.Sequence[Command], context: _Context) -> Gen[(_coconut.typing.Tuple[T.List[Action], _Context])]:  #226 (line in Coconut source)
    return _coconut_tail_call_of(sized(lambda size: ensure(  #227 (line in Coconut source)
        (lambda actions: len(actions) >= lowerBound(size, r)),  #228 (line in Coconut source)
        integral_(r).__bind__(lambda n: _gen_frozen(n, commands, context, ())).__bind__(  #229 (line in Coconut source)
            lambda gens: GenT(_P.Collect([g.program for g in gens], _Tree.interleave)))  #230 (line in Coconut source)
        )).__fmap__)(lambda actions: _drop_invalid(actions, context))  #232 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_gen_actions)  #226 (line in Coconut source)


def _drop_invalid(actions: T.List[Action], context: _Context) -> (_coconut.typing.Tuple[T.List[Action], _Context]):  #235 (line in Coconut source)
    """Leaves out the actions that aren't allowed any more, now that some before them are gone."""  #236 (line in Coconut source)
    contexts = (list)(scan(lambda acc, action: acc.after(action) if acc.allows(action) else acc, actions, context))  #237 (line in Coconut source)
    return ([action for action, before in zip(actions, contexts) if before.allows(action)], contexts[-1])  #238 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_drop_invalid)  #235 (line in Coconut source)


class Sequential(_coconut.typing.NamedTuple("Sequential", [("sequentialActions", 'T.List[Action]')]), ShownLater):  #241 (line in Coconut source)
    """
    newtype Sequential m state = Sequential {sequentialActions :: [Action m state]}
    """  #244 (line in Coconut source)
    __slots__ = ()  #241 (line in Coconut source)
    _coconut_is_data = True  #241 (line in Coconut source)
    __match_args__ = ('sequentialActions',)  #241 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #241 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #241 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #241 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #241 (line in Coconut source)
    def __eq__(self, other):  #241 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #241 (line in Coconut source)
    def __hash__(self):  #241 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #241 (line in Coconut source)
    if not TYPE_CHECKING:  #241 (line in Coconut source)
        sequentialActions: T.List[Action]  #241 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #241 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #241 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #241 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #241 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #241 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (sequentialActions,) = _coconut.data_field_getters(1)  #241 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #241 (line in Coconut source)

    def __show__(self) -> str:  #245 (line in Coconut source)
        return "\n".join(_all_lines(_action_lines, self.sequentialActions))  #245 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('sequentialActions',))  #245 (line in Coconut source)

class Parallel(_coconut.typing.NamedTuple("Parallel", [("parallelPrefix", 'T.List[Action]'), ("parallelBranch1", 'T.List[Action]'), ("parallelBranch2", 'T.List[Action]')]),  #248 (line in Coconut source)
    ShownLater):  #250 (line in Coconut source)
    """
    data Parallel m state = Parallel {parallelPrefix, parallelBranch1, parallelBranch2 :: [Action m state]}
    """  #253 (line in Coconut source)
    __slots__ = ()  #248 (line in Coconut source)
    _coconut_is_data = True  #248 (line in Coconut source)
    __match_args__ = ('parallelPrefix', 'parallelBranch1', 'parallelBranch2')  #248 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #248 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #248 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #248 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #248 (line in Coconut source)
    def __eq__(self, other):  #248 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #248 (line in Coconut source)
    def __hash__(self):  #248 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #248 (line in Coconut source)
    if not TYPE_CHECKING:  #248 (line in Coconut source)
        parallelPrefix: T.List[Action]  #248 (line in Coconut source)
        parallelBranch1: T.List[Action]  #248 (line in Coconut source)
        parallelBranch2: T.List[Action]  #248 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #248 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #248 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #248 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #248 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #248 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (parallelPrefix, parallelBranch1, parallelBranch2,) = _coconut.data_field_getters(3)  #248 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #248 (line in Coconut source)

    @_coconut_tco  #254 (line in Coconut source)
    def __show__(self) -> str:  #254 (line in Coconut source)
        return _coconut_tail_call_of(_render_parallel)(_action_lines, self)  #254 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('parallelPrefix', 'parallelBranch1', 'parallelBranch2'))  #254 (line in Coconut source)

@_coconut_tco  #257 (line in Coconut source)
def sequential(r: Range[int], initial: T.Any, commands: _coconut.typing.Sequence[Command]) -> Gen[Sequential]:  #257 (line in Coconut source)
    """
    sequential
        :: (MonadGen gen, MonadTest m)
        => Range Int -> (forall v. state v) -> [Command gen m state] -> gen (Sequential m state)
    -- a list of actions, from the model's initial state
    """  #263 (line in Coconut source)
    if TYPE_CHECKING:  #264 (line in Coconut source)
        _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([(Sequential(actions)) for [actions, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #264 (line in Coconut source)
    else:  #264 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #264 (line in Coconut source)
        def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #264 (line in Coconut source)
            _coconut_match_check_5 = False  #264 (line in Coconut source)
            if TYPE_CHECKING:  #264 (line in Coconut source)
                _coconut_match_set_name_actions = _coconut_sentinel  #264 (line in Coconut source)
                actions = _coconut_sentinel  #264 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #264 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #264 (line in Coconut source)
            if _coconut_match_args_len == 1:  #264 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0]  #264 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_26, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_26, _coconut.list) or _coconut.isinstance(_coconut_match_temp_26, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_26) == 2):  #264 (line in Coconut source)
                    _coconut_match_set_name_actions = _coconut_match_temp_26[0]  #264 (line in Coconut source)
                    if not _coconut_match_kwargs:  #264 (line in Coconut source)
                        _coconut_match_check_5 = True  #264 (line in Coconut source)
            if _coconut_match_check_5:  #264 (line in Coconut source)
                actions = _coconut_match_set_name_actions  #264 (line in Coconut source)
            if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_26, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_26, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_26, _coconut.str_like_types)):  #264 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'_gen_actions(r, commands, _Context(initial, frozenset())).__fmap__(def ((actions, _)) => Sequential(actions))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #264 (line in Coconut source)
            if _coconut_match_check_5 is False:  #264 (line in Coconut source)
                raise _coconut_FunctionMatchError('_gen_actions(r, commands, _Context(initial, frozenset())).__fmap__(def ((actions, _)) => Sequential(actions))', _coconut_match_args, _coconut_match_kwargs)  #264 (line in Coconut source)
            return Sequential(actions)  #264 (line in Coconut source)

    return _coconut_tail_call_of(_gen_actions(r, commands, _Context(initial, frozenset())).__fmap__)(((lambda _coconut_lambda_arg_0: ([(Sequential(actions)) for [actions, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2))  #264 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sequential)  #257 (line in Coconut source)


@_coconut_tco  #267 (line in Coconut source)
def parallel(prefix: Range[int], branch: Range[int], initial: T.Any, commands: _coconut.typing.Sequence[Command]) -> Gen[Parallel]:  #267 (line in Coconut source)
    """
    parallel
        :: (MonadGen gen, MonadTest m)
        => Range Int -> Range Int -> (forall v. state v) -> [Command gen m state] -> gen (Parallel m state)
    -- a list of actions to start with, and two to run at the same time
    """  #273 (line in Coconut source)
    @_coconut_tco  #274 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #274 (line in Coconut source)
    def _coconut_lambda_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #274 (line in Coconut source)
        _coconut_match_check_6 = False  #274 (line in Coconut source)
        if TYPE_CHECKING:  #274 (line in Coconut source)
            _coconut_match_set_name_start = _coconut_sentinel  #274 (line in Coconut source)
            _coconut_match_set_name_context = _coconut_sentinel  #274 (line in Coconut source)
            start = _coconut_sentinel  #274 (line in Coconut source)
            context = _coconut_sentinel  #274 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #274 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #274 (line in Coconut source)
        if _coconut_match_args_len == 1:  #274 (line in Coconut source)
            _coconut_match_temp_27 = _coconut_match_args[0]  #274 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_27, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_27, _coconut.list) or _coconut.isinstance(_coconut_match_temp_27, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_27) == 2):  #274 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_match_temp_27[0]  #274 (line in Coconut source)
                _coconut_match_set_name_context = _coconut_match_temp_27[1]  #274 (line in Coconut source)
                if not _coconut_match_kwargs:  #274 (line in Coconut source)
                    _coconut_match_check_6 = True  #274 (line in Coconut source)
        if _coconut_match_check_6:  #274 (line in Coconut source)
            start = _coconut_match_set_name_start  #274 (line in Coconut source)
            context = _coconut_match_set_name_context  #274 (line in Coconut source)
        if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_27, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_27, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_27, _coconut.str_like_types)):  #274 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((start, context)) => _gen_actions(branch, commands, context).__bind__(\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #274 (line in Coconut source)
        if _coconut_match_check_6 is False:  #274 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((start, context)) => _gen_actions(branch, commands, context).__bind__(', _coconut_match_args, _coconut_match_kwargs)  #274 (line in Coconut source)
        @_coconut_tco  #274 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #274 (line in Coconut source)
        def _coconut_lambda_4(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #274 (line in Coconut source)
            _coconut_match_check_7 = False  #274 (line in Coconut source)
            if TYPE_CHECKING:  #274 (line in Coconut source)
                _coconut_match_set_name_branch1 = _coconut_sentinel  #274 (line in Coconut source)
                _coconut_match_set_name_after1 = _coconut_sentinel  #274 (line in Coconut source)
                branch1 = _coconut_sentinel  #274 (line in Coconut source)
                after1 = _coconut_sentinel  #274 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #274 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #274 (line in Coconut source)
            if _coconut_match_args_len == 1:  #274 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0]  #274 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_28, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_28, _coconut.list) or _coconut.isinstance(_coconut_match_temp_28, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_28) == 2):  #274 (line in Coconut source)
                    _coconut_match_set_name_branch1 = _coconut_match_temp_28[0]  #274 (line in Coconut source)
                    _coconut_match_set_name_after1 = _coconut_match_temp_28[1]  #274 (line in Coconut source)
                    if not _coconut_match_kwargs:  #274 (line in Coconut source)
                        _coconut_match_check_7 = True  #274 (line in Coconut source)
            if _coconut_match_check_7:  #274 (line in Coconut source)
                branch1 = _coconut_match_set_name_branch1  #274 (line in Coconut source)
                after1 = _coconut_match_set_name_after1  #274 (line in Coconut source)
            if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_28, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_28, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_28, _coconut.str_like_types)):  #274 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((branch1, after1)) => _gen_actions(branch, commands, context._replace(known=after1.known)).__fmap__(\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #274 (line in Coconut source)
            if _coconut_match_check_7 is False:  #274 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((branch1, after1)) => _gen_actions(branch, commands, context._replace(known=after1.known)).__fmap__(', _coconut_match_args, _coconut_match_kwargs)  #274 (line in Coconut source)
            if TYPE_CHECKING:  #274 (line in Coconut source)
                _coconut_lambda_5 = (lambda _coconut_lambda_arg_0: ([(Parallel(start, branch1, branch2)) for [branch2, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #277 (line in Coconut source)
            else:  #274 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #274 (line in Coconut source)
                def _coconut_lambda_5(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #274 (line in Coconut source)
                    _coconut_match_check_8 = False  #274 (line in Coconut source)
                    if TYPE_CHECKING:  #274 (line in Coconut source)
                        _coconut_match_set_name_branch2 = _coconut_sentinel  #274 (line in Coconut source)
                        branch2 = _coconut_sentinel  #274 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #277 (line in Coconut source)

                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #274 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #274 (line in Coconut source)
                        _coconut_match_temp_29 = _coconut_match_args[0]  #274 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_29, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_29, _coconut.list) or _coconut.isinstance(_coconut_match_temp_29, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_29) == 2):  #274 (line in Coconut source)
                            _coconut_match_set_name_branch2 = _coconut_match_temp_29[0]  #274 (line in Coconut source)
                            if not _coconut_match_kwargs:  #274 (line in Coconut source)
                                _coconut_match_check_8 = True  #274 (line in Coconut source)
                    if _coconut_match_check_8:  #274 (line in Coconut source)
                        branch2 = _coconut_match_set_name_branch2  #274 (line in Coconut source)
                    if _coconut_match_check_8 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_29, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_29, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_29, _coconut.str_like_types)):  #274 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((branch2, _)) => Parallel(start, branch1, branch2)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #274 (line in Coconut source)
                    if _coconut_match_check_8 is False:  #274 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((branch2, _)) => Parallel(start, branch1, branch2)', _coconut_match_args, _coconut_match_kwargs)  #274 (line in Coconut source)
                    return Parallel(start, branch1, branch2)  #277 (line in Coconut source)

            return _coconut_tail_call_of(_gen_actions(branch, commands, context._replace(known=after1.known)).__fmap__)(  #276 (line in Coconut source)
                        ((lambda _coconut_lambda_arg_0: ([(Parallel(start, branch1, branch2)) for [branch2, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_5))  #277 (line in Coconut source)

        return _coconut_tail_call_of(_gen_actions(branch, commands, context).__bind__)(_coconut_lambda_4)  #275 (line in Coconut source)

    return _coconut_tail_call_of(_gen_actions(prefix, commands, _Context(initial, frozenset())).__bind__)(_coconut_lambda_3)  #274 (line in Coconut source)


# Showing them:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parallel)  #267 (line in Coconut source)


def _titled(action: Action, shown: str) -> T.List[str]:  #286 (line in Coconut source)
    _coconut_where_title_0 = f"Var {action.actionOutput.name} = "  #288 (line in Coconut source)


    return [(_coconut_where_title_0 if i == 0 else " " * len(_coconut_where_title_0)) + line for i, line in enumerate(shown.split("\n"))]  #287 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_titled)  #286 (line in Coconut source)


@_coconut_tco  #291 (line in Coconut source)
def _action_lines(action: Action) -> T.List[str]:  #291 (line in Coconut source)
    return _coconut_tail_call_of(_titled)(action, showPretty(action.actionInput))  #291 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_action_lines)  #291 (line in Coconut source)


@_coconut_tco  #294 (line in Coconut source)
def _result_lines(env: Environment, action: Action) -> T.List[str]:  #294 (line in Coconut source)
    _coconut_where_name_0 = action.actionOutput.name  #296 (line in Coconut source)


    return _coconut_tail_call_of(_titled)(action, showPretty(env[_coconut_where_name_0]) if _coconut_where_name_0 in env else "<<not found in environment>>")  #295 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_result_lines)  #294 (line in Coconut source)


def _all_lines(render: _coconut.typing.Callable[[Action], T.List[str]], actions: _coconut.typing.Sequence[Action]) -> T.List[str]:  #299 (line in Coconut source)
    return [line for action in actions for line in render(action)]  #300 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all_lines)  #299 (line in Coconut source)


def _render_parallel(render: _coconut.typing.Callable[[Action], T.List[str]], p: Parallel) -> str:  #303 (line in Coconut source)
    return "\n".join([  #304 (line in Coconut source)
        "━━━ Prefix ━━━", *_all_lines(render, p.parallelPrefix),  #305 (line in Coconut source)
        "", "━━━ Branch 1 ━━━", *_all_lines(render, p.parallelBranch1),  #306 (line in Coconut source)
        "", "━━━ Branch 2 ━━━", *_all_lines(render, p.parallelBranch2)])  #307 (line in Coconut source)


# Running them:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_render_parallel)  #303 (line in Coconut source)


class _Check(_coconut.typing.NamedTuple("_Check", [("command", 'Command'), ("input_", 'T.Any'), ("output", 'T.Any')])):  #314 (line in Coconut source)
    """What an action did, to check against the model."""  #315 (line in Coconut source)

    __slots__ = ()  #314 (line in Coconut source)
    _coconut_is_data = True  #314 (line in Coconut source)
    __match_args__ = ('command', 'input_', 'output')  #314 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #314 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #314 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #314 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #314 (line in Coconut source)
    def __eq__(self, other):  #314 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #314 (line in Coconut source)
    def __hash__(self):  #314 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #314 (line in Coconut source)
    if not TYPE_CHECKING:  #314 (line in Coconut source)
        command: Command  #314 (line in Coconut source)
        input_: T.Any  #314 (line in Coconut source)
        output: T.Any  #314 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #314 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #314 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #314 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #314 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #314 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (command, input_, output,) = _coconut.data_field_getters(3)  #314 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #314 (line in Coconut source)

    @_coconut_tco  #317 (line in Coconut source)
    def update(self, state: T.Any) -> T.Any:  #317 (line in Coconut source)
        return _coconut_tail_call_of(_updated)(self.command, state, self.input_, Var(Concrete(self.output)))  #317 (line in Coconut source)


    @_coconut_tco  #319 (line in Coconut source)
    def ensure(self, before: T.Any, after: T.Any) -> PropertyT[T.Any, T.Any]:  #319 (line in Coconut source)
        return _coconut_tail_call_of(_ensured)(self.command, before, after, self.input_, self.output)  #320 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('command', 'input_', 'output'))  #320 (line in Coconut source)

if TYPE_CHECKING:  #323 (line in Coconut source)
    @_coconut_tco  #323 (line in Coconut source)
    def _as_test(m: T.Any) -> PropertyT[T.Any, T.Any]:  #323 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #323 (line in Coconut source)
else:  #323 (line in Coconut source)
    @_coconut_tco  #323 (line in Coconut source)
    @_coconut_match_params('0 m', {"m": 'T.Any', "return": 'PropertyT[T.Any, T.Any]'})  #324 (line in Coconut source)
    def _as_test(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #323 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #323 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #323 (line in Coconut source)

        if TYPE_CHECKING:  #323 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #323 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #323 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #323 (line in Coconut source)
        if not _coconut_match_check_9:  #325 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #325 (line in Coconut source)
            if TYPE_CHECKING:  #325 (line in Coconut source)
                _coconut_match_set_name_io = _coconut_sentinel  #325 (line in Coconut source)
                io = _coconut_sentinel  #325 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("io" in _coconut_match_kwargs)):  #325 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("io")  #325 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_30, IO):  #325 (line in Coconut source)
                    _coconut_match_set_name_io = _coconut_match_temp_30  #325 (line in Coconut source)
                    if not _coconut_match_kwargs:  #325 (line in Coconut source)
                        _coconut_match_check_9 = True  #325 (line in Coconut source)
            if _coconut_match_check_9:  #325 (line in Coconut source)
                io = _coconut_match_set_name_io  #325 (line in Coconut source)

                return _coconut_tail_call_of(PropertyT.__liftIO__)(io)  #325 (line in Coconut source)

        if not _coconut_match_check_9:  #326 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #326 (line in Coconut source)
            if TYPE_CHECKING:  #326 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #326 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #326 (line in Coconut source)
                m = _coconut_sentinel  #326 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)):  #326 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #326 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_31  #326 (line in Coconut source)
                if not _coconut_match_kwargs:  #326 (line in Coconut source)
                    _coconut_match_check_9 = True  #326 (line in Coconut source)
            if _coconut_match_check_9:  #326 (line in Coconut source)
                m = _coconut_match_set_name_m  #326 (line in Coconut source)

                return _coconut_tail_call_of(asPropertyT)(m)  #326 (line in Coconut source)



        if _coconut_match_check_9 is False:  #323 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _as_test:', _coconut_match_args, _coconut_match_kwargs)  #323 (line in Coconut source)




@_coconut_tco  #329 (line in Coconut source)
def _execute(site: _coconut.typing.Optional[Span], env: Environment, action: Action) -> PropertyT[T.Any, (_coconut.typing.Tuple[_Check, Environment])]:  #329 (line in Coconut source)
    missing = variables(action.actionInput) - env.keys()  #330 (line in Coconut source)
    if missing:  #331 (line in Coconut source)
        return _coconut_tail_call_of(_fail_at)(site, f"Var {min(missing)} is used, but the action that gives it wasn't run")  #332 (line in Coconut source)
    input_ = reify(env, action.actionInput)  #333 (line in Coconut source)
    return _coconut_tail_call_of(_as_test(action.actionCommand.commandExecute(input_)).__fmap__)(lambda output: (  #334 (line in Coconut source)
        _Check(action.actionCommand, input_, output), {**env, action.actionOutput.name: output}))  #335 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_execute)  #329 (line in Coconut source)


@_coconut_tco  #339 (line in Coconut source)
def _execute_checking(  #339 (line in Coconut source)
    site: _coconut.typing.Optional[Span], state: T.Any, env: Environment, actions: _coconut.typing.Sequence[Action]  #340 (line in Coconut source)
    ) -> PropertyT[T.Any, (_coconut.typing.Tuple[T.Any, Environment])]:  #341 (line in Coconut source)
    """Runs actions one at a time, checking each."""  #342 (line in Coconut source)
    if TYPE_CHECKING:  #343 (line in Coconut source)
        _coconut_lambda_6 = (lambda _coconut_lambda_arg_0: ([(_checked(check, state).__bind__(  #344 (line in Coconut source)
                lambda after: _execute_checking(site, after, new_env, actions[1:]))) for  #345 (line in Coconut source)
            [check, new_env] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #344 (line in Coconut source)
    else:  #343 (line in Coconut source)
        @_coconut_tco  #343 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #343 (line in Coconut source)
        def _coconut_lambda_6(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #343 (line in Coconut source)
            _coconut_match_check_10 = False  #343 (line in Coconut source)
            if TYPE_CHECKING:  #343 (line in Coconut source)
                _coconut_match_set_name_check = _coconut_sentinel  #343 (line in Coconut source)
                _coconut_match_set_name_new_env = _coconut_sentinel  #343 (line in Coconut source)
                check = _coconut_sentinel  #343 (line in Coconut source)
                new_env = _coconut_sentinel  #343 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #344 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #343 (line in Coconut source)
            if _coconut_match_args_len == 1:  #343 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0]  #343 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_32, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_32, _coconut.list) or _coconut.isinstance(_coconut_match_temp_32, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_32) == 2):  #343 (line in Coconut source)
                    _coconut_match_set_name_check = _coconut_match_temp_32[0]  #343 (line in Coconut source)
                    _coconut_match_set_name_new_env = _coconut_match_temp_32[1]  #343 (line in Coconut source)
                    if not _coconut_match_kwargs:  #343 (line in Coconut source)
                        _coconut_match_check_10 = True  #343 (line in Coconut source)
            if _coconut_match_check_10:  #343 (line in Coconut source)
                check = _coconut_match_set_name_check  #343 (line in Coconut source)
                new_env = _coconut_match_set_name_new_env  #343 (line in Coconut source)
            if _coconut_match_check_10 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_32, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_32, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_32, _coconut.str_like_types)):  #343 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((check, new_env)) => _checked(check, state).__bind__(\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #343 (line in Coconut source)
            if _coconut_match_check_10 is False:  #343 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((check, new_env)) => _checked(check, state).__bind__(', _coconut_match_args, _coconut_match_kwargs)  #343 (line in Coconut source)
            return _coconut_tail_call_of(_checked(check, state).__bind__)(  #344 (line in Coconut source)
                    lambda after: _execute_checking(site, after, new_env, actions[1:]))  #345 (line in Coconut source)

    if not actions:  #343 (line in Coconut source)
        return _coconut_tail_call_of(PropertyT.__pure__)((state, env))  #343 (line in Coconut source)
    return _coconut_tail_call_of(_execute(site, env, actions[0]).__bind__)(  #343 (line in Coconut source)
        ((lambda _coconut_lambda_arg_0: ([(_checked(check, state).__bind__(  #344 (line in Coconut source)
            lambda after: _execute_checking(site, after, new_env, actions[1:]))) for  #345 (line in Coconut source)
        [check, new_env] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_6))  #344 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_execute_checking)  #339 (line in Coconut source)


@_coconut_tco  #350 (line in Coconut source)
def _checked(check: _Check, state: T.Any) -> PropertyT[T.Any, T.Any]:  #350 (line in Coconut source)
    """Checks what an action did, for the state after it."""  #351 (line in Coconut source)
    after = check.update(state)  #352 (line in Coconut source)
    return _coconut_tail_call_of(check.ensure(state, after).__fmap__)(const(after))  #353 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_checked)  #350 (line in Coconut source)


@_coconut_tco  #356 (line in Coconut source)
def _execute_branch(  #356 (line in Coconut source)
    site: _coconut.typing.Optional[Span], env: Environment, actions: _coconut.typing.Sequence[Action], done: T.Tuple[_Check, ...]=()  #357 (line in Coconut source)
    ) -> PropertyT[T.Any, (_coconut.typing.Tuple[T.Tuple[_Check, ...], Environment])]:  #358 (line in Coconut source)
    """Runs actions without checking them, since other ones might have come in between."""  #359 (line in Coconut source)
    if TYPE_CHECKING:  #360 (line in Coconut source)
        _coconut_lambda_7 = (lambda _coconut_lambda_arg_0: ([(_execute_branch(site, new_env, actions[1:], done + (check,))) for [check, new_env] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #361 (line in Coconut source)
    else:  #360 (line in Coconut source)
        @_coconut_tco  #360 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #360 (line in Coconut source)
        def _coconut_lambda_7(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #360 (line in Coconut source)
            _coconut_match_check_11 = False  #360 (line in Coconut source)
            if TYPE_CHECKING:  #360 (line in Coconut source)
                _coconut_match_set_name_check = _coconut_sentinel  #360 (line in Coconut source)
                _coconut_match_set_name_new_env = _coconut_sentinel  #360 (line in Coconut source)
                check = _coconut_sentinel  #360 (line in Coconut source)
                new_env = _coconut_sentinel  #360 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #361 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #360 (line in Coconut source)
            if _coconut_match_args_len == 1:  #360 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0]  #360 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_33, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_33, _coconut.list) or _coconut.isinstance(_coconut_match_temp_33, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_33) == 2):  #360 (line in Coconut source)
                    _coconut_match_set_name_check = _coconut_match_temp_33[0]  #360 (line in Coconut source)
                    _coconut_match_set_name_new_env = _coconut_match_temp_33[1]  #360 (line in Coconut source)
                    if not _coconut_match_kwargs:  #360 (line in Coconut source)
                        _coconut_match_check_11 = True  #360 (line in Coconut source)
            if _coconut_match_check_11:  #360 (line in Coconut source)
                check = _coconut_match_set_name_check  #360 (line in Coconut source)
                new_env = _coconut_match_set_name_new_env  #360 (line in Coconut source)
            if _coconut_match_check_11 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_33, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_33, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_33, _coconut.str_like_types)):  #360 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((check, new_env)) => _execute_branch(site, new_env, actions[1:], done + (check,))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #360 (line in Coconut source)
            if _coconut_match_check_11 is False:  #360 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((check, new_env)) => _execute_branch(site, new_env, actions[1:], done + (check,))', _coconut_match_args, _coconut_match_kwargs)  #360 (line in Coconut source)
            return _coconut_tail_call_of(_execute_branch)(site, new_env, actions[1:], done + (check,))  #361 (line in Coconut source)

    if not actions:  #360 (line in Coconut source)
        return _coconut_tail_call_of(PropertyT.__pure__)((done, env))  #360 (line in Coconut source)
    return _coconut_tail_call_of(_execute(site, env, actions[0]).__bind__)(  #360 (line in Coconut source)
        ((lambda _coconut_lambda_arg_0: ([(_execute_branch(site, new_env, actions[1:], done + (check,))) for [check, new_env] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_7))  #361 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_execute_branch)  #356 (line in Coconut source)


@_coconut_tco  #365 (line in Coconut source)
def _failing_at(site: _coconut.typing.Optional[Span], m: PropertyT[T.Any, T.Any]) -> PropertyT[T.Any, T.Any]:  #365 (line in Coconut source)
    """evalM, for a call at site."""  #366 (line in Coconut source)
    return _coconut_tail_call_of(PropertyT(_P.Try(m.program)).__bind__)(  #367 (line in Coconut source)
        lambda x: PropertyT.__pure__(x.x) if (isinstance)(x, Right) else _fail_at(site, _exception_message(x.x)))  #368 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_failing_at)  #365 (line in Coconut source)


@_coconut_tco  #372 (line in Coconut source)
def executeSequential(initial: T.Any, actions: Sequential) -> PropertyT[T.Any, Unit]:  #372 (line in Coconut source)
    """
    executeSequential
        :: (MonadTest m, MonadCatch m, HasCallStack)
        => (forall v. state v) -> Sequential m state -> m ()
    -- runs the actions, checking that each does what the model says
    """  #378 (line in Coconut source)
    site = getCaller()  #379 (line in Coconut source)
    return _coconut_tail_call_of(_failing_at(site, _execute_checking(site, initial, {}, actions.sequentialActions)).__fmap__)(const(()))  #380 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(executeSequential)  #372 (line in Coconut source)


@_coconut_tco  #383 (line in Coconut source)
def executeParallel(initial: T.Any, p: Parallel) -> PropertyT[T.Any, Unit]:  #383 (line in Coconut source)
    """
    executeParallel
        :: (MonadTest m, MonadCatch m, MonadBaseControl IO m, HasCallStack)
        => (forall v. state v) -> Parallel m state -> m ()
    -- runs the two branches at the same time, in threads, and checks that
    --  there's some order that they could have been run in, one action at a
    --  time, for the model to say that they did the right things
    """  #391 (line in Coconut source)
    site = getCaller()  #392 (line in Coconut source)
    @_coconut_tco  #393 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #393 (line in Coconut source)
    def _coconut_lambda_8(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #393 (line in Coconut source)
        _coconut_match_check_12 = False  #393 (line in Coconut source)
        if TYPE_CHECKING:  #393 (line in Coconut source)
            _coconut_match_set_name_state = _coconut_sentinel  #393 (line in Coconut source)
            _coconut_match_set_name_env = _coconut_sentinel  #393 (line in Coconut source)
            state = _coconut_sentinel  #393 (line in Coconut source)
            env = _coconut_sentinel  #393 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #393 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #393 (line in Coconut source)
        if _coconut_match_args_len == 1:  #393 (line in Coconut source)
            _coconut_match_temp_34 = _coconut_match_args[0]  #393 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_34, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_34, _coconut.list) or _coconut.isinstance(_coconut_match_temp_34, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_34) == 2):  #393 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_temp_34[0]  #393 (line in Coconut source)
                _coconut_match_set_name_env = _coconut_match_temp_34[1]  #393 (line in Coconut source)
                if not _coconut_match_kwargs:  #393 (line in Coconut source)
                    _coconut_match_check_12 = True  #393 (line in Coconut source)
        if _coconut_match_check_12:  #393 (line in Coconut source)
            state = _coconut_match_set_name_state  #393 (line in Coconut source)
            env = _coconut_match_set_name_env  #393 (line in Coconut source)
        if _coconut_match_check_12 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_34, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_34, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_34, _coconut.str_like_types)):  #393 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((state, env)) => _concurrently(\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #393 (line in Coconut source)
        if _coconut_match_check_12 is False:  #393 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((state, env)) => _concurrently(', _coconut_match_args, _coconut_match_kwargs)  #393 (line in Coconut source)
        if TYPE_CHECKING:  #393 (line in Coconut source)
            _coconut_lambda_9 = (  #397 (line in Coconut source)
                lambda _coconut_lambda_arg_0: ([((  #396 (line in Coconut source)
                    _log(Annotation(site, lambda: _render_parallel(_coconut_partial(_result_lines, {**env1, **env2}), p))).__bind__(  #397 (line in Coconut source)
                        lambda _: success if _can_order(state, xs, ys) else _fail_at(site, "no valid interleaving")))) for [_coconut_lambda_arg_0_0, _coconut_lambda_arg_0_1] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for  #398 (line in Coconut source)
                [xs, env1] in ((_coconut_lambda_arg_0_0,) if _coconut.isinstance(_coconut_lambda_arg_0_0, _coconut.abc.Iterable) else ()) for [ys, env2] in ((_coconut_lambda_arg_0_1,) if _coconut.isinstance(_coconut_lambda_arg_0_1, _coconut.abc.Iterable) else ())][0]))  #396 (line in Coconut source)
        else:  #393 (line in Coconut source)
            @_coconut_tco  #393 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #393 (line in Coconut source)
            def _coconut_lambda_9(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #393 (line in Coconut source)
                _coconut_match_check_13 = False  #393 (line in Coconut source)
                if TYPE_CHECKING:  #393 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_sentinel  #393 (line in Coconut source)
                    _coconut_match_set_name_env1 = _coconut_sentinel  #393 (line in Coconut source)
                    _coconut_match_set_name_ys = _coconut_sentinel  #393 (line in Coconut source)
                    _coconut_match_set_name_env2 = _coconut_sentinel  #393 (line in Coconut source)
                    xs = _coconut_sentinel  #393 (line in Coconut source)
                    env1 = _coconut_sentinel  #393 (line in Coconut source)
                    ys = _coconut_sentinel  #393 (line in Coconut source)
                    env2 = _coconut_sentinel  #393 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #393 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #393 (line in Coconut source)
                if _coconut_match_args_len == 1:  #393 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_args[0]  #393 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_35, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_35, _coconut.list) or _coconut.isinstance(_coconut_match_temp_35, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_35) == 2):  #393 (line in Coconut source)
                        _coconut_match_temp_36 = _coconut_match_temp_35[0]  #393 (line in Coconut source)
                        _coconut_match_temp_37 = _coconut_match_temp_35[1]  #393 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_36, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_36, _coconut.list) or _coconut.isinstance(_coconut_match_temp_36, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_36) == 2) and ((_coconut.isinstance(_coconut_match_temp_37, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_37, _coconut.list) or _coconut.isinstance(_coconut_match_temp_37, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_37) == 2):  #393 (line in Coconut source)
                            _coconut_match_set_name_xs = _coconut_match_temp_36[0]  #393 (line in Coconut source)
                            _coconut_match_set_name_env1 = _coconut_match_temp_36[1]  #393 (line in Coconut source)
                            _coconut_match_set_name_ys = _coconut_match_temp_37[0]  #393 (line in Coconut source)
                            _coconut_match_set_name_env2 = _coconut_match_temp_37[1]  #393 (line in Coconut source)
                            if not _coconut_match_kwargs:  #393 (line in Coconut source)
                                _coconut_match_check_13 = True  #393 (line in Coconut source)
                if _coconut_match_check_13:  #393 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #393 (line in Coconut source)
                    env1 = _coconut_match_set_name_env1  #393 (line in Coconut source)
                    ys = _coconut_match_set_name_ys  #393 (line in Coconut source)
                    env2 = _coconut_match_set_name_env2  #393 (line in Coconut source)
                if _coconut_match_check_13 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_35, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_35, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_35, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_36, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_36, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_36, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_37, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_37, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_37, _coconut.str_like_types)):  #393 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \').__bind__(def (((xs, env1), (ys, env2))) => (\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #393 (line in Coconut source)
                if _coconut_match_check_13 is False:  #393 (line in Coconut source)
                    raise _coconut_FunctionMatchError(').__bind__(def (((xs, env1), (ys, env2))) => (', _coconut_match_args, _coconut_match_kwargs)  #393 (line in Coconut source)
                return _coconut_tail_call_of(_log(Annotation(site, lambda: _render_parallel(_coconut_partial(_result_lines, {**env1, **env2}), p))).__bind__)(  #397 (line in Coconut source)
                            lambda _: success if _can_order(state, xs, ys) else _fail_at(site, "no valid interleaving"))  #398 (line in Coconut source)

        return _coconut_tail_call_of(_concurrently(  #394 (line in Coconut source)
                _execute_branch(site, env, p.parallelBranch1), _execute_branch(site, env, p.parallelBranch2)  #395 (line in Coconut source)
            ).__bind__)(((lambda _coconut_lambda_arg_0: ([((  #396 (line in Coconut source)
                _log(Annotation(site, lambda: _render_parallel(_coconut_partial(_result_lines, {**env1, **env2}), p))).__bind__(  #397 (line in Coconut source)
                    lambda _: success if _can_order(state, xs, ys) else _fail_at(site, "no valid interleaving")))) for [_coconut_lambda_arg_0_0, _coconut_lambda_arg_0_1] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for  #398 (line in Coconut source)
            [xs, env1] in ((_coconut_lambda_arg_0_0,) if _coconut.isinstance(_coconut_lambda_arg_0_0, _coconut.abc.Iterable) else ()) for [ys, env2] in ((_coconut_lambda_arg_0_1,) if _coconut.isinstance(_coconut_lambda_arg_0_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_9))  #396 (line in Coconut source)

    return _coconut_tail_call_of(_failing_at)(site, _execute_checking(site, initial, {}, p.parallelPrefix).__bind__(_coconut_lambda_8))  #393 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(executeParallel)  #383 (line in Coconut source)


@_coconut_tco  #404 (line in Coconut source)
def _concurrently(m1: PropertyT[T.Any, T.Any], m2: PropertyT[T.Any, T.Any]) -> PropertyT[T.Any, T.Any]:  #404 (line in Coconut source)
    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #405 (line in Coconut source)
        if TYPE_CHECKING:  #405 (line in Coconut source)
            run = _coconut.typing.cast(_coconut.typing.Any, None)  #405 (line in Coconut source)
        else:  #405 (line in Coconut source)
            try: run = _coconut_lambda_locals_0['run'] if 'run' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #405 (line in Coconut source)
            except _coconut.NameError: pass  #405 (line in Coconut source)
        if TYPE_CHECKING:  #405 (line in Coconut source)
            _coconut_lambda_10 = (lambda _coconut_lambda_arg_0: ([(_both(n1, n2)) for [n1, n2] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #405 (line in Coconut source)
        else:  #405 (line in Coconut source)
            @_coconut_tco  #405 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #405 (line in Coconut source)
            def _coconut_lambda_10(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #405 (line in Coconut source)
                _coconut_match_check_14 = False  #405 (line in Coconut source)
                if TYPE_CHECKING:  #405 (line in Coconut source)
                    _coconut_match_set_name_n1 = _coconut_sentinel  #405 (line in Coconut source)
                    _coconut_match_set_name_n2 = _coconut_sentinel  #405 (line in Coconut source)
                    n1 = _coconut_sentinel  #405 (line in Coconut source)
                    n2 = _coconut_sentinel  #405 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #405 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #405 (line in Coconut source)
                if _coconut_match_args_len == 1:  #405 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_args[0]  #405 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_38, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_38, _coconut.list) or _coconut.isinstance(_coconut_match_temp_38, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_38) == 2):  #405 (line in Coconut source)
                        _coconut_match_set_name_n1 = _coconut_match_temp_38[0]  #405 (line in Coconut source)
                        _coconut_match_set_name_n2 = _coconut_match_temp_38[1]  #405 (line in Coconut source)
                        if not _coconut_match_kwargs:  #405 (line in Coconut source)
                            _coconut_match_check_14 = True  #405 (line in Coconut source)
                if _coconut_match_check_14:  #405 (line in Coconut source)
                    n1 = _coconut_match_set_name_n1  #405 (line in Coconut source)
                    n2 = _coconut_match_set_name_n2  #405 (line in Coconut source)
                if _coconut_match_check_14 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_38, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_38, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_38, _coconut.str_like_types)):  #405 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'PropertyT(_P.Control(run => concurrently(run(m1.program), run(m2.program)).__fmap__(def ((n1, n2)) => _both(n1, n2))))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #405 (line in Coconut source)
                if _coconut_match_check_14 is False:  #405 (line in Coconut source)
                    raise _coconut_FunctionMatchError('PropertyT(_P.Control(run => concurrently(run(m1.program), run(m2.program)).__fmap__(def ((n1, n2)) => _both(n1, n2))))', _coconut_match_args, _coconut_match_kwargs)  #405 (line in Coconut source)
                return _coconut_tail_call_of(_both)(n1, n2)  #405 (line in Coconut source)

        return _coconut_lambda_10  #405 (line in Coconut source)
    return _coconut_tail_call_of(PropertyT)(_P.Control(lambda run: concurrently(run(m1.program), run(m2.program)).__fmap__(((lambda _coconut_lambda_arg_0: ([(_both(n1, n2)) for [n1, n2] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: run, )))))))  #405 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_concurrently)  #404 (line in Coconut source)


if TYPE_CHECKING:  #408 (line in Coconut source)
    @_coconut_tco  #408 (line in Coconut source)
    def _both(n1: _coconut.typing.Optional[_Tree.Node[T.Any]], n2: _coconut.typing.Optional[_Tree.Node[T.Any]]) -> _coconut.typing.Optional[_Tree.Node[T.Any]]:  #408 (line in Coconut source)
        """The results of two tests, if they both passed."""  #408 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #408 (line in Coconut source)
else:  #408 (line in Coconut source)
    @_coconut_tco  #408 (line in Coconut source)
    @_coconut_match_params('0 n1, n2', {"n1": '_coconut.typing.Optional[_Tree.Node[T.Any]]', "n2": '_coconut.typing.Optional[_Tree.Node[T.Any]]', "return": '_coconut.typing.Optional[_Tree.Node[T.Any]]'})  #409 (line in Coconut source)
    def _both(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #408 (line in Coconut source)
        """The results of two tests, if they both passed."""  #408 (line in Coconut source)

        _coconut_match_check_15 = False  # type: _coconut.bool  #408 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #408 (line in Coconut source)

        if TYPE_CHECKING:  #408 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #408 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #408 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #408 (line in Coconut source)
        if not _coconut_match_check_15:  #411 (line in Coconut source)
            if _coconut_match_args_len == 2:  #411 (line in Coconut source)
                if _coconut_match_args[0] is None:  #411 (line in Coconut source)
                    if not _coconut_match_kwargs:  #411 (line in Coconut source)
                        _coconut_match_check_15 = True  #411 (line in Coconut source)
            if _coconut_match_check_15:  #411 (line in Coconut source)

                return None  #411 (line in Coconut source)

        if not _coconut_match_check_15:  #412 (line in Coconut source)
            if TYPE_CHECKING:  #412 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #412 (line in Coconut source)
            if _coconut_match_args_len == 2:  #412 (line in Coconut source)
                if _coconut_match_args[1] is None:  #412 (line in Coconut source)
                    if not _coconut_match_kwargs:  #412 (line in Coconut source)
                        _coconut_match_check_15 = True  #412 (line in Coconut source)
            if _coconut_match_check_15:  #412 (line in Coconut source)

                return None  #412 (line in Coconut source)

        if not _coconut_match_check_15:  #413 (line in Coconut source)
            if TYPE_CHECKING:  #413 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #413 (line in Coconut source)
                _coconut_match_set_name_n1 = _coconut_sentinel  #413 (line in Coconut source)
                n1 = _coconut_sentinel  #413 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("n1" not in _coconut_match_kwargs):  #413 (line in Coconut source)
                _coconut_match_set_name_n1 = _coconut_match_args[0]  #413 (line in Coconut source)
                if not _coconut_match_kwargs:  #413 (line in Coconut source)
                    _coconut_match_check_15 = True  #413 (line in Coconut source)
            if _coconut_match_check_15:  #413 (line in Coconut source)
                n1 = _coconut_match_set_name_n1  #413 (line in Coconut source)
                if (isinstance)(n1.value, _P.Halted):  #413 (line in Coconut source)

                    return n1  #413 (line in Coconut source)
                else:  #413 (line in Coconut source)
                    _coconut_match_check_15 = False  #413 (line in Coconut source)

        if not _coconut_match_check_15:  #414 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #414 (line in Coconut source)
            if TYPE_CHECKING:  #414 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #414 (line in Coconut source)
                _coconut_match_set_name_n2 = _coconut_sentinel  #414 (line in Coconut source)
                n2 = _coconut_sentinel  #414 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("n2" in _coconut_match_kwargs)):  #414 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n2")  #414 (line in Coconut source)
                _coconut_match_set_name_n2 = _coconut_match_temp_39  #414 (line in Coconut source)
                if not _coconut_match_kwargs:  #414 (line in Coconut source)
                    _coconut_match_check_15 = True  #414 (line in Coconut source)
            if _coconut_match_check_15:  #414 (line in Coconut source)
                n2 = _coconut_match_set_name_n2  #414 (line in Coconut source)
                if (isinstance)(n2.value, _P.Halted):  #414 (line in Coconut source)

                    return n2  #414 (line in Coconut source)
                else:  #414 (line in Coconut source)
                    _coconut_match_check_15 = False  #414 (line in Coconut source)

        if not _coconut_match_check_15:  #415 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #415 (line in Coconut source)
            if TYPE_CHECKING:  #415 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #415 (line in Coconut source)
                _coconut_match_set_name_n1 = _coconut_sentinel  #415 (line in Coconut source)
                _coconut_match_set_name_n2 = _coconut_sentinel  #415 (line in Coconut source)
                n1 = _coconut_sentinel  #415 (line in Coconut source)
                n2 = _coconut_sentinel  #415 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("n1" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("n2" in _coconut_match_kwargs)):  #415 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n1")  #415 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n2")  #415 (line in Coconut source)
                _coconut_match_set_name_n1 = _coconut_match_temp_40  #415 (line in Coconut source)
                _coconut_match_set_name_n2 = _coconut_match_temp_41  #415 (line in Coconut source)
                if not _coconut_match_kwargs:  #415 (line in Coconut source)
                    _coconut_match_check_15 = True  #415 (line in Coconut source)
            if _coconut_match_check_15:  #415 (line in Coconut source)
                n1 = _coconut_match_set_name_n1  #415 (line in Coconut source)
                n2 = _coconut_match_set_name_n2  #415 (line in Coconut source)

                return _coconut_tail_call_of(_Tree.Node)((n1.value, n2.value), journal=n1.journal)  #415 (line in Coconut source)



        if _coconut_match_check_15 is False:  #408 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _both:', _coconut_match_args, _coconut_match_kwargs)  #408 (line in Coconut source)




def _passes(m: PropertyT[T.Any, T.Any]) -> bool:  #418 (line in Coconut source)
    """Whether a test without any actions passes."""  #419 (line in Coconut source)
    _coconut_where_node_0 = _P.evaluate(asPropertyT(m).program, 0, _Seed.from_(0))  #421 (line in Coconut source)


    return (isinstance)(_coconut_where_node_0, _Tree.Node) and not (isinstance)(_coconut_where_node_0.value, _P.Halted)  #420 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_passes)  #418 (line in Coconut source)


@_coconut_tco  #424 (line in Coconut source)
def _can_order(state: T.Any, xs: T.Tuple[_Check, ...], ys: T.Tuple[_Check, ...]) -> bool:  #424 (line in Coconut source)
    """Whether some interleaving of xs and ys is right."""  #425 (line in Coconut source)
    if TYPE_CHECKING:  #426 (line in Coconut source)
        return (not (xs or ys)  #427 (line in Coconut source)
            or bool(xs) and _can_start(state, xs[0], (lambda after: _can_order(after, xs[1:], ys)))  #428 (line in Coconut source)
            or bool(ys) and _can_start(state, ys[0], (lambda after: _can_order(after, xs, ys[1:]))))  #429 (line in Coconut source)
    else:  #427 (line in Coconut source)
        if not (xs or ys):  #427 (line in Coconut source)
            return True  #427 (line in Coconut source)
        if bool(xs):  #428 (line in Coconut source)
            _coconut_tail_operand_1 = _can_start(state, xs[0], (lambda after: _can_order(after, xs[1:], ys)))  #428 (line in Coconut source)
            if _coconut_tail_operand_1:  #428 (line in Coconut source)
                return _coconut_tail_operand_1  #428 (line in Coconut source)
        _coconut_tail_operand_1 = bool(ys)  #429 (line in Coconut source)
        if not _coconut_tail_operand_1:  #429 (line in Coconut source)
            return _coconut_tail_operand_1  #429 (line in Coconut source)
        return _coconut_tail_call_of(_can_start)(state, ys[0], (lambda after: _can_order(after, xs, ys[1:])))  #429 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_can_order)  #424 (line in Coconut source)


@_coconut_tco  #433 (line in Coconut source)
def _can_start(state: T.Any, check: _Check, rest: _coconut.typing.Callable[[T.Any], bool]) -> bool:  #433 (line in Coconut source)
    after = check.update(state)  #434 (line in Coconut source)
    if TYPE_CHECKING:  #435 (line in Coconut source)
        return _passes(check.ensure(state, after)) and rest(after)  #435 (line in Coconut source)
    else:  #435 (line in Coconut source)
        _coconut_tail_operand_2 = _passes(check.ensure(state, after))  #435 (line in Coconut source)
        if not _coconut_tail_operand_2:  #435 (line in Coconut source)
            return _coconut_tail_operand_2  #435 (line in Coconut source)
        return _coconut_tail_call_of(rest)(after)  #435 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_can_start)  #433 (line in Coconut source)


__all__ = [  #438 (line in Coconut source)
    "Symbolic",  #439 (line in Coconut source)
    "Concrete",  #440 (line in Coconut source)
    "Var",  #441 (line in Coconut source)
    "Opaque",  #442 (line in Coconut source)
    "concrete",  #443 (line in Coconut source)
    "opaque",  #444 (line in Coconut source)
    "Environment",  #445 (line in Coconut source)
    "mapVars",  #446 (line in Coconut source)
    "variables",  #447 (line in Coconut source)
    "reify",  #448 (line in Coconut source)
    "Callback",  #449 (line in Coconut source)
    "Require",  #450 (line in Coconut source)
    "Update",  #451 (line in Coconut source)
    "Ensure",  #452 (line in Coconut source)
    "Command",  #453 (line in Coconut source)
    "Action",  #454 (line in Coconut source)
    "Sequential",  #455 (line in Coconut source)
    "Parallel",  #456 (line in Coconut source)
    "sequential",  #457 (line in Coconut source)
    "parallel",  #458 (line in Coconut source)
    "executeSequential",  #459 (line in Coconut source)
    "executeParallel"]  #460 (line in Coconut source)
