#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x17492f6e

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../../prelude-source/Brick/Keybindings/KeyDispatcher.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Brick.Keybindings.KeyDispatcher: what to do for each key.

    dispatcher = keyDispatcher(config, [
        onEvent(Save(), "Saves the file", save),
        onKey(KEsc(), "Closes the window", close),
    ])
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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



if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #10 (line in Coconut source)

from prelude.base.classes import fmap  #12 (line in Coconut source)
from prelude.base.classes import pure  #12 (line in Coconut source)
from prelude.base.types import Either  #13 (line in Coconut source)
from prelude.base.types import Just  #13 (line in Coconut source)
from prelude.base.types import Left  #13 (line in Coconut source)
from prelude.base.types import Maybe  #13 (line in Coconut source)
from prelude.base.types import Nothing  #13 (line in Coconut source)
from prelude.base.types import Right  #13 (line in Coconut source)
from prelude.base.types import nothing  #13 (line in Coconut source)
from prelude.Brick.Keybindings.KeyConfig import Binding  #14 (line in Coconut source)
from prelude.Brick.Keybindings.KeyConfig import BindingList  #14 (line in Coconut source)
from prelude.Brick.Keybindings.KeyConfig import KeyConfig  #14 (line in Coconut source)
from prelude.Brick.Keybindings.KeyConfig import ToBinding  #14 (line in Coconut source)
from prelude.Brick.Keybindings.KeyConfig import allDefaultBindings  #14 (line in Coconut source)
from prelude.Brick.Keybindings.KeyConfig import lookupKeyConfigBindings  #14 (line in Coconut source)
from prelude.Brick.Keybindings.KeyConfig import toBinding  #14 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import Key  #17 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import Modifier  #17 (line in Coconut source)


_coconut_typevar_K_0 = _coconut.typing.TypeVar("_coconut_typevar_K_0", infer_variance=True)  #20 (line in Coconut source)
class _coconut_union_EventTrigger(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_K_0]):  #20 (line in Coconut source)
    """data EventTrigger k = ByKey Binding | ByEvent k"""  #21 (line in Coconut source)
    __slots__ = ()  #20 (line in Coconut source)
    if TYPE_CHECKING:  #20 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_EventTrigger[_coconut.typing.Any]], ...]]'  #20 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_EventTrigger[_coconut.typing.Any]]]'  #20 (line in Coconut source)
    else:  #20 (line in Coconut source)
        _coconut_union_variants = ('ByKey', 'ByEvent')  #20 (line in Coconut source)
_coconut.class_named(_coconut_py_str('EventTrigger'))(_coconut_union_EventTrigger)  #20 (line in Coconut source)
if TYPE_CHECKING:  #22 (line in Coconut source)
    class _coconut_data_fields_ByKey(_coconut.typing.Tuple['Binding'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_K_0]):  #22 (line in Coconut source)
        __match_args__ = ('key',)  #22 (line in Coconut source)
        def __new__(cls, key: 'Binding') -> 'ByKey[_coconut.typing.Any]':  #22 (line in Coconut source)
            raise _coconut.NotImplementedError()  #22 (line in Coconut source)
        @_coconut.property  #22 (line in Coconut source)
        def key(self) -> 'Binding':  #22 (line in Coconut source)
            raise _coconut.NotImplementedError()  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    class _coconut_data_fields_ByKey(_coconut.typing.NamedTuple("ByKey", [("key", 'Binding')]), _coconut.typing.Generic[_coconut_typevar_K_0]):  #22 (line in Coconut source)
        __slots__ = ()  #22 (line in Coconut source)
class ByKey(_coconut_union_EventTrigger[_coconut_typevar_K_0], _coconut_data_fields_ByKey[_coconut_typevar_K_0], _coconut.union_variant):  #22 (line in Coconut source)
    __slots__ = ()  #22 (line in Coconut source)
    _coconut_is_data = True  #22 (line in Coconut source)
    __match_args__ = ('key',)  #22 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #22 (line in Coconut source)
    def __eq__(self, other):  #22 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #22 (line in Coconut source)
    def __hash__(self):  #22 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #22 (line in Coconut source)
    if not TYPE_CHECKING:  #22 (line in Coconut source)
        key: Binding  #22 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #22 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #22 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #22 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #22 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #22 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (key,) = _coconut.data_field_getters(1)  #22 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #22 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('key',))  #22 (line in Coconut source)
