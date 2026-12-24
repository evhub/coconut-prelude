#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8df516e0

# Compiled with Coconut version 3.4.0-post_dev38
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
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev38', '39', True)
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
from prelude.Hedgehog.Internal.Property import Annotation  #48 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import PropertyT  #48 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import ShownLater  #48 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import asPropertyT  #48 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import success  #48 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import _exception_message  #48 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import _fail_at  #48 (line in Coconut source)
from prelude.Hedgehog.Internal.Property import _log  #48 (line in Coconut source)
from prelude.Hedgehog.Internal.Show import showPretty  #58 (line in Coconut source)
from prelude.Hedgehog.Internal.Source import Span  #59 (line in Coconut source)
from prelude.Hedgehog.Internal.Source import getCaller  #59 (line in Coconut source)
from prelude.Hedgehog.Range import Range  #60 (line in Coconut source)
from prelude.Hedgehog.Range import lowerBound  #60 (line in Coconut source)


# Variables:


class Symbolic(_coconut.typing.NamedTuple("Symbolic", [("name", 'int')])):  #66 (line in Coconut source)
    """
    data Symbolic a = Symbolic Name
    -- the result of an action that hasn't been run
    """  #70 (line in Coconut source)
    __slots__ = ()  #66 (line in Coconut source)
    _coconut_is_data = True  #66 (line in Coconut source)
    __match_args__ = ('name',)  #66 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #66 (line in Coconut source)
    def __eq__(self, other):  #66 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #66 (line in Coconut source)
    def __hash__(self):  #66 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #66 (line in Coconut source)
    if not TYPE_CHECKING:  #66 (line in Coconut source)
        name: int  #66 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #66 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #66 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #66 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #66 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #66 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #66 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #66 (line in Coconut source)

    def __show__(self) -> str:  #71 (line in Coconut source)
        return str(self.name)  #71 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #71 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #74 (line in Coconut source)