if TYPE_CHECKING:  #23 (line in Coconut source)
    class _coconut_data_fields_ByEvent(_coconut.typing.Tuple['_coconut_typevar_K_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_K_0]):  #23 (line in Coconut source)
        __match_args__ = ('event',)  #23 (line in Coconut source)
        def __new__(cls, event: '_coconut_typevar_K_0'):  #23 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #23 (line in Coconut source)
        @_coconut.property  #23 (line in Coconut source)
        def event(self) -> '_coconut_typevar_K_0':  #23 (line in Coconut source)
            raise _coconut.NotImplementedError()  #23 (line in Coconut source)
else:  #23 (line in Coconut source)
    class _coconut_data_fields_ByEvent(_coconut.typing.NamedTuple("ByEvent", [("event", '_coconut_typevar_K_0')]), _coconut.typing.Generic[_coconut_typevar_K_0]):  #23 (line in Coconut source)
        __slots__ = ()  #23 (line in Coconut source)
class ByEvent(_coconut_union_EventTrigger[_coconut_typevar_K_0], _coconut_data_fields_ByEvent[_coconut_typevar_K_0], _coconut.union_variant):  #23 (line in Coconut source)
    __slots__ = ()  #23 (line in Coconut source)
    _coconut_is_data = True  #23 (line in Coconut source)
    __match_args__ = ('event',)  #23 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #23 (line in Coconut source)
    def __eq__(self, other):  #23 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #23 (line in Coconut source)
    def __hash__(self):  #23 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #23 (line in Coconut source)
    if not TYPE_CHECKING:  #23 (line in Coconut source)
        event: _coconut_typevar_K_0  #23 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #23 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #23 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #23 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #23 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #23 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (event,) = _coconut.data_field_getters(1)  #23 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #23 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('event',))  #23 (line in Coconut source)


if TYPE_CHECKING:  #20 (line in Coconut source)
    EventTrigger = _coconut.typing.Union[ByKey[_coconut_typevar_K_0], ByEvent[_coconut_typevar_K_0]]  #20 (line in Coconut source)
else:  #20 (line in Coconut source)
    _coconut_union_EventTrigger.__union_variants__ = (ByKey, ByEvent)  #20 (line in Coconut source)
    _coconut_union_EventTrigger.__union__ = _coconut_union_EventTrigger  #20 (line in Coconut source)
    EventTrigger = _coconut_union_EventTrigger  #20 (line in Coconut source)

class Handler(_coconut.typing.NamedTuple("Handler", [("handlerDescription", 'str'), ("handlerAction", 'T.Any')])):  #26 (line in Coconut source)
    """data Handler m = Handler {handlerDescription :: Text, handlerAction :: m ()}"""  #27 (line in Coconut source)


    __slots__ = ()  #26 (line in Coconut source)
    _coconut_is_data = True  #26 (line in Coconut source)
    __match_args__ = ('handlerDescription', 'handlerAction')  #26 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #26 (line in Coconut source)
    def __eq__(self, other):  #26 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #26 (line in Coconut source)
    def __hash__(self):  #26 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #26 (line in Coconut source)
    if not TYPE_CHECKING:  #26 (line in Coconut source)
        handlerDescription: str  #26 (line in Coconut source)
        handlerAction: T.Any  #26 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #26 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #26 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #26 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #26 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #26 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (handlerDescription, handlerAction,) = _coconut.data_field_getters(2)  #26 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #26 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('handlerDescription', 'handlerAction'))  #26 (line in Coconut source)

_coconut_typevar_K_1 = _coconut.typing.TypeVar("_coconut_typevar_K_1", infer_variance=True)  #30 (line in Coconut source)
if TYPE_CHECKING:  #30 (line in Coconut source)
    class _coconut_data_fields_KeyEventHandler(_coconut.typing.Tuple['Handler', 'EventTrigger[_coconut_typevar_K_1]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_K_1]):  #30 (line in Coconut source)
        __match_args__ = ('kehHandler', 'kehEventTrigger')  #30 (line in Coconut source)
        def __new__(cls, kehHandler: 'Handler', kehEventTrigger: 'EventTrigger[_coconut_typevar_K_1]'):  #30 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #30 (line in Coconut source)
        @_coconut.property  #30 (line in Coconut source)
        def kehHandler(self) -> 'Handler':  #30 (line in Coconut source)
            raise _coconut.NotImplementedError()  #30 (line in Coconut source)
        @_coconut.property  #30 (line in Coconut source)
        def kehEventTrigger(self) -> 'EventTrigger[_coconut_typevar_K_1]':  #30 (line in Coconut source)
            raise _coconut.NotImplementedError()  #30 (line in Coconut source)
else:  #30 (line in Coconut source)
    class _coconut_data_fields_KeyEventHandler(_coconut.typing.NamedTuple("KeyEventHandler", [("kehHandler", 'Handler'), ("kehEventTrigger", 'EventTrigger[_coconut_typevar_K_1]')]), _coconut.typing.Generic[_coconut_typevar_K_1]):  #30 (line in Coconut source)
        __slots__ = ()  #30 (line in Coconut source)
class KeyEventHandler(_coconut_data_fields_KeyEventHandler[_coconut_typevar_K_1], _coconut.typing.Generic[_coconut_typevar_K_1]):  #30 (line in Coconut source)
    """data KeyEventHandler k m = KeyEventHandler {kehHandler :: Handler m, kehEventTrigger :: EventTrigger k}"""  #31 (line in Coconut source)


    __slots__ = ()  #30 (line in Coconut source)
    _coconut_is_data = True  #30 (line in Coconut source)
    __match_args__ = ('kehHandler', 'kehEventTrigger')  #30 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #30 (line in Coconut source)
    def __eq__(self, other):  #30 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #30 (line in Coconut source)
    def __hash__(self):  #30 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #30 (line in Coconut source)
    if not TYPE_CHECKING:  #30 (line in Coconut source)
        kehHandler: Handler  #30 (line in Coconut source)
        kehEventTrigger: EventTrigger[_coconut_typevar_K_1]  #30 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #30 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #30 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #30 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #30 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #30 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (kehHandler, kehEventTrigger,) = _coconut.data_field_getters(2)  #30 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #30 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('kehHandler', 'kehEventTrigger'))  #30 (line in Coconut source)

_coconut_typevar_K_2 = _coconut.typing.TypeVar("_coconut_typevar_K_2", infer_variance=True)  #34 (line in Coconut source)
if TYPE_CHECKING:  #34 (line in Coconut source)
    class _coconut_data_fields_KeyHandler(_coconut.typing.Tuple['KeyEventHandler[_coconut_typevar_K_2]', 'Binding'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_K_2]):  #34 (line in Coconut source)
        __match_args__ = ('khHandler', 'khBinding')  #34 (line in Coconut source)
        def __new__(cls, khHandler: 'KeyEventHandler[_coconut_typevar_K_2]', khBinding: 'Binding'):  #34 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #34 (line in Coconut source)
        @_coconut.property  #34 (line in Coconut source)
        def khHandler(self) -> 'KeyEventHandler[_coconut_typevar_K_2]':  #34 (line in Coconut source)
            raise _coconut.NotImplementedError()  #34 (line in Coconut source)
        @_coconut.property  #34 (line in Coconut source)
        def khBinding(self) -> 'Binding':  #34 (line in Coconut source)
            raise _coconut.NotImplementedError()  #34 (line in Coconut source)
else:  #34 (line in Coconut source)
    class _coconut_data_fields_KeyHandler(_coconut.typing.NamedTuple("KeyHandler", [("khHandler", 'KeyEventHandler[_coconut_typevar_K_2]'), ("khBinding", 'Binding')]), _coconut.typing.Generic[_coconut_typevar_K_2]):  #34 (line in Coconut source)
        __slots__ = ()  #34 (line in Coconut source)
class KeyHandler(_coconut_data_fields_KeyHandler[_coconut_typevar_K_2], _coconut.typing.Generic[_coconut_typevar_K_2]):  #34 (line in Coconut source)
    """data KeyHandler k m = KeyHandler {khHandler :: KeyEventHandler k m, khBinding :: Binding}"""  #35 (line in Coconut source)


    __slots__ = ()  #34 (line in Coconut source)
    _coconut_is_data = True  #34 (line in Coconut source)
    __match_args__ = ('khHandler', 'khBinding')  #34 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #34 (line in Coconut source)
    def __eq__(self, other):  #34 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #34 (line in Coconut source)
    def __hash__(self):  #34 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #34 (line in Coconut source)
    if not TYPE_CHECKING:  #34 (line in Coconut source)
        khHandler: KeyEventHandler[_coconut_typevar_K_2]  #34 (line in Coconut source)
        khBinding: Binding  #34 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #34 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #34 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #34 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #34 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #34 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (khHandler, khBinding,) = _coconut.data_field_getters(2)  #34 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #34 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('khHandler', 'khBinding'))  #34 (line in Coconut source)

_coconut_typevar_K_3 = _coconut.typing.TypeVar("_coconut_typevar_K_3", infer_variance=True)  #38 (line in Coconut source)
if TYPE_CHECKING:  #38 (line in Coconut source)
    class _coconut_data_fields_KeyDispatcher(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_K_3]):  #38 (line in Coconut source)
        __match_args__ = ('handlers',)  #38 (line in Coconut source)
        def __new__(cls, handlers: 'T.Any') -> 'KeyDispatcher[_coconut.typing.Any]':  #38 (line in Coconut source)
            raise _coconut.NotImplementedError()  #38 (line in Coconut source)
        @_coconut.property  #38 (line in Coconut source)
        def handlers(self) -> 'T.Any':  #38 (line in Coconut source)
            raise _coconut.NotImplementedError()  #38 (line in Coconut source)
else:  #38 (line in Coconut source)
    class _coconut_data_fields_KeyDispatcher(_coconut.typing.NamedTuple("KeyDispatcher", [("handlers", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_K_3]):  #38 (line in Coconut source)
        __slots__ = ()  #38 (line in Coconut source)
class KeyDispatcher(_coconut_data_fields_KeyDispatcher[_coconut_typevar_K_3], _coconut.typing.Generic[_coconut_typevar_K_3]):  #38 (line in Coconut source)
    """newtype KeyDispatcher k m"""  #39 (line in Coconut source)

    __slots__ = ()  #38 (line in Coconut source)
    _coconut_is_data = True  #38 (line in Coconut source)
    __match_args__ = ('handlers',)  #38 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #38 (line in Coconut source)
    def __eq__(self, other):  #38 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #38 (line in Coconut source)
    def __hash__(self):  #38 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #38 (line in Coconut source)
    if not TYPE_CHECKING:  #38 (line in Coconut source)
        handlers: T.Any  #38 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #38 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #38 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #38 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #38 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (handlers,) = _coconut.data_field_getters(1)  #38 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #38 (line in Coconut source)

    def __repr__(self) -> str:  #41 (line in Coconut source)
        return "<KeyDispatcher>"  #41 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('handlers',))  #41 (line in Coconut source)

_coconut_typevar_K_4 = _coconut.typing.TypeVar("_coconut_typevar_K_4", infer_variance=True)  #44 (line in Coconut source)

def onEvent(event: _coconut_typevar_K_4, description: str, action: T.Any) -> KeyEventHandler[_coconut_typevar_K_4]:  #44 (line in Coconut source)
    """onEvent :: k -> Text -> m () -> KeyEventHandler k m -- for whichever keys the configuration says"""  #45 (line in Coconut source)
    return KeyEventHandler(Handler(description, action), ByEvent(event))  #46 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(onEvent)  #44 (line in Coconut source)


def onKey(key: ToBinding, description: str, action: T.Any) -> KeyEventHandler[T.Any]:  #49 (line in Coconut source)
    """onKey :: ToBinding a => a -> Text -> m () -> KeyEventHandler k m -- always for this one"""  #50 (line in Coconut source)
    return KeyEventHandler(Handler(description, action), ByKey(toBinding(key)))  #51 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(onKey)  #49 (line in Coconut source)


@_coconut_tco  #54 (line in Coconut source)
def _keys_of(config: KeyConfig[T.Any], handler: KeyEventHandler[T.Any]) -> _coconut.typing.Sequence[Binding]:  #54 (line in Coconut source)
    _coconut_case_match_to_0 = handler.kehEventTrigger  #55 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #56 (line in Coconut source)
    if TYPE_CHECKING:  #56 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #56 (line in Coconut source)
        _coconut_match_set_name_key = _coconut_sentinel  #56 (line in Coconut source)
        key = _coconut_sentinel  #56 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, ByKey):  #56 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is ByKey and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, ByKey, 'ByKey', 1)  #56 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #56 (line in Coconut source)
            _coconut_match_set_name_key = _coconut_match_temp_0[0]  #56 (line in Coconut source)
            _coconut_case_match_check_0 = True  #56 (line in Coconut source)
    if _coconut_case_match_check_0:  #56 (line in Coconut source)
        key = _coconut_match_set_name_key  #56 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #56 (line in Coconut source)
        return [key,]  #56 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #57 (line in Coconut source)
        if TYPE_CHECKING:  #57 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #57 (line in Coconut source)
            _coconut_match_set_name_event = _coconut_sentinel  #57 (line in Coconut source)
            event = _coconut_sentinel  #57 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, ByEvent):  #57 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is ByEvent and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, ByEvent, 'ByEvent', 1)  #57 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #57 (line in Coconut source)
                _coconut_match_set_name_event = _coconut_match_temp_1[0]  #57 (line in Coconut source)
                _coconut_case_match_check_0 = True  #57 (line in Coconut source)
        if _coconut_case_match_check_0:  #57 (line in Coconut source)
            event = _coconut_match_set_name_event  #57 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #57 (line in Coconut source)
            _coconut_case_match_to_1 = lookupKeyConfigBindings(config, event)  #57 (line in Coconut source)
            _coconut_case_match_check_1 = False  # type: _coconut.bool  #58 (line in Coconut source)
            if TYPE_CHECKING:  #58 (line in Coconut source)
                _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #58 (line in Coconut source)
                _coconut_match_set_name_keys = _coconut_sentinel  #58 (line in Coconut source)
                keys = _coconut_sentinel  #58 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Just):  #58 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #58 (line in Coconut source)
                if _coconut_match_temp_2 is not None:  #58 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2[0]  #58 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_3, BindingList):  #58 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, BindingList, 'BindingList', 1)  # type: _coconut_matched_fields  #58 (line in Coconut source)
                        if _coconut_match_temp_4 is not None:  #58 (line in Coconut source)
                            _coconut_match_set_name_keys = _coconut_match_temp_4[0]  #58 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #58 (line in Coconut source)
            if _coconut_case_match_check_1:  #58 (line in Coconut source)
                keys = _coconut_match_set_name_keys  #58 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #58 (line in Coconut source)
                return keys  #58 (line in Coconut source)
            if _coconut_case_match_check_1 is False:  #59 (line in Coconut source)
                if TYPE_CHECKING:  #59 (line in Coconut source)
                    _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #59 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, Just):  #59 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #59 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #59 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #59 (line in Coconut source)
                if _coconut_case_match_check_1 is True:  #59 (line in Coconut source)
                    return []  #59 (line in Coconut source)
            if _coconut_case_match_check_1 is False:  #60 (line in Coconut source)
                if TYPE_CHECKING:  #60 (line in Coconut source)
                    _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #60 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, Nothing):  #60 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_fields(_coconut_case_match_to_1, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #60 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #60 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #60 (line in Coconut source)
                if _coconut_case_match_check_1 is True:  #60 (line in Coconut source)
                    return _coconut_tail_call_of(allDefaultBindings)(config, event)  #60 (line in Coconut source)


            if _coconut_case_match_check_1 is False:  #57 (line in Coconut source)
                if TYPE_CHECKING:  #57 (line in Coconut source)
                    _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #57 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #57 (line in Coconut source)
                        _coconut.match_already_handled()  #57 (line in Coconut source)
                    else:  #57 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_case_match_to_1)  #57 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_case_match_to_1)  #57 (line in Coconut source)

            raise _coconut_MatchError('case ByEvent(event) = match lookupKeyConfigBindings(config, event):', _coconut_case_match_to_1)  #57 (line in Coconut source)

    if _coconut_case_match_check_0 is False:  #55 (line in Coconut source)
        if TYPE_CHECKING:  #55 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #55 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, ByKey) or _coconut.isinstance(_coconut_case_match_to_0, ByEvent):  #55 (line in Coconut source)
                _coconut.match_already_handled()  #55 (line in Coconut source)
            else:  #55 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #55 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #55 (line in Coconut source)

    raise _coconut_MatchError('match handler.kehEventTrigger:', _coconut_case_match_to_0)  #55 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_keys_of)  #54 (line in Coconut source)


_coconut_typevar_K_5 = _coconut.typing.TypeVar("_coconut_typevar_K_5", infer_variance=True)  #63 (line in Coconut source)

@_coconut_tco  #63 (line in Coconut source)
def keyDispatcher(  #63 (line in Coconut source)
    config: KeyConfig[_coconut_typevar_K_5], handlers: _coconut.typing.Iterable[KeyEventHandler[_coconut_typevar_K_5]]  #64 (line in Coconut source)
    ) -> Either[T.List[(_coconut.typing.Tuple[Binding, T.List[KeyHandler[_coconut_typevar_K_5]]])], KeyDispatcher[_coconut_typevar_K_5]]:  #65 (line in Coconut source)
    """
    keyDispatcher :: Ord k => KeyConfig k -> [KeyEventHandler k m] ->
        Either [(Binding, [KeyHandler k m])] (KeyDispatcher k m)
    -- Left has the keys that would do more than one thing
    """  #70 (line in Coconut source)
    found = [KeyHandler(handler, key) for handler in handlers for key in _keys_of(config, handler)]  #71 (line in Coconut source)
    by_key = collectby(((lambda _coconut_obj: _coconut_obj.khBinding) if TYPE_CHECKING else _coconut.operator.attrgetter("khBinding")), found)  #72 (line in Coconut source)
    clashes = [(key, list(several)) for key, several in by_key.items() if len(several) > 1]  #73 (line in Coconut source)
    if clashes:  #74 (line in Coconut source)
        return _coconut_tail_call_of(Left)(clashes)  #74 (line in Coconut source)
    return _coconut_tail_call_of(Right)(KeyDispatcher(frozendict(((h.khBinding, h) for h in found))))  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(keyDispatcher)  #63 (line in Coconut source)


@_coconut_tco  #77 (line in Coconut source)
def handleKey(dispatcher: KeyDispatcher[T.Any], key: Key, modifiers: _coconut.typing.Iterable[Modifier]) -> T.Any:  #77 (line in Coconut source)
    """handleKey :: Monad m => KeyDispatcher k m -> Key -> [Modifier] -> m Bool -- was there anything to do for it?"""  #78 (line in Coconut source)
    _coconut_case_match_to_2 = lookupVtyEvent(key, modifiers, dispatcher)  #79 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #80 (line in Coconut source)
    if TYPE_CHECKING:  #80 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #80 (line in Coconut source)
        _coconut_match_set_name_found = _coconut_sentinel  #80 (line in Coconut source)
        found = _coconut_sentinel  #80 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Just):  #80 (line in Coconut source)
        _coconut_match_temp_7 = _coconut_match_fields(_coconut_case_match_to_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #80 (line in Coconut source)
        if _coconut_match_temp_7 is not None:  #80 (line in Coconut source)
            _coconut_match_set_name_found = _coconut_match_temp_7[0]  #80 (line in Coconut source)
            _coconut_case_match_check_2 = True  #80 (line in Coconut source)
    if _coconut_case_match_check_2:  #80 (line in Coconut source)
        found = _coconut_match_set_name_found  #80 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #80 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(const(True), found.khHandler.kehHandler.handlerAction)  #80 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #81 (line in Coconut source)
        if TYPE_CHECKING:  #81 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #81 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Nothing):  #81 (line in Coconut source)
            _coconut_match_temp_8 = _coconut_match_fields(_coconut_case_match_to_2, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #81 (line in Coconut source)
            if _coconut_match_temp_8 is not None:  #81 (line in Coconut source)
                _coconut_case_match_check_2 = True  #81 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #81 (line in Coconut source)
            return _coconut_tail_call_of(pure)(False)  #81 (line in Coconut source)


    if _coconut_case_match_check_2 is False:  #79 (line in Coconut source)
        if TYPE_CHECKING:  #79 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #79 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #79 (line in Coconut source)
                _coconut.match_already_handled()  #79 (line in Coconut source)
            else:  #79 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_2)  #79 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_2)  #79 (line in Coconut source)

    raise _coconut_MatchError('match lookupVtyEvent(key, modifiers, dispatcher):', _coconut_case_match_to_2)  #79 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleKey)  #77 (line in Coconut source)


_coconut_typevar_K_6 = _coconut.typing.TypeVar("_coconut_typevar_K_6", infer_variance=True)  #84 (line in Coconut source)

@_coconut_tco  #84 (line in Coconut source)
def lookupVtyEvent(key: Key, modifiers: _coconut.typing.Iterable[Modifier], dispatcher: KeyDispatcher[_coconut_typevar_K_6]) -> Maybe[KeyHandler[_coconut_typevar_K_6]]:  #84 (line in Coconut source)
    """lookupVtyEvent :: Key -> [Modifier] -> KeyDispatcher k m -> Maybe (KeyHandler k m)"""  #85 (line in Coconut source)
    _coconut_where_wanted_0 = Binding(key, frozenset(modifiers))  #87 (line in Coconut source)


    if _coconut_where_wanted_0 in dispatcher.handlers:  #86 (line in Coconut source)
        return _coconut_tail_call_of(Just)(dispatcher.handlers[_coconut_where_wanted_0])  #86 (line in Coconut source)
    return nothing  #86 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupVtyEvent)  #84 (line in Coconut source)


_coconut_typevar_K_7 = _coconut.typing.TypeVar("_coconut_typevar_K_7", infer_variance=True)  #90 (line in Coconut source)

def lookupEvent(event: _coconut_typevar_K_7, dispatcher: KeyDispatcher[_coconut_typevar_K_7]) -> Maybe[KeyHandler[_coconut_typevar_K_7]]:  #90 (line in Coconut source)
    """lookupEvent :: Eq k => k -> KeyDispatcher k m -> Maybe (KeyHandler k m)"""  #91 (line in Coconut source)
    return next((  #92 (line in Coconut source)
        Just(handler)  #93 (line in Coconut source)
        for handler in dispatcher.handlers.values()  #94 (line in Coconut source)
        if handler.khHandler.kehEventTrigger == ByEvent(event))  #95 (line in Coconut source)
        , nothing)  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupEvent)  #90 (line in Coconut source)


_coconut_typevar_K_8 = _coconut.typing.TypeVar("_coconut_typevar_K_8", infer_variance=True)  #99 (line in Coconut source)

def bindingsForEvent(dispatcher: KeyDispatcher[_coconut_typevar_K_8], event: _coconut_typevar_K_8) -> T.List[Binding]:  #99 (line in Coconut source)
    """bindingsForEvent :: Eq k => KeyDispatcher k m -> k -> [Binding]"""  #100 (line in Coconut source)
    return [  #101 (line in Coconut source)
        key  #102 (line in Coconut source)
        for key, handler in dispatcher.handlers.items()  #103 (line in Coconut source)
        if handler.khHandler.kehEventTrigger == ByEvent(event)]  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bindingsForEvent)  #99 (line in Coconut source)


_coconut_typevar_K_9 = _coconut.typing.TypeVar("_coconut_typevar_K_9", infer_variance=True)  #108 (line in Coconut source)

def keyDispatcherToList(dispatcher: KeyDispatcher[_coconut_typevar_K_9]) -> T.List[(_coconut.typing.Tuple[Binding, KeyHandler[_coconut_typevar_K_9]])]:  #108 (line in Coconut source)
    """keyDispatcherToList :: KeyDispatcher k m -> [(Binding, KeyHandler k m)]"""  #109 (line in Coconut source)
    return list(dispatcher.handlers.items())  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(keyDispatcherToList)  #108 (line in Coconut source)


__all__ = [  #113 (line in Coconut source)
    "EventTrigger",  #114 (line in Coconut source)
    "Handler",  #115 (line in Coconut source)
    "KeyEventHandler",  #116 (line in Coconut source)
    "KeyHandler",  #117 (line in Coconut source)
    "KeyDispatcher",  #118 (line in Coconut source)
    "onEvent",  #119 (line in Coconut source)
    "onKey",  #120 (line in Coconut source)
    "keyDispatcher",  #121 (line in Coconut source)
    "handleKey",  #122 (line in Coconut source)
    "lookupVtyEvent",  #123 (line in Coconut source)
    "lookupEvent",  #124 (line in Coconut source)
    "bindingsForEvent",  #125 (line in Coconut source)
    "keyDispatcherToList",  #126 (line in Coconut source)
    "ByKey",  #127 (line in Coconut source)
    "ByEvent"]  #128 (line in Coconut source)