if TYPE_CHECKING:  #74 (line in Coconut source)
    class _coconut_data_fields_Concrete(_coconut.typing.Tuple['_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #74 (line in Coconut source)
        __match_args__ = ('value',)  #74 (line in Coconut source)
        def __new__(cls, value: '_coconut_typevar_A_0'):  #74 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #74 (line in Coconut source)
        @_coconut.property  #74 (line in Coconut source)
        def value(self) -> '_coconut_typevar_A_0':  #74 (line in Coconut source)
            raise _coconut.NotImplementedError()  #74 (line in Coconut source)
else:  #74 (line in Coconut source)
    class _coconut_data_fields_Concrete(_coconut.typing.NamedTuple("Concrete", [("value", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #74 (line in Coconut source)
        __slots__ = ()  #74 (line in Coconut source)
class Concrete(_coconut_data_fields_Concrete[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #74 (line in Coconut source)
    """
    newtype Concrete a = Concrete a
    -- the result of one that has
    """  #78 (line in Coconut source)


    __slots__ = ()  #74 (line in Coconut source)
    _coconut_is_data = True  #74 (line in Coconut source)
    __match_args__ = ('value',)  #74 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #74 (line in Coconut source)
    def __eq__(self, other):  #74 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #74 (line in Coconut source)
    def __hash__(self):  #74 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #74 (line in Coconut source)
    if not TYPE_CHECKING:  #74 (line in Coconut source)
        value: _coconut_typevar_A_0  #74 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #74 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #74 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #74 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #74 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #74 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #74 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #74 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value',))  #74 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #81 (line in Coconut source)
if TYPE_CHECKING:  #81 (line in Coconut source)
    class _coconut_data_fields_Var(_coconut.typing.Tuple['_coconut.typing.Union[Symbolic, Concrete[_coconut_typevar_A_1]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #81 (line in Coconut source)
        __match_args__ = ('var',)  #81 (line in Coconut source)
        def __new__(cls, var: '_coconut.typing.Union[Symbolic, Concrete[_coconut_typevar_A_1]]'):  #81 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #81 (line in Coconut source)
        @_coconut.property  #81 (line in Coconut source)
        def var(self) -> '_coconut.typing.Union[Symbolic, Concrete[_coconut_typevar_A_1]]':  #81 (line in Coconut source)
            raise _coconut.NotImplementedError()  #81 (line in Coconut source)
else:  #81 (line in Coconut source)
    class _coconut_data_fields_Var(_coconut.typing.NamedTuple("Var", [("var", '_coconut.typing.Union[Symbolic, Concrete[_coconut_typevar_A_1]]')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #81 (line in Coconut source)
        __slots__ = ()  #81 (line in Coconut source)
class Var(_coconut_data_fields_Var[_coconut_typevar_A_1], _coconut.typing.Generic[_coconut_typevar_A_1]):  #81 (line in Coconut source)
    """
    newtype Var a v = Var (v a)
    -- the result of an action, which might not be known yet
    """  #85 (line in Coconut source)


    __slots__ = ()  #81 (line in Coconut source)
    _coconut_is_data = True  #81 (line in Coconut source)
    __match_args__ = ('var',)  #81 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #81 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #81 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #81 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #81 (line in Coconut source)
    def __eq__(self, other):  #81 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #81 (line in Coconut source)
    def __hash__(self):  #81 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #81 (line in Coconut source)
    if not TYPE_CHECKING:  #81 (line in Coconut source)
        var: _coconut.typing.Union[Symbolic, Concrete[_coconut_typevar_A_1]]  #81 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #81 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #81 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #81 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #81 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #81 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (var,) = _coconut.data_field_getters(1)  #81 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #81 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('var',))  #81 (line in Coconut source)

_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #88 (line in Coconut source)
if TYPE_CHECKING:  #88 (line in Coconut source)
    class _coconut_data_fields_Opaque(_coconut.typing.Tuple['_coconut_typevar_A_2'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_2]):  #88 (line in Coconut source)
        __match_args__ = ('unOpaque',)  #88 (line in Coconut source)
        def __new__(cls, unOpaque: '_coconut_typevar_A_2'):  #88 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #88 (line in Coconut source)
        @_coconut.property  #88 (line in Coconut source)
        def unOpaque(self) -> '_coconut_typevar_A_2':  #88 (line in Coconut source)
            raise _coconut.NotImplementedError()  #88 (line in Coconut source)
else:  #88 (line in Coconut source)
    class _coconut_data_fields_Opaque(_coconut.typing.NamedTuple("Opaque", [("unOpaque", '_coconut_typevar_A_2')]), _coconut.typing.Generic[_coconut_typevar_A_2]):  #88 (line in Coconut source)
        __slots__ = ()  #88 (line in Coconut source)
class Opaque(_coconut_data_fields_Opaque[_coconut_typevar_A_2], _coconut.typing.Generic[_coconut_typevar_A_2]):  #88 (line in Coconut source)
    """
    newtype Opaque a = Opaque {unOpaque :: a}
    -- a result that show doesn't work for
    """  #92 (line in Coconut source)
    __slots__ = ()  #88 (line in Coconut source)
    _coconut_is_data = True  #88 (line in Coconut source)
    __match_args__ = ('unOpaque',)  #88 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #88 (line in Coconut source)
    def __eq__(self, other):  #88 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #88 (line in Coconut source)
    def __hash__(self):  #88 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #88 (line in Coconut source)
    if not TYPE_CHECKING:  #88 (line in Coconut source)
        unOpaque: _coconut_typevar_A_2  #88 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #88 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #88 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #88 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #88 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #88 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unOpaque,) = _coconut.data_field_getters(1)  #88 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #88 (line in Coconut source)

    def __show__(self) -> str:  #93 (line in Coconut source)
        return "Opaque"  #93 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unOpaque',))  #93 (line in Coconut source)

if TYPE_CHECKING:  #96 (line in Coconut source)
    _coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #96 (line in Coconut source)
    def concrete(var: Var[_coconut_typevar_A_3]) -> _coconut_typevar_A_3:  #96 (line in Coconut source)
        """
    concrete :: Var a Concrete -> a
    """  #96 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #96 (line in Coconut source)
            if _coconut.isinstance(var, Var):  #96 (line in Coconut source)
                pass  #96 (line in Coconut source)
            else:  #96 (line in Coconut source)
                _coconut.match_must_be_total(var)  #96 (line in Coconut source)
        if _coconut.isinstance(var, Var) and _coconut.isinstance(var.var, Concrete) and _coconut.bool():  #101 (line in Coconut source)
            x = var.var.value  #101 (line in Coconut source)
            return x  #101 (line in Coconut source)
        if _coconut.isinstance(var, Var):  #102 (line in Coconut source)
            name = _coconut_sentinel  #102 (line in Coconut source)
            raise TypeError(f"concrete: {name!r} hasn't been run")  #103 (line in Coconut source)


        raise _coconut.NotImplementedError  #96 (line in Coconut source)
else:  #96 (line in Coconut source)
    @_coconut_match_params('1 var')  #96 (line in Coconut source)
    def concrete(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #96 (line in Coconut source)
        """
    concrete :: Var a Concrete -> a
    """  #96 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #96 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #96 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #96 (line in Coconut source)
        if not _coconut_match_check_0:  #101 (line in Coconut source)
            if _coconut_match_args_len == 1:  #101 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #101 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Var):  #101 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is Var and _coconut.len(_coconut_match_temp_0) == 1 else _coconut_match_data_fields(_coconut_match_temp_0, Var, 'Var', 1)  #101 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #101 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_temp_1[0]  #101 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_2, Concrete):  #101 (line in Coconut source)
                            _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is Concrete and _coconut.len(_coconut_match_temp_2) == 1 else _coconut_match_data_fields(_coconut_match_temp_2, Concrete, 'Concrete', 1)  #101 (line in Coconut source)
                            if _coconut_match_temp_3 is not None:  #101 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_3[0]  #101 (line in Coconut source)
                                if not _coconut_match_kwargs:  #101 (line in Coconut source)
                                    _coconut_match_check_0 = True  #101 (line in Coconut source)
            if _coconut_match_check_0:  #101 (line in Coconut source)
                x = _coconut_match_set_name_x  #101 (line in Coconut source)

                return x  #101 (line in Coconut source)

        if not _coconut_match_check_0:  #102 (line in Coconut source)
            if _coconut_match_args_len == 1:  #102 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #102 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Var):  #102 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is Var and _coconut.len(_coconut_match_temp_4) == 1 else _coconut_match_data_fields(_coconut_match_temp_4, Var, 'Var', 1)  #102 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #102 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_5[0]  #102 (line in Coconut source)
                        if not _coconut_match_kwargs:  #102 (line in Coconut source)
                            _coconut_match_check_0 = True  #102 (line in Coconut source)
            if _coconut_match_check_0:  #102 (line in Coconut source)
                name = _coconut_match_set_name_name  #102 (line in Coconut source)

                raise TypeError(f"concrete: {name!r} hasn't been run")  #103 (line in Coconut source)



        if _coconut_match_check_0 is False:  #96 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def concrete[A]:', _coconut_match_args, _coconut_match_kwargs)  #96 (line in Coconut source)




def opaque(var: Var[Opaque[T.Any]]) -> T.Any:  #106 (line in Coconut source)
    """
    opaque :: Var (Opaque a) Concrete -> a
    """  #109 (line in Coconut source)
    return concrete(var).unOpaque  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(opaque)  #106 (line in Coconut source)


if TYPE_CHECKING:  #113 (line in Coconut source)
    Environment = _coconut.TypeAliasType("Environment", 'T.Mapping[int, T.Any]')  # type: _coconut.typing.TypeAlias  #113 (line in Coconut source)
else:  #113 (line in Coconut source)
    Environment = _coconut_type_alias('Environment', 'T.Mapping[int, T.Any]', _coconut.globals())  #113 (line in Coconut source)



if TYPE_CHECKING:  #116 (line in Coconut source)
    @_coconut_tco  #116 (line in Coconut source)
    def mapVars(func: _coconut.typing.Callable[[Var[T.Any]], T.Any], x: T.Any) -> T.Any:  #116 (line in Coconut source)
        """
    btraverse, for replacing every Var in an input.
    """  #116 (line in Coconut source)

        if _coconut.isinstance(x, Var):  #121 (line in Coconut source)
            _coconut_case_x_0 = x  #121 (line in Coconut source)
            return func(_coconut_case_x_0)  #121 (line in Coconut source)
        _coconut_case_item_0 = x  #122 (line in Coconut source)
        if _coconut.bool():  #122 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, tuple)  #122 (line in Coconut source)
            _coconut_case_x_1 = _coconut_case_item_0  #122 (line in Coconut source)
            if (hasattr)(_coconut_case_x_1, "_fields"):  #122 (line in Coconut source)
                return makedata(type(_coconut_case_x_1), *[mapVars(func, field) for field in tuple.__iter__(_coconut_case_x_1)])  #123 (line in Coconut source)
        _coconut_case_item_1 = x  #124 (line in Coconut source)
        if _coconut.bool():  #127 (line in Coconut source)
            _coconut_case_x_2 = _coconut_sentinel  #124 (line in Coconut source)
            return type(_coconut_case_x_2)((mapVars(func, y) for y in _coconut_case_x_2))  #127 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(_abc.Mapping, _coconut.typing.cast(_abc.Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #128 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #129 (line in Coconut source)
            _coconut_case_x_3 = _coconut_sentinel  #128 (line in Coconut source)
            return {mapVars(func, k): mapVars(func, v) for k, v in _coconut_case_x_3.items()}  #129 (line in Coconut source)
        _coconut_case_x_4 = _coconut_sentinel  #131 (line in Coconut source)
        return _coconut_case_x_4  #131 (line in Coconut source)


else:  #116 (line in Coconut source)
    @_coconut_tco  #116 (line in Coconut source)
    @_coconut_match_params('0 func, x', {"func": '_coconut.typing.Callable[[Var[T.Any]], T.Any]', "x": 'T.Any', "return": 'T.Any'})  #119 (line in Coconut source)
    def mapVars(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #116 (line in Coconut source)
        """
    btraverse, for replacing every Var in an input.
    """  #116 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #116 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #116 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #116 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #116 (line in Coconut source)
        if not _coconut_match_check_1:  #121 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #121 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #121 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #121 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #121 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_6  #121 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_7, Var):  #121 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_7  #121 (line in Coconut source)
                    if not _coconut_match_kwargs:  #121 (line in Coconut source)
                        _coconut_match_check_1 = True  #121 (line in Coconut source)
            if _coconut_match_check_1:  #121 (line in Coconut source)
                func = _coconut_match_set_name_func  #121 (line in Coconut source)
                x = _coconut_match_set_name_x  #121 (line in Coconut source)

                return _coconut_tail_call_of(func)(x)  #121 (line in Coconut source)

        if not _coconut_match_check_1:  #122 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #122 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #122 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #122 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #122 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_8  #122 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_9, tuple):  #122 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_9  #122 (line in Coconut source)
                    if not _coconut_match_kwargs:  #122 (line in Coconut source)
                        _coconut_match_check_1 = True  #122 (line in Coconut source)
            if _coconut_match_check_1:  #122 (line in Coconut source)
                func = _coconut_match_set_name_func  #122 (line in Coconut source)
                x = _coconut_match_set_name_x  #122 (line in Coconut source)
                if (hasattr)(x, "_fields"):  #122 (line in Coconut source)

                    return makedata(type(x), *[mapVars(func, field) for field in tuple.__iter__(x)])  #123 (line in Coconut source)
                else:  #122 (line in Coconut source)
                    _coconut_match_check_1 = False  #122 (line in Coconut source)

        if not _coconut_match_check_1:  #124 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #124 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #124 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #124 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #124 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_10  #124 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_11, (list, tuple, set, frozenset)):  #124 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_11  #124 (line in Coconut source)
                    if not _coconut_match_kwargs:  #124 (line in Coconut source)
                        _coconut_match_check_1 = True  #124 (line in Coconut source)
            if _coconut_match_check_1:  #124 (line in Coconut source)
                func = _coconut_match_set_name_func  #124 (line in Coconut source)
                x = _coconut_match_set_name_x  #124 (line in Coconut source)

                return _coconut_tail_call_of(type(x))((mapVars(func, y) for y in x))  #127 (line in Coconut source)

        if not _coconut_match_check_1:  #128 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #128 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #128 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #128 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #128 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_12  #128 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_13, _abc.Mapping):  #128 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_13  #128 (line in Coconut source)
                    if not _coconut_match_kwargs:  #128 (line in Coconut source)
                        _coconut_match_check_1 = True  #128 (line in Coconut source)
            if _coconut_match_check_1:  #128 (line in Coconut source)
                func = _coconut_match_set_name_func  #128 (line in Coconut source)
                x = _coconut_match_set_name_x  #128 (line in Coconut source)

                return {mapVars(func, k): mapVars(func, v) for k, v in x.items()}  #129 (line in Coconut source)

        if not _coconut_match_check_1:  #131 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #131 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #131 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #131 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_14  #131 (line in Coconut source)
                if not _coconut_match_kwargs:  #131 (line in Coconut source)
                    _coconut_match_check_1 = True  #131 (line in Coconut source)
            if _coconut_match_check_1:  #131 (line in Coconut source)
                x = _coconut_match_set_name_x  #131 (line in Coconut source)

                return x  #131 (line in Coconut source)



        if _coconut_match_check_1 is False:  #116 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def mapVars:', _coconut_match_args, _coconut_match_kwargs)  #116 (line in Coconut source)




if TYPE_CHECKING:  #134 (line in Coconut source)
    @_coconut_tco  #134 (line in Coconut source)
    def variables(x: T.Any) -> frozenset[int]:  #134 (line in Coconut source)
        """The names of the symbolic Vars in an input."""  #134 (line in Coconut source)

        if _coconut.isinstance(x, Var) and _coconut.isinstance(x.var, Symbolic) and _coconut.bool():  #137 (line in Coconut source)
            _coconut_case_name_0 = x.var.name  #137 (line in Coconut source)
            return frozenset((_coconut_case_name_0,))  #137 (line in Coconut source)
        if _coconut.isinstance(x, Var):  #138 (line in Coconut source)
            return frozenset()  #138 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(_abc.Mapping, _coconut.typing.cast(_abc.Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #139 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_1):  #139 (line in Coconut source)
            _coconut_case_x_5 = x  #139 (line in Coconut source)
            return variables(list(_coconut_case_x_5.items()))  #139 (line in Coconut source)
        if _coconut.isinstance(x, tuple):  #140 (line in Coconut source)
            _coconut_case_x_6 = x  #140 (line in Coconut source)
            return frozenset(  #140 (line in Coconut source)
                (name for y in tuple.__iter__(_coconut_case_x_6) for name in variables(y)))  #141 (line in Coconut source)
        _coconut_case_item_2 = x  #143 (line in Coconut source)
        if _coconut.bool():  #143 (line in Coconut source)
            _coconut_case_x_7 = _coconut_sentinel  #143 (line in Coconut source)
            return frozenset(  #143 (line in Coconut source)
                (name for y in _coconut_case_x_7 for name in variables(y)))  #144 (line in Coconut source)
        return frozenset()  #146 (line in Coconut source)


else:  #134 (line in Coconut source)
    @_coconut_tco  #134 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'frozenset[int]'})  #135 (line in Coconut source)
    def variables(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #134 (line in Coconut source)
        """The names of the symbolic Vars in an input."""  #134 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #134 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #134 (line in Coconut source)
        while True:  #134 (line in Coconut source)

            _coconut_match_check_2 = False  # type: _coconut.bool  #134 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #134 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #134 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #134 (line in Coconut source)
            if not _coconut_match_check_2:  #137 (line in Coconut source)
                if _coconut_match_args_len == 1:  #137 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[0]  #137 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_15, Var):  #137 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_temp_15 if _coconut_type(_coconut_match_temp_15) is Var and _coconut.len(_coconut_match_temp_15) == 1 else _coconut_match_data_fields(_coconut_match_temp_15, Var, 'Var', 1)  #137 (line in Coconut source)
                        if _coconut_match_temp_16 is not None:  #137 (line in Coconut source)
                            _coconut_match_temp_17 = _coconut_match_temp_16[0]  #137 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_17, Symbolic):  #137 (line in Coconut source)
                                _coconut_match_temp_18 = _coconut_match_temp_17 if _coconut_type(_coconut_match_temp_17) is Symbolic and _coconut.len(_coconut_match_temp_17) == 1 else _coconut_match_data_fields(_coconut_match_temp_17, Symbolic, 'Symbolic', 1)  #137 (line in Coconut source)
                                if _coconut_match_temp_18 is not None:  #137 (line in Coconut source)
                                    _coconut_match_set_name_name = _coconut_match_temp_18[0]  #137 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #137 (line in Coconut source)
                                        _coconut_match_check_2 = True  #137 (line in Coconut source)
                if _coconut_match_check_2:  #137 (line in Coconut source)
                    name = _coconut_match_set_name_name  #137 (line in Coconut source)

                    return frozenset((name,))  #137 (line in Coconut source)

            if not _coconut_match_check_2:  #138 (line in Coconut source)
                if _coconut_match_args_len == 1:  #138 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[0]  #138 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_19, Var):  #138 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut_match_temp_19 if _coconut_type(_coconut_match_temp_19) is Var and _coconut.len(_coconut_match_temp_19) == 1 else _coconut_match_data_fields(_coconut_match_temp_19, Var, 'Var', 1)  #138 (line in Coconut source)
                        if _coconut_match_temp_20 is not None:  #138 (line in Coconut source)
                            if not _coconut_match_kwargs:  #138 (line in Coconut source)
                                _coconut_match_check_2 = True  #138 (line in Coconut source)
                if _coconut_match_check_2:  #138 (line in Coconut source)

                    return frozenset()  #138 (line in Coconut source)

            if not _coconut_match_check_2:  #139 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #139 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #139 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #139 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_21, _abc.Mapping):  #139 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_21  #139 (line in Coconut source)
                        if not _coconut_match_kwargs:  #139 (line in Coconut source)
                            _coconut_match_check_2 = True  #139 (line in Coconut source)
                if _coconut_match_check_2:  #139 (line in Coconut source)
                    x = _coconut_match_set_name_x  #139 (line in Coconut source)

                    try:  #139 (line in Coconut source)
                        _coconut_tre_check_0 = variables is _coconut_recursive_func_0  #139 (line in Coconut source)
                    except _coconut.NameError:  #139 (line in Coconut source)
                        _coconut_tre_check_0 = False  #139 (line in Coconut source)
                    if _coconut_tre_check_0:  #139 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(list(x.items()))  #139 (line in Coconut source)
                        continue  #139 (line in Coconut source)
                    else:  #139 (line in Coconut source)
                        return _coconut_tail_call_of(variables)(list(x.items()))  #139 (line in Coconut source)


            if not _coconut_match_check_2:  #140 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #140 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #140 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #140 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_22, tuple):  #140 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_22  #140 (line in Coconut source)
                        if not _coconut_match_kwargs:  #140 (line in Coconut source)
                            _coconut_match_check_2 = True  #140 (line in Coconut source)
                if _coconut_match_check_2:  #140 (line in Coconut source)
                    x = _coconut_match_set_name_x  #140 (line in Coconut source)

                    return frozenset(  #140 (line in Coconut source)
                        (name for y in tuple.__iter__(x) for name in variables(y)))  #141 (line in Coconut source)

            if not _coconut_match_check_2:  #143 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #143 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #143 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #143 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_23, (list, set, frozenset)):  #143 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_23  #143 (line in Coconut source)
                        if not _coconut_match_kwargs:  #143 (line in Coconut source)
                            _coconut_match_check_2 = True  #143 (line in Coconut source)
                if _coconut_match_check_2:  #143 (line in Coconut source)
                    x = _coconut_match_set_name_x  #143 (line in Coconut source)

                    return frozenset(  #143 (line in Coconut source)
                        (name for y in x for name in variables(y)))  #144 (line in Coconut source)

            if not _coconut_match_check_2:  #146 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #146 (line in Coconut source)
                if _coconut_match_args_len == 1:  #146 (line in Coconut source)
                    if not _coconut_match_kwargs:  #146 (line in Coconut source)
                        _coconut_match_check_2 = True  #146 (line in Coconut source)
                if _coconut_match_check_2:  #146 (line in Coconut source)

                    return frozenset()  #146 (line in Coconut source)



            if _coconut_match_check_2 is False:  #134 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def variables:', _coconut_match_args, _coconut_match_kwargs)  #134 (line in Coconut source)
            return None  #134 (line in Coconut source)

    _coconut_recursive_func_0 = variables  #134 (line in Coconut source)



@_coconut_tco  #149 (line in Coconut source)
def reify(env: Environment, x: T.Any) -> T.Any:  #149 (line in Coconut source)
    """
    reify :: TraversableB t => Environment -> t Symbolic -> Either EnvironmentError (t Concrete)
    -- raises a KeyError if a Var isn't there
    """  #153 (line in Coconut source)
    return _coconut_tail_call_of(mapVars)(  #154 (line in Coconut source)
        lambda var: Var(  #155 (line in Coconut source)
            Concrete(env[var.var.name])  #156 (line in Coconut source)
        ) if (isinstance)(var.var, Symbolic) else var,  #157 (line in Coconut source)
        x)  #158 (line in Coconut source)


# Commands:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reify)  #149 (line in Coconut source)


class _coconut_union_Callback(_coconut.union_base):  #165 (line in Coconut source)
    """
    data Callback input output state
      = Require (state Symbolic -> input Symbolic -> Bool)
      | Update (forall v. state v -> input v -> Var output v -> state v)
      | Ensure (state Concrete -> state Concrete -> input Concrete -> output -> Test ())
    -- Ensure's function gets the states from before and after
    """  #172 (line in Coconut source)
    __slots__ = ()  #165 (line in Coconut source)
    if TYPE_CHECKING:  #165 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Require], _coconut.typing.Type[Update], _coconut.typing.Type[Ensure]], ...]]'  #165 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Callback]]'  #165 (line in Coconut source)
    else:  #165 (line in Coconut source)
        _coconut_union_variants = ('Require', 'Update', 'Ensure')  #165 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Callback'))(_coconut_union_Callback)  #165 (line in Coconut source)
class Require(_coconut_union_Callback, _coconut.typing.NamedTuple("Require", [("func", '_coconut.typing.Callable[[T.Any, T.Any], bool]')]), _coconut.union_variant):  #173 (line in Coconut source)
    __slots__ = ()  #173 (line in Coconut source)
    _coconut_is_data = True  #173 (line in Coconut source)
    __match_args__ = ('func',)  #173 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #173 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #173 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #173 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #173 (line in Coconut source)
    def __eq__(self, other):  #173 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #173 (line in Coconut source)
    def __hash__(self):  #173 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #173 (line in Coconut source)
    if not TYPE_CHECKING:  #173 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any, T.Any], bool]  #173 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #173 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #173 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #173 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #173 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #173 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func,) = _coconut.data_field_getters(1)  #173 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #173 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func',))  #173 (line in Coconut source)
class Update(_coconut_union_Callback, _coconut.typing.NamedTuple("Update", [("func", '_coconut.typing.Callable[[T.Any, T.Any, Var[T.Any]], T.Any]')]), _coconut.union_variant):  #174 (line in Coconut source)
    __slots__ = ()  #174 (line in Coconut source)
    _coconut_is_data = True  #174 (line in Coconut source)
    __match_args__ = ('func',)  #174 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #174 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #174 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #174 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #174 (line in Coconut source)
    def __eq__(self, other):  #174 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #174 (line in Coconut source)
    def __hash__(self):  #174 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #174 (line in Coconut source)
    if not TYPE_CHECKING:  #174 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any, T.Any, Var[T.Any]], T.Any]  #174 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #174 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #174 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #174 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #174 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #174 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func,) = _coconut.data_field_getters(1)  #174 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #174 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func',))  #174 (line in Coconut source)
class Ensure(_coconut_union_Callback, _coconut.typing.NamedTuple("Ensure", [("func", '_coconut.typing.Callable[[T.Any, T.Any, T.Any, T.Any], PropertyT[T.Any, T.Any]]')]), _coconut.union_variant):  #175 (line in Coconut source)
    __slots__ = ()  #175 (line in Coconut source)
    _coconut_is_data = True  #175 (line in Coconut source)
    __match_args__ = ('func',)  #175 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #175 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #175 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #175 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #175 (line in Coconut source)
    def __eq__(self, other):  #175 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #175 (line in Coconut source)
    def __hash__(self):  #175 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #175 (line in Coconut source)
    if not TYPE_CHECKING:  #175 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any, T.Any, T.Any, T.Any], PropertyT[T.Any, T.Any]]  #175 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #175 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #175 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #175 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #175 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #175 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func,) = _coconut.data_field_getters(1)  #175 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #175 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func',))  #175 (line in Coconut source)


if TYPE_CHECKING:  #165 (line in Coconut source)
    Callback = Require | Update | Ensure  #165 (line in Coconut source)
else:  #165 (line in Coconut source)
    _coconut_union_Callback.__union_variants__ = (Require, Update, Ensure)  #165 (line in Coconut source)
    _coconut_union_Callback.__union__ = _coconut_union_Callback  #165 (line in Coconut source)
    Callback = _coconut_union_Callback  #165 (line in Coconut source)

class Command(_coconut.typing.NamedTuple("Command", [("commandGen", '_coconut.typing.Callable[[T.Any], Maybe[Gen[T.Any]]]'), ("commandExecute", '_coconut.typing.Callable[[T.Any], _coconut.typing.Union[PropertyT[T.Any, T.Any], IO[T.Any]]]'), ("commandCallbacks", '_coconut.typing.Sequence[Callback]')])):  #178 (line in Coconut source)
    """
    data Command gen m state = Command
      { commandGen :: state Symbolic -> Maybe (gen (input Symbolic))
      , commandExecute :: input Concrete -> m output
      , commandCallbacks :: [Callback input output state] }
    -- commandGen gives Nothing if the command can't be used in the state
    """  #189 (line in Coconut source)


    __slots__ = ()  #178 (line in Coconut source)
    _coconut_is_data = True  #178 (line in Coconut source)
    __match_args__ = ('commandGen', 'commandExecute', 'commandCallbacks')  #178 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #178 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #178 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #178 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #178 (line in Coconut source)
    def __eq__(self, other):  #178 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #178 (line in Coconut source)
    def __hash__(self):  #178 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #178 (line in Coconut source)
    if not TYPE_CHECKING:  #178 (line in Coconut source)
        commandGen: _coconut.typing.Callable[[T.Any], Maybe[Gen[T.Any]]]  #178 (line in Coconut source)
        commandExecute: _coconut.typing.Callable[[T.Any], _coconut.typing.Union[PropertyT[T.Any, T.Any], IO[T.Any]]]  #178 (line in Coconut source)
        commandCallbacks: _coconut.typing.Sequence[Callback]  #178 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #178 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #178 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #178 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #178 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #178 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (commandGen, commandExecute, commandCallbacks,) = _coconut.data_field_getters(3)  #178 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #178 (line in Coconut source)
    def __new__(cls,  #178 (line in Coconut source)
        commandGen: _coconut.typing.Callable[[T.Any], Maybe[Gen[T.Any]]],  #179 (line in Coconut source)
        commandExecute: _coconut.typing.Callable[[T.Any], _coconut.typing.Union[PropertyT[T.Any, T.Any], IO[T.Any]]],  #180 (line in Coconut source)
        commandCallbacks: _coconut.typing.Sequence[Callback]=()):  #181 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (commandGen, commandExecute, commandCallbacks))  #178 (line in Coconut source)
    if not TYPE_CHECKING:  #178 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0]}  #178 (line in Coconut source)
        _field_defaults = {"commandCallbacks": __new__.__defaults__[0]}  #178 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('commandGen', 'commandExecute', 'commandCallbacks'))  #178 (line in Coconut source)

class Action(_coconut.typing.NamedTuple("Action", [("actionInput", 'T.Any'), ("actionOutput", 'Symbolic'), ("actionCommand", 'Command')])):  #192 (line in Coconut source)
    """
    data Action m state
    -- a command with its input, and a name for its output
    """  #196 (line in Coconut source)
    __slots__ = ()  #192 (line in Coconut source)
    _coconut_is_data = True  #192 (line in Coconut source)
    __match_args__ = ('actionInput', 'actionOutput', 'actionCommand')  #192 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #192 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #192 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #192 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #192 (line in Coconut source)
    def __eq__(self, other):  #192 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #192 (line in Coconut source)
    def __hash__(self):  #192 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #192 (line in Coconut source)
    if not TYPE_CHECKING:  #192 (line in Coconut source)
        actionInput: T.Any  #192 (line in Coconut source)
        actionOutput: Symbolic  #192 (line in Coconut source)
        actionCommand: Command  #192 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #192 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #192 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #192 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #192 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #192 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (actionInput, actionOutput, actionCommand,) = _coconut.data_field_getters(3)  #192 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #192 (line in Coconut source)

    def __show__(self) -> str:  #197 (line in Coconut source)
        return "\n".join(_action_lines(self))  #197 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('actionInput', 'actionOutput', 'actionCommand'))  #197 (line in Coconut source)

def _is_allowed(command: Command, state: T.Any, input_: T.Any) -> bool:  #200 (line in Coconut source)
    return all(  #201 (line in Coconut source)
        (c.func(state, input_) for c in command.commandCallbacks if (isinstance)(c, Require)))  #202 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_allowed)  #200 (line in Coconut source)


def _updated(  #206 (line in Coconut source)
    command: Command,  #207 (line in Coconut source)
    state: T.Any,  #208 (line in Coconut source)
    input_: T.Any,  #209 (line in Coconut source)
    output: Var[T.Any]  #210 (line in Coconut source)
    ) -> T.Any:  #211 (line in Coconut source)
    return reduce(  #212 (line in Coconut source)
        lambda s, c: c.func(s, input_, output),  #213 (line in Coconut source)
        [c for c in command.commandCallbacks if (isinstance)(c, Update)],  #214 (line in Coconut source)
        state)  #215 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_updated)  #206 (line in Coconut source)


def _ensured(  #219 (line in Coconut source)
    command: Command,  #220 (line in Coconut source)
    before: T.Any,  #221 (line in Coconut source)
    after: T.Any,  #222 (line in Coconut source)
    input_: T.Any,  #223 (line in Coconut source)
    output: T.Any  #224 (line in Coconut source)
    ) -> PropertyT[T.Any, T.Any]:  #225 (line in Coconut source)
    return (reduce)(  #226 (line in Coconut source)
        lambda acc, func: acc.__bind__(lambda _: func(before, after, input_, output)),  #227 (line in Coconut source)
        [c.func for c in command.commandCallbacks if (isinstance)(c, Ensure)]  #226 (line in Coconut source)
        , success)  #227 (line in Coconut source)


# Generating actions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ensured)  #219 (line in Coconut source)


class _Context(_coconut.typing.NamedTuple("_Context", [("state", 'T.Any'), ("known", 'frozenset[int]')])):  #234 (line in Coconut source)
    """The model's state, and which outputs there are so far."""  #235 (line in Coconut source)

    __slots__ = ()  #234 (line in Coconut source)
    _coconut_is_data = True  #234 (line in Coconut source)
    __match_args__ = ('state', 'known')  #234 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #234 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #234 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #234 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #234 (line in Coconut source)
    def __eq__(self, other):  #234 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #234 (line in Coconut source)
    def __hash__(self):  #234 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #234 (line in Coconut source)
    if not TYPE_CHECKING:  #234 (line in Coconut source)
        state: T.Any  #234 (line in Coconut source)
        known: frozenset[int]  #234 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #234 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #234 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #234 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #234 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #234 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (state, known,) = _coconut.data_field_getters(2)  #234 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #234 (line in Coconut source)

    def after(self, action: Action) -> _Context:  #237 (line in Coconut source)
        return _Context(  #238 (line in Coconut source)
            _updated(  #239 (line in Coconut source)
                action.actionCommand,  #240 (line in Coconut source)
                self.state,  #241 (line in Coconut source)
                action.actionInput,  #242 (line in Coconut source)
                Var(action.actionOutput)),  #243 (line in Coconut source)
            self.known | {action.actionOutput.name})  #245 (line in Coconut source)


    @_coconut_tco  #248 (line in Coconut source)
    def allows(self, action: Action) -> bool:  #248 (line in Coconut source)
        if TYPE_CHECKING:  #249 (line in Coconut source)
            return variables(action.actionInput) <= self.known and _is_allowed(  #249 (line in Coconut source)
                action.actionCommand, self.state, action.actionInput)  #250 (line in Coconut source)
        else:  #249 (line in Coconut source)
            _coconut_tail_operand_0 = variables(action.actionInput) <= self.known  #249 (line in Coconut source)
            if not _coconut_tail_operand_0:  #249 (line in Coconut source)
                return _coconut_tail_operand_0  #249 (line in Coconut source)
            return _coconut_tail_call_of(_is_allowed)(  #249 (line in Coconut source)
                action.actionCommand, self.state, action.actionInput)  #250 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('state', 'known'))  #249 (line in Coconut source)

@_coconut_tco  #254 (line in Coconut source)
def _gen_action(commands: _coconut.typing.Sequence[Command], context: _Context) -> Gen[Action]:  #254 (line in Coconut source)
    """Any action that's allowed."""  #255 (line in Coconut source)
    usable = [  #256 (line in Coconut source)
        (command, g.x)  #257 (line in Coconut source)
        for command in commands  #258 (line in Coconut source)
        for g in [command.commandGen(context.state),] if  #259 (line in Coconut source)
        (isinstance)(g, Just)]  #260 (line in Coconut source)
    output = Symbolic(max(context.known, default=-1) + 1)  #262 (line in Coconut source)
    if TYPE_CHECKING:  #263 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(g.__fmap__(  #263 (line in Coconut source)
            lambda input_: Just(Action(input_, output, command)) if _is_allowed(command, context.state, input_) else nothing)) for  #264 (line in Coconut source)
            [command, g] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #263 (line in Coconut source)
    else:  #263 (line in Coconut source)
        @_coconut_tco  #263 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #263 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #263 (line in Coconut source)
            _coconut_match_check_3 = False  #263 (line in Coconut source)
            if TYPE_CHECKING:  #263 (line in Coconut source)
                _coconut_match_set_name_command = _coconut_sentinel  #263 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_sentinel  #263 (line in Coconut source)
                command = _coconut_sentinel  #263 (line in Coconut source)
                g = _coconut_sentinel  #263 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #263 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #263 (line in Coconut source)
            if _coconut_match_args_len == 1:  #263 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0]  #263 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_24, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_24, _coconut.list) or _coconut.isinstance(_coconut_match_temp_24, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_24) == 2):  #263 (line in Coconut source)
                    _coconut_match_set_name_command = _coconut_match_temp_24[0]  #263 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_24[1]  #263 (line in Coconut source)
                    if not _coconut_match_kwargs:  #263 (line in Coconut source)
                        _coconut_match_check_3 = True  #263 (line in Coconut source)
            if _coconut_match_check_3:  #263 (line in Coconut source)
                command = _coconut_match_set_name_command  #263 (line in Coconut source)
                g = _coconut_match_set_name_g  #263 (line in Coconut source)
            if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_24, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_24, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_24, _coconut.str_like_types)):  #263 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'return just(element_(usable).__bind__(def ((command, g)) => g.__fmap__(\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #263 (line in Coconut source)
            if _coconut_match_check_3 is False:  #263 (line in Coconut source)
                raise _coconut_FunctionMatchError('return just(element_(usable).__bind__(def ((command, g)) => g.__fmap__(', _coconut_match_args, _coconut_match_kwargs)  #263 (line in Coconut source)
            return _coconut_tail_call_of(g.__fmap__)(  #263 (line in Coconut source)
                lambda input_: Just(Action(input_, output, command)) if _is_allowed(command, context.state, input_) else nothing)  #264 (line in Coconut source)

    return _coconut_tail_call_of(just)(element_(usable).__bind__(((lambda _coconut_lambda_arg_0: ([(g.__fmap__(  #263 (line in Coconut source)
        lambda input_: Just(Action(input_, output, command)) if _is_allowed(command, context.state, input_) else nothing)) for  #264 (line in Coconut source)
        [command, g] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)))  #263 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_gen_action)  #254 (line in Coconut source)


@_coconut_tco  #268 (line in Coconut source)
def _gen_frozen(  #268 (line in Coconut source)
    n: int,  #269 (line in Coconut source)
    commands: _coconut.typing.Sequence[Command],  #270 (line in Coconut source)
    context: _Context,  #271 (line in Coconut source)
    done: T.Any  #272 (line in Coconut source)
    ) -> Gen[T.Any]:  #273 (line in Coconut source)
    """n actions, each allowed after the ones before it, as generators that only shrink."""  #274 (line in Coconut source)
    if TYPE_CHECKING:  #275 (line in Coconut source)
        _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(_gen_frozen(n - 1, commands, context.after(action), (frozen, done))) for [action, frozen] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #276 (line in Coconut source)
    else:  #275 (line in Coconut source)
        @_coconut_tco  #275 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #275 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #275 (line in Coconut source)
            _coconut_match_check_4 = False  #275 (line in Coconut source)
            if TYPE_CHECKING:  #275 (line in Coconut source)
                _coconut_match_set_name_action = _coconut_sentinel  #275 (line in Coconut source)
                _coconut_match_set_name_frozen = _coconut_sentinel  #275 (line in Coconut source)
                action = _coconut_sentinel  #275 (line in Coconut source)
                frozen = _coconut_sentinel  #275 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #276 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #275 (line in Coconut source)
            if _coconut_match_args_len == 1:  #275 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0]  #275 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_25, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_25, _coconut.list) or _coconut.isinstance(_coconut_match_temp_25, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_25) == 2):  #275 (line in Coconut source)
                    _coconut_match_set_name_action = _coconut_match_temp_25[0]  #275 (line in Coconut source)
                    _coconut_match_set_name_frozen = _coconut_match_temp_25[1]  #275 (line in Coconut source)
                    if not _coconut_match_kwargs:  #275 (line in Coconut source)
                        _coconut_match_check_4 = True  #275 (line in Coconut source)
            if _coconut_match_check_4:  #275 (line in Coconut source)
                action = _coconut_match_set_name_action  #275 (line in Coconut source)
                frozen = _coconut_match_set_name_frozen  #275 (line in Coconut source)
            if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_25, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_25, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_25, _coconut.str_like_types)):  #275 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((action, frozen)) => _gen_frozen(n - 1, commands, context.after(action), (frozen, done))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #275 (line in Coconut source)
            if _coconut_match_check_4 is False:  #275 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((action, frozen)) => _gen_frozen(n - 1, commands, context.after(action), (frozen, done))', _coconut_match_args, _coconut_match_kwargs)  #275 (line in Coconut source)
            return _coconut_tail_call_of(_gen_frozen)(n - 1, commands, context.after(action), (frozen, done))  #276 (line in Coconut source)

    if n <= 0:  #275 (line in Coconut source)
        return _coconut_tail_call_of(GenT.__pure__)(_reversed_stack(done))  #275 (line in Coconut source)
    return _coconut_tail_call_of(freeze(_gen_action(commands, context)).__bind__)(  #275 (line in Coconut source)
        ((lambda _coconut_lambda_arg_0: ([(_gen_frozen(n - 1, commands, context.after(action), (frozen, done))) for [action, frozen] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1))  #276 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_gen_frozen)  #268 (line in Coconut source)


def _reversed_stack(stack: T.Any) -> T.List[T.Any]:  #280 (line in Coconut source)
    return ((list)((map)(_coconut.operator.itemgetter((0)), (takewhile)(((lambda _: _ != ()) if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: _ != ())), iterate(_coconut.operator.itemgetter((1)), stack)))))[::-1]  #281 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reversed_stack)  #280 (line in Coconut source)


@_coconut_tco  #284 (line in Coconut source)
def _gen_actions(r: Range[int], commands: _coconut.typing.Sequence[Command], context: _Context) -> Gen[(_coconut.typing.Tuple[T.List[Action], _Context])]:  #284 (line in Coconut source)
    return _coconut_tail_call_of(sized(lambda size: ensure(  #285 (line in Coconut source)
        (lambda actions: len(actions) >= lowerBound(size, r)),  #286 (line in Coconut source)
        integral_(r).__bind__(lambda n: _gen_frozen(n, commands, context, ())).__bind__(  #287 (line in Coconut source)
            lambda gens: GenT(_P.Collect([g.program for g in gens], _Tree.interleave)))  #288 (line in Coconut source)
        )).__fmap__)(lambda actions: _drop_invalid(actions, context))  #290 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_gen_actions)  #284 (line in Coconut source)


def _drop_invalid(actions: T.List[Action], context: _Context) -> (_coconut.typing.Tuple[T.List[Action], _Context]):  #293 (line in Coconut source)
    """Leaves out the actions that aren't allowed any more, now that some before them are gone."""  #294 (line in Coconut source)
    contexts = (  #295 (line in Coconut source)
        (list)(  #301 (line in Coconut source)
        scan(  #296 (line in Coconut source)
            lambda acc, action: acc.after(action) if acc.allows(action) else acc,  #297 (line in Coconut source)
            actions,  #298 (line in Coconut source)
            context)))  #299 (line in Coconut source)
    return (  #303 (line in Coconut source)
        [action for action, before in zip(actions, contexts) if before.allows(action)],  #304 (line in Coconut source)
        contexts[-1])  #305 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_drop_invalid)  #293 (line in Coconut source)


class Sequential(_coconut.typing.NamedTuple("Sequential", [("sequentialActions", 'T.List[Action]')]), ShownLater):  #309 (line in Coconut source)
    """
    newtype Sequential m state = Sequential {sequentialActions :: [Action m state]}
    """  #312 (line in Coconut source)
    __slots__ = ()  #309 (line in Coconut source)
    _coconut_is_data = True  #309 (line in Coconut source)
    __match_args__ = ('sequentialActions',)  #309 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #309 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #309 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #309 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #309 (line in Coconut source)
    def __eq__(self, other):  #309 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #309 (line in Coconut source)
    def __hash__(self):  #309 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #309 (line in Coconut source)
    if not TYPE_CHECKING:  #309 (line in Coconut source)
        sequentialActions: T.List[Action]  #309 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #309 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #309 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #309 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #309 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #309 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (sequentialActions,) = _coconut.data_field_getters(1)  #309 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #309 (line in Coconut source)

    def __show__(self) -> str:  #313 (line in Coconut source)
        return "\n".join(  #313 (line in Coconut source)
            _all_lines(_action_lines, self.sequentialActions))  #314 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('sequentialActions',))  #313 (line in Coconut source)

class Parallel(_coconut.typing.NamedTuple("Parallel", [("parallelPrefix", 'T.List[Action]'), ("parallelBranch1", 'T.List[Action]'), ("parallelBranch2", 'T.List[Action]')]),  #318 (line in Coconut source)
    ShownLater):  #322 (line in Coconut source)
    """
    data Parallel m state = Parallel {parallelPrefix, parallelBranch1, parallelBranch2 :: [Action m state]}
    """  #325 (line in Coconut source)
    __slots__ = ()  #318 (line in Coconut source)
    _coconut_is_data = True  #318 (line in Coconut source)
    __match_args__ = ('parallelPrefix', 'parallelBranch1', 'parallelBranch2')  #318 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #318 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #318 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #318 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #318 (line in Coconut source)
    def __eq__(self, other):  #318 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #318 (line in Coconut source)
    def __hash__(self):  #318 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #318 (line in Coconut source)
    if not TYPE_CHECKING:  #318 (line in Coconut source)
        parallelPrefix: T.List[Action]  #318 (line in Coconut source)
        parallelBranch1: T.List[Action]  #318 (line in Coconut source)
        parallelBranch2: T.List[Action]  #318 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #318 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #318 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #318 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #318 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #318 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (parallelPrefix, parallelBranch1, parallelBranch2,) = _coconut.data_field_getters(3)  #318 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #318 (line in Coconut source)

    @_coconut_tco  #326 (line in Coconut source)
    def __show__(self) -> str:  #326 (line in Coconut source)
        return _coconut_tail_call_of(_render_parallel)(_action_lines, self)  #326 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('parallelPrefix', 'parallelBranch1', 'parallelBranch2'))  #326 (line in Coconut source)

@_coconut_tco  #329 (line in Coconut source)
def sequential(r: Range[int], initial: T.Any, commands: _coconut.typing.Sequence[Command]) -> Gen[Sequential]:  #329 (line in Coconut source)
    """
    sequential
        :: (MonadGen gen, MonadTest m)
        => Range Int -> (forall v. state v) -> [Command gen m state] -> gen (Sequential m state)
    -- a list of actions, from the model's initial state
    """  #335 (line in Coconut source)
    if TYPE_CHECKING:  #336 (line in Coconut source)
        _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([(Sequential(actions)) for [actions, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #336 (line in Coconut source)
    else:  #336 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #336 (line in Coconut source)
        def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #336 (line in Coconut source)
            _coconut_match_check_5 = False  #336 (line in Coconut source)
            if TYPE_CHECKING:  #336 (line in Coconut source)
                _coconut_match_set_name_actions = _coconut_sentinel  #336 (line in Coconut source)
                actions = _coconut_sentinel  #336 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #336 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #336 (line in Coconut source)
            if _coconut_match_args_len == 1:  #336 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0]  #336 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_26, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_26, _coconut.list) or _coconut.isinstance(_coconut_match_temp_26, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_26) == 2):  #336 (line in Coconut source)
                    _coconut_match_set_name_actions = _coconut_match_temp_26[0]  #336 (line in Coconut source)
                    if not _coconut_match_kwargs:  #336 (line in Coconut source)
                        _coconut_match_check_5 = True  #336 (line in Coconut source)
            if _coconut_match_check_5:  #336 (line in Coconut source)
                actions = _coconut_match_set_name_actions  #336 (line in Coconut source)
            if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_26, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_26, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_26, _coconut.str_like_types)):  #336 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'_gen_actions(r, commands, _Context(initial, frozenset())).__fmap__(def ((actions, _)) => Sequential(actions))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #336 (line in Coconut source)
            if _coconut_match_check_5 is False:  #336 (line in Coconut source)
                raise _coconut_FunctionMatchError('_gen_actions(r, commands, _Context(initial, frozenset())).__fmap__(def ((actions, _)) => Sequential(actions))', _coconut_match_args, _coconut_match_kwargs)  #336 (line in Coconut source)
            return Sequential(actions)  #336 (line in Coconut source)

    return _coconut_tail_call_of(_gen_actions(r, commands, _Context(initial, frozenset())).__fmap__)(((lambda _coconut_lambda_arg_0: ([(Sequential(actions)) for [actions, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2))  #336 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sequential)  #329 (line in Coconut source)


@_coconut_tco  #339 (line in Coconut source)
def parallel(  #339 (line in Coconut source)
    prefix: Range[int],  #340 (line in Coconut source)
    branch: Range[int],  #341 (line in Coconut source)
    initial: T.Any,  #342 (line in Coconut source)
    commands: _coconut.typing.Sequence[Command]  #343 (line in Coconut source)
    ) -> Gen[Parallel]:  #344 (line in Coconut source)
    """
    parallel
        :: (MonadGen gen, MonadTest m)
        => Range Int -> Range Int -> (forall v. state v) -> [Command gen m state] -> gen (Parallel m state)
    -- a list of actions to start with, and two to run at the same time
    """  #350 (line in Coconut source)
    @_coconut_tco  #351 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #351 (line in Coconut source)
    def _coconut_lambda_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #351 (line in Coconut source)
        _coconut_match_check_6 = False  #351 (line in Coconut source)
        if TYPE_CHECKING:  #351 (line in Coconut source)
            _coconut_match_set_name_start = _coconut_sentinel  #351 (line in Coconut source)
            _coconut_match_set_name_context = _coconut_sentinel  #351 (line in Coconut source)
            start = _coconut_sentinel  #351 (line in Coconut source)
            context = _coconut_sentinel  #351 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #351 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #351 (line in Coconut source)
        if _coconut_match_args_len == 1:  #351 (line in Coconut source)
            _coconut_match_temp_27 = _coconut_match_args[0]  #351 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_27, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_27, _coconut.list) or _coconut.isinstance(_coconut_match_temp_27, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_27) == 2):  #351 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_match_temp_27[0]  #351 (line in Coconut source)
                _coconut_match_set_name_context = _coconut_match_temp_27[1]  #351 (line in Coconut source)
                if not _coconut_match_kwargs:  #351 (line in Coconut source)
                    _coconut_match_check_6 = True  #351 (line in Coconut source)
        if _coconut_match_check_6:  #351 (line in Coconut source)
            start = _coconut_match_set_name_start  #351 (line in Coconut source)
            context = _coconut_match_set_name_context  #351 (line in Coconut source)
        if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_27, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_27, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_27, _coconut.str_like_types)):  #351 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((start, context)) => _gen_actions(branch, commands, context).__bind__(\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #351 (line in Coconut source)
        if _coconut_match_check_6 is False:  #351 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((start, context)) => _gen_actions(branch, commands, context).__bind__(', _coconut_match_args, _coconut_match_kwargs)  #351 (line in Coconut source)
        @_coconut_tco  #351 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #351 (line in Coconut source)
        def _coconut_lambda_4(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #351 (line in Coconut source)
            _coconut_match_check_7 = False  #351 (line in Coconut source)
            if TYPE_CHECKING:  #351 (line in Coconut source)
                _coconut_match_set_name_branch1 = _coconut_sentinel  #351 (line in Coconut source)
                _coconut_match_set_name_after1 = _coconut_sentinel  #351 (line in Coconut source)
                branch1 = _coconut_sentinel  #351 (line in Coconut source)
                after1 = _coconut_sentinel  #351 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #351 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #351 (line in Coconut source)
            if _coconut_match_args_len == 1:  #351 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0]  #351 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_28, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_28, _coconut.list) or _coconut.isinstance(_coconut_match_temp_28, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_28) == 2):  #351 (line in Coconut source)
                    _coconut_match_set_name_branch1 = _coconut_match_temp_28[0]  #351 (line in Coconut source)
                    _coconut_match_set_name_after1 = _coconut_match_temp_28[1]  #351 (line in Coconut source)
                    if not _coconut_match_kwargs:  #351 (line in Coconut source)
                        _coconut_match_check_7 = True  #351 (line in Coconut source)
            if _coconut_match_check_7:  #351 (line in Coconut source)
                branch1 = _coconut_match_set_name_branch1  #351 (line in Coconut source)
                after1 = _coconut_match_set_name_after1  #351 (line in Coconut source)
            if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_28, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_28, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_28, _coconut.str_like_types)):  #351 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((branch1, after1)) => _gen_actions(branch, commands, context._replace(known=after1.known)).__fmap__(\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #351 (line in Coconut source)
            if _coconut_match_check_7 is False:  #351 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((branch1, after1)) => _gen_actions(branch, commands, context._replace(known=after1.known)).__fmap__(', _coconut_match_args, _coconut_match_kwargs)  #351 (line in Coconut source)
            if TYPE_CHECKING:  #351 (line in Coconut source)
                _coconut_lambda_5 = (lambda _coconut_lambda_arg_0: ([(Parallel(start, branch1, branch2)) for [branch2, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #354 (line in Coconut source)
            else:  #351 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #351 (line in Coconut source)
                def _coconut_lambda_5(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #351 (line in Coconut source)
                    _coconut_match_check_8 = False  #351 (line in Coconut source)
                    if TYPE_CHECKING:  #351 (line in Coconut source)
                        _coconut_match_set_name_branch2 = _coconut_sentinel  #351 (line in Coconut source)
                        branch2 = _coconut_sentinel  #351 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #354 (line in Coconut source)

                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #351 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #351 (line in Coconut source)
                        _coconut_match_temp_29 = _coconut_match_args[0]  #351 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_29, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_29, _coconut.list) or _coconut.isinstance(_coconut_match_temp_29, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_29) == 2):  #351 (line in Coconut source)
                            _coconut_match_set_name_branch2 = _coconut_match_temp_29[0]  #351 (line in Coconut source)
                            if not _coconut_match_kwargs:  #351 (line in Coconut source)
                                _coconut_match_check_8 = True  #351 (line in Coconut source)
                    if _coconut_match_check_8:  #351 (line in Coconut source)
                        branch2 = _coconut_match_set_name_branch2  #351 (line in Coconut source)
                    if _coconut_match_check_8 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_29, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_29, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_29, _coconut.str_like_types)):  #351 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((branch2, _)) => Parallel(start, branch1, branch2)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #351 (line in Coconut source)
                    if _coconut_match_check_8 is False:  #351 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((branch2, _)) => Parallel(start, branch1, branch2)', _coconut_match_args, _coconut_match_kwargs)  #351 (line in Coconut source)
                    return Parallel(start, branch1, branch2)  #354 (line in Coconut source)

            return _coconut_tail_call_of(_gen_actions(branch, commands, context._replace(known=after1.known)).__fmap__)(  #353 (line in Coconut source)
                        ((lambda _coconut_lambda_arg_0: ([(Parallel(start, branch1, branch2)) for [branch2, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_5))  #354 (line in Coconut source)

        return _coconut_tail_call_of(_gen_actions(branch, commands, context).__bind__)(_coconut_lambda_4)  #352 (line in Coconut source)

    return _coconut_tail_call_of(_gen_actions(prefix, commands, _Context(initial, frozenset())).__bind__)(_coconut_lambda_3)  #351 (line in Coconut source)


# Showing them:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parallel)  #339 (line in Coconut source)


def _titled(action: Action, shown: str) -> T.List[str]:  #363 (line in Coconut source)
    _coconut_where_title_0 = f"Var {action.actionOutput.name} = "  #365 (line in Coconut source)


    return [(_coconut_where_title_0 if i == 0 else " " * len(_coconut_where_title_0)) + line for i, line in enumerate(shown.split("\n"))]  #364 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_titled)  #363 (line in Coconut source)


@_coconut_tco  #368 (line in Coconut source)
def _action_lines(action: Action) -> T.List[str]:  #368 (line in Coconut source)
    return _coconut_tail_call_of(_titled)(  #368 (line in Coconut source)
        action, showPretty(action.actionInput))  #369 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_action_lines)  #368 (line in Coconut source)


@_coconut_tco  #373 (line in Coconut source)
def _result_lines(env: Environment, action: Action) -> T.List[str]:  #373 (line in Coconut source)
    _coconut_where_name_0 = action.actionOutput.name  #375 (line in Coconut source)


    return _coconut_tail_call_of(_titled)(action, showPretty(env[_coconut_where_name_0]) if _coconut_where_name_0 in env else "<<not found in environment>>")  #374 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_result_lines)  #373 (line in Coconut source)


def _all_lines(render: _coconut.typing.Callable[[Action], T.List[str]], actions: _coconut.typing.Sequence[Action]) -> T.List[str]:  #378 (line in Coconut source)
    return [line for action in actions for line in render(action)]  #379 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all_lines)  #378 (line in Coconut source)


def _render_parallel(render: _coconut.typing.Callable[[Action], T.List[str]], p: Parallel) -> str:  #382 (line in Coconut source)
    return "\n".join([  #383 (line in Coconut source)
        "━━━ Prefix ━━━", *_all_lines(render, p.parallelPrefix),  #384 (line in Coconut source)
        "", "━━━ Branch 1 ━━━", *_all_lines(render, p.parallelBranch1),  #385 (line in Coconut source)
        "", "━━━ Branch 2 ━━━", *_all_lines(render, p.parallelBranch2)])  #386 (line in Coconut source)


# Running them:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_render_parallel)  #382 (line in Coconut source)


class _Check(_coconut.typing.NamedTuple("_Check", [("command", 'Command'), ("input_", 'T.Any'), ("output", 'T.Any')])):  #393 (line in Coconut source)
    """What an action did, to check against the model."""  #394 (line in Coconut source)

    __slots__ = ()  #393 (line in Coconut source)
    _coconut_is_data = True  #393 (line in Coconut source)
    __match_args__ = ('command', 'input_', 'output')  #393 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #393 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #393 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #393 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #393 (line in Coconut source)
    def __eq__(self, other):  #393 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #393 (line in Coconut source)
    def __hash__(self):  #393 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #393 (line in Coconut source)
    if not TYPE_CHECKING:  #393 (line in Coconut source)
        command: Command  #393 (line in Coconut source)
        input_: T.Any  #393 (line in Coconut source)
        output: T.Any  #393 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #393 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #393 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #393 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #393 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #393 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (command, input_, output,) = _coconut.data_field_getters(3)  #393 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #393 (line in Coconut source)

    @_coconut_tco  #396 (line in Coconut source)
    def update(self, state: T.Any) -> T.Any:  #396 (line in Coconut source)
        return _coconut_tail_call_of(_updated)(  #396 (line in Coconut source)
            self.command, state, self.input_, Var(Concrete(self.output)))  #397 (line in Coconut source)


    @_coconut_tco  #400 (line in Coconut source)
    def ensure(self, before: T.Any, after: T.Any) -> PropertyT[T.Any, T.Any]:  #400 (line in Coconut source)
        return _coconut_tail_call_of(_ensured)(self.command, before, after, self.input_, self.output)  #401 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('command', 'input_', 'output'))  #401 (line in Coconut source)

if TYPE_CHECKING:  #404 (line in Coconut source)
    @_coconut_tco  #404 (line in Coconut source)
    def _as_test(m: T.Any) -> PropertyT[T.Any, T.Any]:  #404 (line in Coconut source)

        _coconut_case_instance_2 = _coconut.instance_of(IO, _coconut.typing.cast(IO, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #406 (line in Coconut source)
        if _coconut.is_instance(m, _coconut_case_instance_2):  #406 (line in Coconut source)
            io = m  #406 (line in Coconut source)
            return PropertyT.__liftIO__(io)  #406 (line in Coconut source)
        return asPropertyT(m)  #407 (line in Coconut source)


else:  #404 (line in Coconut source)
    @_coconut_tco  #404 (line in Coconut source)
    @_coconut_match_params('0 m', {"m": 'T.Any', "return": 'PropertyT[T.Any, T.Any]'})  #405 (line in Coconut source)
    def _as_test(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #404 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #404 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #404 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #404 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #404 (line in Coconut source)
        if not _coconut_match_check_9:  #406 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #406 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("io" in _coconut_match_kwargs)):  #406 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("io")  #406 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_30, IO):  #406 (line in Coconut source)
                    _coconut_match_set_name_io = _coconut_match_temp_30  #406 (line in Coconut source)
                    if not _coconut_match_kwargs:  #406 (line in Coconut source)
                        _coconut_match_check_9 = True  #406 (line in Coconut source)
            if _coconut_match_check_9:  #406 (line in Coconut source)
                io = _coconut_match_set_name_io  #406 (line in Coconut source)

                return _coconut_tail_call_of(PropertyT.__liftIO__)(io)  #406 (line in Coconut source)

        if not _coconut_match_check_9:  #407 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #407 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)):  #407 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #407 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_31  #407 (line in Coconut source)
                if not _coconut_match_kwargs:  #407 (line in Coconut source)
                    _coconut_match_check_9 = True  #407 (line in Coconut source)
            if _coconut_match_check_9:  #407 (line in Coconut source)
                m = _coconut_match_set_name_m  #407 (line in Coconut source)

                return _coconut_tail_call_of(asPropertyT)(m)  #407 (line in Coconut source)



        if _coconut_match_check_9 is False:  #404 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _as_test:', _coconut_match_args, _coconut_match_kwargs)  #404 (line in Coconut source)




@_coconut_tco  #410 (line in Coconut source)
def _execute(site: _coconut.typing.Optional[Span], env: Environment, action: Action) -> PropertyT[T.Any, (_coconut.typing.Tuple[_Check, Environment])]:  #410 (line in Coconut source)
    missing = variables(action.actionInput) - env.keys()  #411 (line in Coconut source)
    if missing:  #412 (line in Coconut source)
        return _coconut_tail_call_of(_fail_at)(  #413 (line in Coconut source)
            site, f"Var {min(missing)} is used, but the action that gives it wasn't run")  #414 (line in Coconut source)
    input_ = reify(env, action.actionInput)  #416 (line in Coconut source)
    return _coconut_tail_call_of(_as_test(action.actionCommand.commandExecute(input_)).__fmap__)(lambda output: (  #417 (line in Coconut source)
        _Check(action.actionCommand, input_, output),  #418 (line in Coconut source)
        {**env, action.actionOutput.name: output}))  #419 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_execute)  #410 (line in Coconut source)


@_coconut_tco  #423 (line in Coconut source)
def _execute_checking(  #423 (line in Coconut source)
    site: _coconut.typing.Optional[Span], state: T.Any, env: Environment, actions: _coconut.typing.Sequence[Action]  #424 (line in Coconut source)
    ) -> PropertyT[T.Any, (_coconut.typing.Tuple[T.Any, Environment])]:  #425 (line in Coconut source)
    """Runs actions one at a time, checking each."""  #426 (line in Coconut source)
    if TYPE_CHECKING:  #427 (line in Coconut source)
        _coconut_lambda_6 = (lambda _coconut_lambda_arg_0: ([(_checked(check, state).__bind__(  #428 (line in Coconut source)
                lambda after: _execute_checking(site, after, new_env, actions[1:]))) for  #429 (line in Coconut source)
            [check, new_env] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #428 (line in Coconut source)
    else:  #427 (line in Coconut source)
        @_coconut_tco  #427 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #427 (line in Coconut source)
        def _coconut_lambda_6(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #427 (line in Coconut source)
            _coconut_match_check_10 = False  #427 (line in Coconut source)
            if TYPE_CHECKING:  #427 (line in Coconut source)
                _coconut_match_set_name_check = _coconut_sentinel  #427 (line in Coconut source)
                _coconut_match_set_name_new_env = _coconut_sentinel  #427 (line in Coconut source)
                check = _coconut_sentinel  #427 (line in Coconut source)
                new_env = _coconut_sentinel  #427 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #428 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #427 (line in Coconut source)
            if _coconut_match_args_len == 1:  #427 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0]  #427 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_32, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_32, _coconut.list) or _coconut.isinstance(_coconut_match_temp_32, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_32) == 2):  #427 (line in Coconut source)
                    _coconut_match_set_name_check = _coconut_match_temp_32[0]  #427 (line in Coconut source)
                    _coconut_match_set_name_new_env = _coconut_match_temp_32[1]  #427 (line in Coconut source)
                    if not _coconut_match_kwargs:  #427 (line in Coconut source)
                        _coconut_match_check_10 = True  #427 (line in Coconut source)
            if _coconut_match_check_10:  #427 (line in Coconut source)
                check = _coconut_match_set_name_check  #427 (line in Coconut source)
                new_env = _coconut_match_set_name_new_env  #427 (line in Coconut source)
            if _coconut_match_check_10 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_32, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_32, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_32, _coconut.str_like_types)):  #427 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((check, new_env)) => _checked(check, state).__bind__(\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #427 (line in Coconut source)
            if _coconut_match_check_10 is False:  #427 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((check, new_env)) => _checked(check, state).__bind__(', _coconut_match_args, _coconut_match_kwargs)  #427 (line in Coconut source)
            return _coconut_tail_call_of(_checked(check, state).__bind__)(  #428 (line in Coconut source)
                    lambda after: _execute_checking(site, after, new_env, actions[1:]))  #429 (line in Coconut source)

    if not actions:  #427 (line in Coconut source)
        return _coconut_tail_call_of(PropertyT.__pure__)((state, env))  #427 (line in Coconut source)
    return _coconut_tail_call_of(_execute(site, env, actions[0]).__bind__)(  #427 (line in Coconut source)
        ((lambda _coconut_lambda_arg_0: ([(_checked(check, state).__bind__(  #428 (line in Coconut source)
            lambda after: _execute_checking(site, after, new_env, actions[1:]))) for  #429 (line in Coconut source)
        [check, new_env] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_6))  #428 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_execute_checking)  #423 (line in Coconut source)


@_coconut_tco  #434 (line in Coconut source)
def _checked(check: _Check, state: T.Any) -> PropertyT[T.Any, T.Any]:  #434 (line in Coconut source)
    """Checks what an action did, for the state after it."""  #435 (line in Coconut source)
    after = check.update(state)  #436 (line in Coconut source)
    return _coconut_tail_call_of(check.ensure(state, after).__fmap__)(const(after))  #437 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_checked)  #434 (line in Coconut source)


@_coconut_tco  #440 (line in Coconut source)
def _execute_branch(  #440 (line in Coconut source)
    site: _coconut.typing.Optional[Span], env: Environment, actions: _coconut.typing.Sequence[Action], done: T.Tuple[_Check, ...]=()  #441 (line in Coconut source)
    ) -> PropertyT[T.Any, (_coconut.typing.Tuple[T.Tuple[_Check, ...], Environment])]:  #442 (line in Coconut source)
    """Runs actions without checking them, since other ones might have come in between."""  #443 (line in Coconut source)
    if TYPE_CHECKING:  #444 (line in Coconut source)
        _coconut_lambda_7 = (lambda _coconut_lambda_arg_0: ([(_execute_branch(site, new_env, actions[1:], done + (check,))) for [check, new_env] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #445 (line in Coconut source)
    else:  #444 (line in Coconut source)
        @_coconut_tco  #444 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #444 (line in Coconut source)
        def _coconut_lambda_7(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #444 (line in Coconut source)
            _coconut_match_check_11 = False  #444 (line in Coconut source)
            if TYPE_CHECKING:  #444 (line in Coconut source)
                _coconut_match_set_name_check = _coconut_sentinel  #444 (line in Coconut source)
                _coconut_match_set_name_new_env = _coconut_sentinel  #444 (line in Coconut source)
                check = _coconut_sentinel  #444 (line in Coconut source)
                new_env = _coconut_sentinel  #444 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #445 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #444 (line in Coconut source)
            if _coconut_match_args_len == 1:  #444 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0]  #444 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_33, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_33, _coconut.list) or _coconut.isinstance(_coconut_match_temp_33, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_33) == 2):  #444 (line in Coconut source)
                    _coconut_match_set_name_check = _coconut_match_temp_33[0]  #444 (line in Coconut source)
                    _coconut_match_set_name_new_env = _coconut_match_temp_33[1]  #444 (line in Coconut source)
                    if not _coconut_match_kwargs:  #444 (line in Coconut source)
                        _coconut_match_check_11 = True  #444 (line in Coconut source)
            if _coconut_match_check_11:  #444 (line in Coconut source)
                check = _coconut_match_set_name_check  #444 (line in Coconut source)
                new_env = _coconut_match_set_name_new_env  #444 (line in Coconut source)
            if _coconut_match_check_11 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_33, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_33, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_33, _coconut.str_like_types)):  #444 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((check, new_env)) => _execute_branch(site, new_env, actions[1:], done + (check,))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #444 (line in Coconut source)
            if _coconut_match_check_11 is False:  #444 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((check, new_env)) => _execute_branch(site, new_env, actions[1:], done + (check,))', _coconut_match_args, _coconut_match_kwargs)  #444 (line in Coconut source)
            return _coconut_tail_call_of(_execute_branch)(site, new_env, actions[1:], done + (check,))  #445 (line in Coconut source)

    if not actions:  #444 (line in Coconut source)
        return _coconut_tail_call_of(PropertyT.__pure__)((done, env))  #444 (line in Coconut source)
    return _coconut_tail_call_of(_execute(site, env, actions[0]).__bind__)(  #444 (line in Coconut source)
        ((lambda _coconut_lambda_arg_0: ([(_execute_branch(site, new_env, actions[1:], done + (check,))) for [check, new_env] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_7))  #445 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_execute_branch)  #440 (line in Coconut source)


@_coconut_tco  #449 (line in Coconut source)
def _failing_at(site: _coconut.typing.Optional[Span], m: PropertyT[T.Any, T.Any]) -> PropertyT[T.Any, T.Any]:  #449 (line in Coconut source)
    """evalM, for a call at site."""  #450 (line in Coconut source)
    return _coconut_tail_call_of(PropertyT(_P.Try(m.program)).__bind__)(  #451 (line in Coconut source)
        lambda x: PropertyT.__pure__(x.x) if (isinstance)(x, Right) else _fail_at(  #452 (line in Coconut source)
            site, _exception_message(x.x)))  #453 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_failing_at)  #449 (line in Coconut source)


@_coconut_tco  #458 (line in Coconut source)
def executeSequential(initial: T.Any, actions: Sequential) -> PropertyT[T.Any, Unit]:  #458 (line in Coconut source)
    """
    executeSequential
        :: (MonadTest m, MonadCatch m, HasCallStack)
        => (forall v. state v) -> Sequential m state -> m ()
    -- runs the actions, checking that each does what the model says
    """  #464 (line in Coconut source)
    site = getCaller()  #465 (line in Coconut source)
    return _coconut_tail_call_of(_failing_at(  #466 (line in Coconut source)
        site, _execute_checking(site, initial, {}, actions.sequentialActions)  #467 (line in Coconut source)
        ).__fmap__)(const(()))  #468 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(executeSequential)  #458 (line in Coconut source)


@_coconut_tco  #471 (line in Coconut source)
def executeParallel(initial: T.Any, p: Parallel) -> PropertyT[T.Any, Unit]:  #471 (line in Coconut source)
    """
    executeParallel
        :: (MonadTest m, MonadCatch m, MonadBaseControl IO m, HasCallStack)
        => (forall v. state v) -> Parallel m state -> m ()
    -- runs the two branches at the same time, in threads, and checks that
    --  there's some order that they could have been run in, one action at a
    --  time, for the model to say that they did the right things
    """  #479 (line in Coconut source)
    site = getCaller()  #480 (line in Coconut source)
    @_coconut_tco  #481 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #481 (line in Coconut source)
    def _coconut_lambda_8(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #481 (line in Coconut source)
        _coconut_match_check_12 = False  #481 (line in Coconut source)
        if TYPE_CHECKING:  #481 (line in Coconut source)
            _coconut_match_set_name_state = _coconut_sentinel  #481 (line in Coconut source)
            _coconut_match_set_name_env = _coconut_sentinel  #481 (line in Coconut source)
            state = _coconut_sentinel  #481 (line in Coconut source)
            env = _coconut_sentinel  #481 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #481 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #481 (line in Coconut source)
        if _coconut_match_args_len == 1:  #481 (line in Coconut source)
            _coconut_match_temp_34 = _coconut_match_args[0]  #481 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_34, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_34, _coconut.list) or _coconut.isinstance(_coconut_match_temp_34, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_34) == 2):  #481 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_temp_34[0]  #481 (line in Coconut source)
                _coconut_match_set_name_env = _coconut_match_temp_34[1]  #481 (line in Coconut source)
                if not _coconut_match_kwargs:  #481 (line in Coconut source)
                    _coconut_match_check_12 = True  #481 (line in Coconut source)
        if _coconut_match_check_12:  #481 (line in Coconut source)
            state = _coconut_match_set_name_state  #481 (line in Coconut source)
            env = _coconut_match_set_name_env  #481 (line in Coconut source)
        if _coconut_match_check_12 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_34, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_34, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_34, _coconut.str_like_types)):  #481 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((state, env)) => _concurrently(\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #481 (line in Coconut source)
        if _coconut_match_check_12 is False:  #481 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((state, env)) => _concurrently(', _coconut_match_args, _coconut_match_kwargs)  #481 (line in Coconut source)
        if TYPE_CHECKING:  #481 (line in Coconut source)
            _coconut_lambda_9 = (  #485 (line in Coconut source)
                lambda _coconut_lambda_arg_0: ([((  #484 (line in Coconut source)
                    _log(Annotation(site, lambda: _render_parallel(_coconut_partial(_result_lines, {**env1, **env2}), p))).__bind__(  #485 (line in Coconut source)
                        lambda _: success if _can_order(state, xs, ys) else _fail_at(site, "no valid interleaving")))) for [_coconut_lambda_arg_0_0, _coconut_lambda_arg_0_1] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for  #486 (line in Coconut source)
                [xs, env1] in ((_coconut_lambda_arg_0_0,) if _coconut.isinstance(_coconut_lambda_arg_0_0, _coconut.abc.Iterable) else ()) for [ys, env2] in ((_coconut_lambda_arg_0_1,) if _coconut.isinstance(_coconut_lambda_arg_0_1, _coconut.abc.Iterable) else ())][0]))  #484 (line in Coconut source)
        else:  #481 (line in Coconut source)
            @_coconut_tco  #481 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #481 (line in Coconut source)
            def _coconut_lambda_9(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #481 (line in Coconut source)
                _coconut_match_check_13 = False  #481 (line in Coconut source)
                if TYPE_CHECKING:  #481 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_sentinel  #481 (line in Coconut source)
                    _coconut_match_set_name_env1 = _coconut_sentinel  #481 (line in Coconut source)
                    _coconut_match_set_name_ys = _coconut_sentinel  #481 (line in Coconut source)
                    _coconut_match_set_name_env2 = _coconut_sentinel  #481 (line in Coconut source)
                    xs = _coconut_sentinel  #481 (line in Coconut source)
                    env1 = _coconut_sentinel  #481 (line in Coconut source)
                    ys = _coconut_sentinel  #481 (line in Coconut source)
                    env2 = _coconut_sentinel  #481 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #481 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #481 (line in Coconut source)
                if _coconut_match_args_len == 1:  #481 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_args[0]  #481 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_35, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_35, _coconut.list) or _coconut.isinstance(_coconut_match_temp_35, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_35) == 2):  #481 (line in Coconut source)
                        _coconut_match_temp_36 = _coconut_match_temp_35[0]  #481 (line in Coconut source)
                        _coconut_match_temp_37 = _coconut_match_temp_35[1]  #481 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_36, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_36, _coconut.list) or _coconut.isinstance(_coconut_match_temp_36, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_36) == 2) and ((_coconut.isinstance(_coconut_match_temp_37, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_37, _coconut.list) or _coconut.isinstance(_coconut_match_temp_37, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_37) == 2):  #481 (line in Coconut source)
                            _coconut_match_set_name_xs = _coconut_match_temp_36[0]  #481 (line in Coconut source)
                            _coconut_match_set_name_env1 = _coconut_match_temp_36[1]  #481 (line in Coconut source)
                            _coconut_match_set_name_ys = _coconut_match_temp_37[0]  #481 (line in Coconut source)
                            _coconut_match_set_name_env2 = _coconut_match_temp_37[1]  #481 (line in Coconut source)
                            if not _coconut_match_kwargs:  #481 (line in Coconut source)
                                _coconut_match_check_13 = True  #481 (line in Coconut source)
                if _coconut_match_check_13:  #481 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #481 (line in Coconut source)
                    env1 = _coconut_match_set_name_env1  #481 (line in Coconut source)
                    ys = _coconut_match_set_name_ys  #481 (line in Coconut source)
                    env2 = _coconut_match_set_name_env2  #481 (line in Coconut source)
                if _coconut_match_check_13 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_35, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_35, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_35, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_36, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_36, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_36, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_37, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_37, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_37, _coconut.str_like_types)):  #481 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \').__bind__(def (((xs, env1), (ys, env2))) => (\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #481 (line in Coconut source)
                if _coconut_match_check_13 is False:  #481 (line in Coconut source)
                    raise _coconut_FunctionMatchError(').__bind__(def (((xs, env1), (ys, env2))) => (', _coconut_match_args, _coconut_match_kwargs)  #481 (line in Coconut source)
                return _coconut_tail_call_of(_log(Annotation(site, lambda: _render_parallel(_coconut_partial(_result_lines, {**env1, **env2}), p))).__bind__)(  #485 (line in Coconut source)
                            lambda _: success if _can_order(state, xs, ys) else _fail_at(site, "no valid interleaving"))  #486 (line in Coconut source)

        return _coconut_tail_call_of(_concurrently(  #482 (line in Coconut source)
                _execute_branch(site, env, p.parallelBranch1), _execute_branch(site, env, p.parallelBranch2)  #483 (line in Coconut source)
            ).__bind__)(((lambda _coconut_lambda_arg_0: ([((  #484 (line in Coconut source)
                _log(Annotation(site, lambda: _render_parallel(_coconut_partial(_result_lines, {**env1, **env2}), p))).__bind__(  #485 (line in Coconut source)
                    lambda _: success if _can_order(state, xs, ys) else _fail_at(site, "no valid interleaving")))) for [_coconut_lambda_arg_0_0, _coconut_lambda_arg_0_1] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for  #486 (line in Coconut source)
            [xs, env1] in ((_coconut_lambda_arg_0_0,) if _coconut.isinstance(_coconut_lambda_arg_0_0, _coconut.abc.Iterable) else ()) for [ys, env2] in ((_coconut_lambda_arg_0_1,) if _coconut.isinstance(_coconut_lambda_arg_0_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_9))  #484 (line in Coconut source)

    return _coconut_tail_call_of(_failing_at)(site, _execute_checking(site, initial, {}, p.parallelPrefix).__bind__(_coconut_lambda_8))  #481 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(executeParallel)  #471 (line in Coconut source)


@_coconut_tco  #492 (line in Coconut source)
def _concurrently(  #492 (line in Coconut source)
    m1: PropertyT[T.Any, T.Any],  #493 (line in Coconut source)
    m2: PropertyT[T.Any, T.Any]  #494 (line in Coconut source)
    ) -> PropertyT[T.Any, T.Any]:  #495 (line in Coconut source)
    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #496 (line in Coconut source)
        if TYPE_CHECKING:  #496 (line in Coconut source)
            run = _coconut.typing.cast(_coconut.typing.Any, None)  #496 (line in Coconut source)
        else:  #496 (line in Coconut source)
            try: run = _coconut_lambda_locals_0['run'] if 'run' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #496 (line in Coconut source)
            except _coconut.NameError: pass  #496 (line in Coconut source)
        if TYPE_CHECKING:  #496 (line in Coconut source)
            _coconut_lambda_10 = (lambda _coconut_lambda_arg_0: ([(_both(n1, n2)) for [n1, n2] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #496 (line in Coconut source)
        else:  #496 (line in Coconut source)
            @_coconut_tco  #496 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #496 (line in Coconut source)
            def _coconut_lambda_10(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #496 (line in Coconut source)
                _coconut_match_check_14 = False  #496 (line in Coconut source)
                if TYPE_CHECKING:  #496 (line in Coconut source)
                    _coconut_match_set_name_n1 = _coconut_sentinel  #496 (line in Coconut source)
                    _coconut_match_set_name_n2 = _coconut_sentinel  #496 (line in Coconut source)
                    n1 = _coconut_sentinel  #496 (line in Coconut source)
                    n2 = _coconut_sentinel  #496 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #496 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #496 (line in Coconut source)
                if _coconut_match_args_len == 1:  #496 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_args[0]  #496 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_38, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_38, _coconut.list) or _coconut.isinstance(_coconut_match_temp_38, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_38) == 2):  #496 (line in Coconut source)
                        _coconut_match_set_name_n1 = _coconut_match_temp_38[0]  #496 (line in Coconut source)
                        _coconut_match_set_name_n2 = _coconut_match_temp_38[1]  #496 (line in Coconut source)
                        if not _coconut_match_kwargs:  #496 (line in Coconut source)
                            _coconut_match_check_14 = True  #496 (line in Coconut source)
                if _coconut_match_check_14:  #496 (line in Coconut source)
                    n1 = _coconut_match_set_name_n1  #496 (line in Coconut source)
                    n2 = _coconut_match_set_name_n2  #496 (line in Coconut source)
                if _coconut_match_check_14 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_38, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_38, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_38, _coconut.str_like_types)):  #496 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'PropertyT(_P.Control(run => concurrently(run(m1.program), run(m2.program)).__fmap__(def ((n1, n2)) => _both(n1, n2))))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #496 (line in Coconut source)
                if _coconut_match_check_14 is False:  #496 (line in Coconut source)
                    raise _coconut_FunctionMatchError('PropertyT(_P.Control(run => concurrently(run(m1.program), run(m2.program)).__fmap__(def ((n1, n2)) => _both(n1, n2))))', _coconut_match_args, _coconut_match_kwargs)  #496 (line in Coconut source)
                return _coconut_tail_call_of(_both)(n1, n2)  #496 (line in Coconut source)

        return _coconut_lambda_10  #496 (line in Coconut source)
    return _coconut_tail_call_of(PropertyT)(_P.Control(lambda run: concurrently(run(m1.program), run(m2.program)).__fmap__(((lambda _coconut_lambda_arg_0: ([(_both(n1, n2)) for [n1, n2] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: run, )))))))  #496 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_concurrently)  #492 (line in Coconut source)


if TYPE_CHECKING:  #499 (line in Coconut source)
    @_coconut_tco  #499 (line in Coconut source)
    def _both(n1: _coconut.typing.Optional[_Tree.Node[T.Any]], n2: _coconut.typing.Optional[_Tree.Node[T.Any]]) -> _coconut.typing.Optional[_Tree.Node[T.Any]]:  #499 (line in Coconut source)
        """The results of two tests, if they both passed."""  #499 (line in Coconut source)

        if n1 is None:  #502 (line in Coconut source)
            return None  #502 (line in Coconut source)
        if n2 is None:  #503 (line in Coconut source)
            return None  #503 (line in Coconut source)
        if (isinstance)(n1.value, _P.Halted):  #504 (line in Coconut source)
            return n1  #504 (line in Coconut source)
        if (isinstance)(n2.value, _P.Halted):  #505 (line in Coconut source)
            return n2  #505 (line in Coconut source)
        return _Tree.Node((n1.value, n2.value), journal=n1.journal)  #506 (line in Coconut source)


else:  #499 (line in Coconut source)
    @_coconut_tco  #499 (line in Coconut source)
    @_coconut_match_params('0 n1, n2', {"n1": '_coconut.typing.Optional[_Tree.Node[T.Any]]', "n2": '_coconut.typing.Optional[_Tree.Node[T.Any]]', "return": '_coconut.typing.Optional[_Tree.Node[T.Any]]'})  #500 (line in Coconut source)
    def _both(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #499 (line in Coconut source)
        """The results of two tests, if they both passed."""  #499 (line in Coconut source)

        _coconut_match_check_15 = False  # type: _coconut.bool  #499 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #499 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #499 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #499 (line in Coconut source)
        if not _coconut_match_check_15:  #502 (line in Coconut source)
            if _coconut_match_args_len == 2:  #502 (line in Coconut source)
                if _coconut_match_args[0] is None:  #502 (line in Coconut source)
                    if not _coconut_match_kwargs:  #502 (line in Coconut source)
                        _coconut_match_check_15 = True  #502 (line in Coconut source)
            if _coconut_match_check_15:  #502 (line in Coconut source)

                return None  #502 (line in Coconut source)

        if not _coconut_match_check_15:  #503 (line in Coconut source)
            if _coconut_match_args_len == 2:  #503 (line in Coconut source)
                if _coconut_match_args[1] is None:  #503 (line in Coconut source)
                    if not _coconut_match_kwargs:  #503 (line in Coconut source)
                        _coconut_match_check_15 = True  #503 (line in Coconut source)
            if _coconut_match_check_15:  #503 (line in Coconut source)

                return None  #503 (line in Coconut source)

        if not _coconut_match_check_15:  #504 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("n1" not in _coconut_match_kwargs):  #504 (line in Coconut source)
                _coconut_match_set_name_n1 = _coconut_match_args[0]  #504 (line in Coconut source)
                if not _coconut_match_kwargs:  #504 (line in Coconut source)
                    _coconut_match_check_15 = True  #504 (line in Coconut source)
            if _coconut_match_check_15:  #504 (line in Coconut source)
                n1 = _coconut_match_set_name_n1  #504 (line in Coconut source)
                if (isinstance)(n1.value, _P.Halted):  #504 (line in Coconut source)

                    return n1  #504 (line in Coconut source)
                else:  #504 (line in Coconut source)
                    _coconut_match_check_15 = False  #504 (line in Coconut source)

        if not _coconut_match_check_15:  #505 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #505 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("n2" in _coconut_match_kwargs)):  #505 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n2")  #505 (line in Coconut source)
                _coconut_match_set_name_n2 = _coconut_match_temp_39  #505 (line in Coconut source)
                if not _coconut_match_kwargs:  #505 (line in Coconut source)
                    _coconut_match_check_15 = True  #505 (line in Coconut source)
            if _coconut_match_check_15:  #505 (line in Coconut source)
                n2 = _coconut_match_set_name_n2  #505 (line in Coconut source)
                if (isinstance)(n2.value, _P.Halted):  #505 (line in Coconut source)

                    return n2  #505 (line in Coconut source)
                else:  #505 (line in Coconut source)
                    _coconut_match_check_15 = False  #505 (line in Coconut source)

        if not _coconut_match_check_15:  #506 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #506 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("n1" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("n2" in _coconut_match_kwargs)):  #506 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n1")  #506 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n2")  #506 (line in Coconut source)
                _coconut_match_set_name_n1 = _coconut_match_temp_40  #506 (line in Coconut source)
                _coconut_match_set_name_n2 = _coconut_match_temp_41  #506 (line in Coconut source)
                if not _coconut_match_kwargs:  #506 (line in Coconut source)
                    _coconut_match_check_15 = True  #506 (line in Coconut source)
            if _coconut_match_check_15:  #506 (line in Coconut source)
                n1 = _coconut_match_set_name_n1  #506 (line in Coconut source)
                n2 = _coconut_match_set_name_n2  #506 (line in Coconut source)

                return _coconut_tail_call_of(_Tree.Node)((n1.value, n2.value), journal=n1.journal)  #506 (line in Coconut source)



        if _coconut_match_check_15 is False:  #499 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _both:', _coconut_match_args, _coconut_match_kwargs)  #499 (line in Coconut source)




def _passes(m: PropertyT[T.Any, T.Any]) -> bool:  #509 (line in Coconut source)
    """Whether a test without any actions passes."""  #510 (line in Coconut source)
    _coconut_where_node_0 = _P.evaluate(asPropertyT(m).program, 0, _Seed.from_(0))  #512 (line in Coconut source)


    return (isinstance)(_coconut_where_node_0, _Tree.Node) and not (isinstance)(_coconut_where_node_0.value, _P.Halted)  #511 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_passes)  #509 (line in Coconut source)


@_coconut_tco  #515 (line in Coconut source)
def _can_order(  #515 (line in Coconut source)
    state: T.Any,  #516 (line in Coconut source)
    xs: T.Tuple[_Check, ...],  #517 (line in Coconut source)
    ys: T.Tuple[_Check, ...]  #518 (line in Coconut source)
    ) -> bool:  #519 (line in Coconut source)
    """Whether some interleaving of xs and ys is right."""  #520 (line in Coconut source)
    if TYPE_CHECKING:  #521 (line in Coconut source)
        return (not (xs or ys)  #522 (line in Coconut source)
            or bool(xs) and _can_start(  #523 (line in Coconut source)
                state, xs[0], (lambda after: _can_order(after, xs[1:], ys)))  #524 (line in Coconut source)
            or bool(ys) and _can_start(  #526 (line in Coconut source)
                state, ys[0], (lambda after: _can_order(after, xs, ys[1:]))))  #527 (line in Coconut source)
    else:  #522 (line in Coconut source)
        if not (xs or ys):  #522 (line in Coconut source)
            return True  #522 (line in Coconut source)
        if bool(xs):  #523 (line in Coconut source)
            _coconut_tail_operand_1 = _can_start(  #523 (line in Coconut source)
                    state, xs[0], (lambda after: _can_order(after, xs[1:], ys)))  #524 (line in Coconut source)
            if _coconut_tail_operand_1:  #523 (line in Coconut source)
                return _coconut_tail_operand_1  #523 (line in Coconut source)
        _coconut_tail_operand_1 = bool(ys)  #526 (line in Coconut source)
        if not _coconut_tail_operand_1:  #526 (line in Coconut source)
            return _coconut_tail_operand_1  #526 (line in Coconut source)
        return _coconut_tail_call_of(_can_start)(  #526 (line in Coconut source)
                state, ys[0], (lambda after: _can_order(after, xs, ys[1:])))  #527 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_can_order)  #515 (line in Coconut source)


@_coconut_tco  #532 (line in Coconut source)
def _can_start(state: T.Any, check: _Check, rest: _coconut.typing.Callable[[T.Any], bool]) -> bool:  #532 (line in Coconut source)
    after = check.update(state)  #533 (line in Coconut source)
    if TYPE_CHECKING:  #534 (line in Coconut source)
        return _passes(check.ensure(state, after)) and rest(after)  #534 (line in Coconut source)
    else:  #534 (line in Coconut source)
        _coconut_tail_operand_2 = _passes(check.ensure(state, after))  #534 (line in Coconut source)
        if not _coconut_tail_operand_2:  #534 (line in Coconut source)
            return _coconut_tail_operand_2  #534 (line in Coconut source)
        return _coconut_tail_call_of(rest)(after)  #534 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_can_start)  #532 (line in Coconut source)


__all__ = [  #537 (line in Coconut source)
    "Symbolic",  #538 (line in Coconut source)
    "Concrete",  #539 (line in Coconut source)
    "Var",  #540 (line in Coconut source)
    "Opaque",  #541 (line in Coconut source)
    "concrete",  #542 (line in Coconut source)
    "opaque",  #543 (line in Coconut source)
    "Environment",  #544 (line in Coconut source)
    "mapVars",  #545 (line in Coconut source)
    "variables",  #546 (line in Coconut source)
    "reify",  #547 (line in Coconut source)
    "Callback",  #548 (line in Coconut source)
    "Require",  #549 (line in Coconut source)
    "Update",  #550 (line in Coconut source)
    "Ensure",  #551 (line in Coconut source)
    "Command",  #552 (line in Coconut source)
    "Action",  #553 (line in Coconut source)
    "Sequential",  #554 (line in Coconut source)
    "Parallel",  #555 (line in Coconut source)
    "sequential",  #556 (line in Coconut source)
    "parallel",  #557 (line in Coconut source)
    "executeSequential",  #558 (line in Coconut source)
    "executeParallel"]  #559 (line in Coconut source)
