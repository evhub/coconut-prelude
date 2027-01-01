#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x931fc33a

# Compiled with Coconut version 3.4.0-post_dev141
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
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-2])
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



if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #10 (line in Coconut source)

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
from prelude.Graphics.Vty.Input.Events import Key  #23 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import Modifier  #23 (line in Coconut source)


_coconut_typevar_K_0 = _coconut.typing.TypeVar("_coconut_typevar_K_0", infer_variance=True)  #26 (line in Coconut source)
class _coconut_union_EventTrigger(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_K_0]):  #26 (line in Coconut source)
    """data EventTrigger k = ByKey Binding | ByEvent k"""  #27 (line in Coconut source)
    __slots__ = ()  #26 (line in Coconut source)
    if TYPE_CHECKING:  #26 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_EventTrigger[_coconut.typing.Any]], ...]]'  #26 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_EventTrigger[_coconut.typing.Any]]]'  #26 (line in Coconut source)
    else:  #26 (line in Coconut source)
        _coconut_union_variants = ('ByKey', 'ByEvent')  #26 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_EventTrigger = _coconut.class_named(_coconut_py_str('EventTrigger'))(_coconut_union_EventTrigger)  #26 (line in Coconut source)
if TYPE_CHECKING:  #28 (line in Coconut source)
    class _coconut_data_fields_ByKey(_coconut.typing.Tuple['Binding'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_K_0]):  #28 (line in Coconut source)
        __match_args__ = ('key',)  #28 (line in Coconut source)
        def __new__(cls, key: 'Binding') -> 'ByKey[_coconut.typing.Any]':  #28 (line in Coconut source)
            raise _coconut.NotImplementedError()  #28 (line in Coconut source)
        @_coconut.property  #28 (line in Coconut source)
        def key(self) -> 'Binding':  #28 (line in Coconut source)
            raise _coconut.NotImplementedError()  #28 (line in Coconut source)
else:  #28 (line in Coconut source)
    class _coconut_data_fields_ByKey(_coconut.NamedTuple("ByKey", [("key", 'Binding')]), _coconut.typing.Generic[_coconut_typevar_K_0]):  #28 (line in Coconut source)
        __slots__ = ()  #28 (line in Coconut source)
class ByKey(_coconut_union_EventTrigger[_coconut_typevar_K_0], _coconut_data_fields_ByKey[_coconut_typevar_K_0], _coconut.union_variant):  #28 (line in Coconut source)
    __slots__ = ()  #28 (line in Coconut source)
    _coconut_is_data = True  #28 (line in Coconut source)
    __match_args__ = ('key',)  #28 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #28 (line in Coconut source)
    def __eq__(self, other):  #28 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #28 (line in Coconut source)
    def __hash__(self):  #28 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #28 (line in Coconut source)
    if not TYPE_CHECKING:  #28 (line in Coconut source)
        key: Binding  #28 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #28 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #28 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #28 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #28 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #28 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #28 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (key,) = _coconut.data_field_getters(1)  #28 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #28 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('key',))  #28 (line in Coconut source)
if TYPE_CHECKING:  #29 (line in Coconut source)
    class _coconut_data_fields_ByEvent(_coconut.typing.Tuple['_coconut_typevar_K_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_K_0]):  #29 (line in Coconut source)
        __match_args__ = ('event',)  #29 (line in Coconut source)
        def __new__(cls, event: '_coconut_typevar_K_0'):  #29 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #29 (line in Coconut source)
        @_coconut.property  #29 (line in Coconut source)
        def event(self) -> '_coconut_typevar_K_0':  #29 (line in Coconut source)
            raise _coconut.NotImplementedError()  #29 (line in Coconut source)
else:  #29 (line in Coconut source)
    class _coconut_data_fields_ByEvent(_coconut.NamedTuple("ByEvent", [("event", '_coconut_typevar_K_0')]), _coconut.typing.Generic[_coconut_typevar_K_0]):  #29 (line in Coconut source)
        __slots__ = ()  #29 (line in Coconut source)
class ByEvent(_coconut_union_EventTrigger[_coconut_typevar_K_0], _coconut_data_fields_ByEvent[_coconut_typevar_K_0], _coconut.union_variant):  #29 (line in Coconut source)
    __slots__ = ()  #29 (line in Coconut source)
    _coconut_is_data = True  #29 (line in Coconut source)
    __match_args__ = ('event',)  #29 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #29 (line in Coconut source)
    def __eq__(self, other):  #29 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #29 (line in Coconut source)
    def __hash__(self):  #29 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #29 (line in Coconut source)
    if not TYPE_CHECKING:  #29 (line in Coconut source)
        event: _coconut_typevar_K_0  #29 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #29 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #29 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #29 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #29 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #29 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #29 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (event,) = _coconut.data_field_getters(1)  #29 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #29 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('event',))  #29 (line in Coconut source)


if TYPE_CHECKING:  #26 (line in Coconut source)
    EventTrigger: _coconut.typing.TypeAlias = _coconut.typing.Union[ByKey[_coconut_typevar_K_0], ByEvent[_coconut_typevar_K_0]]  #26 (line in Coconut source)
else:  #26 (line in Coconut source)
    _coconut_union_EventTrigger.__union_variants__ = (ByKey, ByEvent)  #26 (line in Coconut source)
    _coconut_union_EventTrigger.__union__ = _coconut_union_EventTrigger  #26 (line in Coconut source)
    EventTrigger = _coconut_union_EventTrigger  #26 (line in Coconut source)

class Handler(_coconut.NamedTuple("Handler", [("handlerDescription", 'str'), ("handlerAction", 'T.Any')])):  #32 (line in Coconut source)
    """data Handler m = Handler {handlerDescription :: Text, handlerAction :: m ()}"""  #33 (line in Coconut source)


    __slots__ = ()  #32 (line in Coconut source)
    _coconut_is_data = True  #32 (line in Coconut source)
    __match_args__ = ('handlerDescription', 'handlerAction')  #32 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #32 (line in Coconut source)
    def __eq__(self, other):  #32 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #32 (line in Coconut source)
    def __hash__(self):  #32 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #32 (line in Coconut source)
    if not TYPE_CHECKING:  #32 (line in Coconut source)
        handlerDescription: str  #32 (line in Coconut source)
        handlerAction: T.Any  #32 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #32 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #32 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #32 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #32 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #32 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (handlerDescription, handlerAction,) = _coconut.data_field_getters(2)  #32 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #32 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('handlerDescription', 'handlerAction'))  #32 (line in Coconut source)

_coconut_typevar_K_1 = _coconut.typing.TypeVar("_coconut_typevar_K_1", infer_variance=True)  #36 (line in Coconut source)
if TYPE_CHECKING:  #36 (line in Coconut source)
    class _coconut_data_fields_KeyEventHandler(_coconut.typing.Tuple['Handler', 'EventTrigger[_coconut_typevar_K_1]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_K_1]):  #36 (line in Coconut source)
        __match_args__ = ('kehHandler', 'kehEventTrigger')  #36 (line in Coconut source)
        def __new__(cls, kehHandler: 'Handler', kehEventTrigger: 'EventTrigger[_coconut_typevar_K_1]'):  #36 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #36 (line in Coconut source)
        @_coconut.property  #36 (line in Coconut source)
        def kehHandler(self) -> 'Handler':  #36 (line in Coconut source)
            raise _coconut.NotImplementedError()  #36 (line in Coconut source)
        @_coconut.property  #36 (line in Coconut source)
        def kehEventTrigger(self) -> 'EventTrigger[_coconut_typevar_K_1]':  #36 (line in Coconut source)
            raise _coconut.NotImplementedError()  #36 (line in Coconut source)
else:  #36 (line in Coconut source)
    class _coconut_data_fields_KeyEventHandler(_coconut.NamedTuple("KeyEventHandler", [("kehHandler", 'Handler'), ("kehEventTrigger", 'EventTrigger[_coconut_typevar_K_1]')]), _coconut.typing.Generic[_coconut_typevar_K_1]):  #36 (line in Coconut source)
        __slots__ = ()  #36 (line in Coconut source)
class KeyEventHandler(_coconut_data_fields_KeyEventHandler[_coconut_typevar_K_1], _coconut.typing.Generic[_coconut_typevar_K_1]):  #36 (line in Coconut source)
    """data KeyEventHandler k m = KeyEventHandler {kehHandler :: Handler m, kehEventTrigger :: EventTrigger k}"""  #37 (line in Coconut source)


    __slots__ = ()  #36 (line in Coconut source)
    _coconut_is_data = True  #36 (line in Coconut source)
    __match_args__ = ('kehHandler', 'kehEventTrigger')  #36 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #36 (line in Coconut source)
    def __eq__(self, other):  #36 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #36 (line in Coconut source)
    def __hash__(self):  #36 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        kehHandler: Handler  #36 (line in Coconut source)
        kehEventTrigger: EventTrigger[_coconut_typevar_K_1]  #36 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #36 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #36 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #36 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #36 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #36 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #36 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (kehHandler, kehEventTrigger,) = _coconut.data_field_getters(2)  #36 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #36 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('kehHandler', 'kehEventTrigger'))  #36 (line in Coconut source)

_coconut_typevar_K_2 = _coconut.typing.TypeVar("_coconut_typevar_K_2", infer_variance=True)  #40 (line in Coconut source)
if TYPE_CHECKING:  #40 (line in Coconut source)
    class _coconut_data_fields_KeyHandler(_coconut.typing.Tuple['KeyEventHandler[_coconut_typevar_K_2]', 'Binding'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_K_2]):  #40 (line in Coconut source)
        __match_args__ = ('khHandler', 'khBinding')  #40 (line in Coconut source)
        def __new__(cls, khHandler: 'KeyEventHandler[_coconut_typevar_K_2]', khBinding: 'Binding'):  #40 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #40 (line in Coconut source)
        @_coconut.property  #40 (line in Coconut source)
        def khHandler(self) -> 'KeyEventHandler[_coconut_typevar_K_2]':  #40 (line in Coconut source)
            raise _coconut.NotImplementedError()  #40 (line in Coconut source)
        @_coconut.property  #40 (line in Coconut source)
        def khBinding(self) -> 'Binding':  #40 (line in Coconut source)
            raise _coconut.NotImplementedError()  #40 (line in Coconut source)
else:  #40 (line in Coconut source)
    class _coconut_data_fields_KeyHandler(_coconut.NamedTuple("KeyHandler", [("khHandler", 'KeyEventHandler[_coconut_typevar_K_2]'), ("khBinding", 'Binding')]), _coconut.typing.Generic[_coconut_typevar_K_2]):  #40 (line in Coconut source)
        __slots__ = ()  #40 (line in Coconut source)
class KeyHandler(_coconut_data_fields_KeyHandler[_coconut_typevar_K_2], _coconut.typing.Generic[_coconut_typevar_K_2]):  #40 (line in Coconut source)
    """data KeyHandler k m = KeyHandler {khHandler :: KeyEventHandler k m, khBinding :: Binding}"""  #41 (line in Coconut source)


    __slots__ = ()  #40 (line in Coconut source)
    _coconut_is_data = True  #40 (line in Coconut source)
    __match_args__ = ('khHandler', 'khBinding')  #40 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #40 (line in Coconut source)
    def __eq__(self, other):  #40 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #40 (line in Coconut source)
    def __hash__(self):  #40 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #40 (line in Coconut source)
    if not TYPE_CHECKING:  #40 (line in Coconut source)
        khHandler: KeyEventHandler[_coconut_typevar_K_2]  #40 (line in Coconut source)
        khBinding: Binding  #40 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #40 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #40 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #40 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #40 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #40 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #40 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (khHandler, khBinding,) = _coconut.data_field_getters(2)  #40 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #40 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('khHandler', 'khBinding'))  #40 (line in Coconut source)

_coconut_typevar_K_3 = _coconut.typing.TypeVar("_coconut_typevar_K_3", infer_variance=True)  #44 (line in Coconut source)
if TYPE_CHECKING:  #44 (line in Coconut source)
    class _coconut_data_fields_KeyDispatcher(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_K_3]):  #44 (line in Coconut source)
        __match_args__ = ('handlers',)  #44 (line in Coconut source)
        def __new__(cls, handlers: 'T.Any') -> 'KeyDispatcher[_coconut.typing.Any]':  #44 (line in Coconut source)
            raise _coconut.NotImplementedError()  #44 (line in Coconut source)
        @_coconut.property  #44 (line in Coconut source)
        def handlers(self) -> 'T.Any':  #44 (line in Coconut source)
            raise _coconut.NotImplementedError()  #44 (line in Coconut source)
else:  #44 (line in Coconut source)
    class _coconut_data_fields_KeyDispatcher(_coconut.NamedTuple("KeyDispatcher", [("handlers", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_K_3]):  #44 (line in Coconut source)
        __slots__ = ()  #44 (line in Coconut source)
class KeyDispatcher(_coconut_data_fields_KeyDispatcher[_coconut_typevar_K_3], _coconut.typing.Generic[_coconut_typevar_K_3]):  #44 (line in Coconut source)
    """newtype KeyDispatcher k m"""  #45 (line in Coconut source)

    __slots__ = ()  #44 (line in Coconut source)
    _coconut_is_data = True  #44 (line in Coconut source)
    __match_args__ = ('handlers',)  #44 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #44 (line in Coconut source)
    def __eq__(self, other):  #44 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #44 (line in Coconut source)
    def __hash__(self):  #44 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #44 (line in Coconut source)
    if not TYPE_CHECKING:  #44 (line in Coconut source)
        handlers: T.Any  #44 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #44 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #44 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #44 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #44 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #44 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (handlers,) = _coconut.data_field_getters(1)  #44 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #44 (line in Coconut source)

    def __repr__(self) -> str:  #47 (line in Coconut source)
        return "<KeyDispatcher>"  #47 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('handlers',))  #47 (line in Coconut source)

_coconut_typevar_K_4 = _coconut.typing.TypeVar("_coconut_typevar_K_4", infer_variance=True)  #50 (line in Coconut source)

def onEvent(event: _coconut_typevar_K_4, description: str, action: T.Any) -> KeyEventHandler[_coconut_typevar_K_4]:  #50 (line in Coconut source)
    """onEvent :: k -> Text -> m () -> KeyEventHandler k m -- for whichever keys the configuration says"""  #51 (line in Coconut source)
    return KeyEventHandler(Handler(description, action), ByEvent(event))  #52 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(onEvent)  #50 (line in Coconut source)


def onKey(key: ToBinding, description: str, action: T.Any) -> KeyEventHandler[T.Any]:  #55 (line in Coconut source)
    """onKey :: ToBinding a => a -> Text -> m () -> KeyEventHandler k m -- always for this one"""  #56 (line in Coconut source)
    return KeyEventHandler(Handler(description, action), ByKey(toBinding(key)))  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(onKey)  #55 (line in Coconut source)


@_coconut_tco  #60 (line in Coconut source)
def _keys_of(config: KeyConfig[T.Any], handler: KeyEventHandler[T.Any]) -> _coconut.typing.Sequence[Binding]:  #60 (line in Coconut source)
    _coconut_case_match_to_0 = handler.kehEventTrigger  #61 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #62 (line in Coconut source)
    if TYPE_CHECKING:  #62 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #62 (line in Coconut source)
        _coconut_match_set_name_key = _coconut.unmatched  #62 (line in Coconut source)
        key = _coconut.unmatched  #62 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, ByKey):  #62 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is ByKey and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, ByKey, 'ByKey', 1)  #62 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #62 (line in Coconut source)
            _coconut_match_set_name_key = _coconut_match_temp_0[0]  #62 (line in Coconut source)
            _coconut_case_match_check_0 = True  #62 (line in Coconut source)
    if _coconut_case_match_check_0:  #62 (line in Coconut source)
        key = _coconut_match_set_name_key  #62 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #62 (line in Coconut source)
        return [key,]  #62 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #63 (line in Coconut source)
        if TYPE_CHECKING:  #63 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #63 (line in Coconut source)
            _coconut_match_set_name_event = _coconut.unmatched  #63 (line in Coconut source)
            event = _coconut.unmatched  #63 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, ByEvent):  #63 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is ByEvent and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, ByEvent, 'ByEvent', 1)  #63 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #63 (line in Coconut source)
                _coconut_match_set_name_event = _coconut_match_temp_1[0]  #63 (line in Coconut source)
                _coconut_case_match_check_0 = True  #63 (line in Coconut source)
        if _coconut_case_match_check_0:  #63 (line in Coconut source)
            event = _coconut_match_set_name_event  #63 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #63 (line in Coconut source)
            _coconut_case_match_to_1 = lookupKeyConfigBindings(config, event)  #63 (line in Coconut source)
            if not TYPE_CHECKING:  #64 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_sentinel  #64 (line in Coconut source)
            _coconut_case_match_check_1 = False  # type: _coconut.bool  #64 (line in Coconut source)
            if not TYPE_CHECKING:  #64 (line in Coconut source)
                _coconut_case_fact_0 = _coconut.isinstance(_coconut_case_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))  #64 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #64 (line in Coconut source)
                if TYPE_CHECKING:  #64 (line in Coconut source)
                    _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #64 (line in Coconut source)
                    _coconut_match_set_name_keys = _coconut.unmatched  #64 (line in Coconut source)
                    keys = _coconut.unmatched  #64 (line in Coconut source)
                if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #64 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #64 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #64 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_temp_2[0]  #64 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_3, BindingList if TYPE_CHECKING or _coconut_type(BindingList) is _coconut_type else _coconut_checkable(BindingList)):  #64 (line in Coconut source)
                            _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, BindingList, 'BindingList', 1)  # type: _coconut_matched_fields  #64 (line in Coconut source)
                            if _coconut_match_temp_4 is not None:  #64 (line in Coconut source)
                                _coconut_match_set_name_keys = _coconut_match_temp_4[0]  #64 (line in Coconut source)
                                _coconut_case_match_check_1 = True  #64 (line in Coconut source)
                if _coconut_case_match_check_1:  #64 (line in Coconut source)
                    keys = _coconut_match_set_name_keys  #64 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #64 (line in Coconut source)
                return keys  #64 (line in Coconut source)
            if _coconut_case_match_check_1 is False:  #65 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0:  #65 (line in Coconut source)
                    if TYPE_CHECKING:  #65 (line in Coconut source)
                        _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #65 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #65 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_2 is not _coconut_case_match_to_1 else _coconut_case_match_to_1  # type: _coconut_matched_fields  #65 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #65 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #65 (line in Coconut source)
                if _coconut_case_match_check_1 is True:  #65 (line in Coconut source)
                    return []  #65 (line in Coconut source)
            if _coconut_case_match_check_1 is False:  #66 (line in Coconut source)
                if TYPE_CHECKING:  #66 (line in Coconut source)
                    _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #66 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #66 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_fields(_coconut_case_match_to_1, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #66 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #66 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #66 (line in Coconut source)
                if _coconut_case_match_check_1 is True:  #66 (line in Coconut source)
                    return _coconut_tail_call_of(allDefaultBindings)(config, event)  #66 (line in Coconut source)


            if _coconut_case_match_check_1 is False:  #63 (line in Coconut source)
                if TYPE_CHECKING:  #63 (line in Coconut source)
                    _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #63 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #63 (line in Coconut source)
                        _coconut.match_already_handled()  #63 (line in Coconut source)
                    else:  #63 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_case_match_to_1)  #63 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_case_match_to_1)  #63 (line in Coconut source)

            raise _coconut_MatchError('case ByEvent(event) = match lookupKeyConfigBindings(config, event):', _coconut_case_match_to_1)  #63 (line in Coconut source)

    if _coconut_case_match_check_0 is False:  #61 (line in Coconut source)
        if TYPE_CHECKING:  #61 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #61 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, ByKey) or _coconut.isinstance(_coconut_case_match_to_0, ByEvent):  #61 (line in Coconut source)
                _coconut.match_already_handled()  #61 (line in Coconut source)
            else:  #61 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #61 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #61 (line in Coconut source)

    raise _coconut_MatchError('match handler.kehEventTrigger:', _coconut_case_match_to_0)  #61 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_keys_of)  #60 (line in Coconut source)


_coconut_typevar_K_5 = _coconut.typing.TypeVar("_coconut_typevar_K_5", infer_variance=True)  #69 (line in Coconut source)

@_coconut_tco  #77 (line in Coconut source)
def keyDispatcher(  #69 (line in Coconut source)
    config: KeyConfig[_coconut_typevar_K_5],  #70 (line in Coconut source)
    handlers: _coconut.typing.Iterable[KeyEventHandler[_coconut_typevar_K_5]]  #71 (line in Coconut source)
    ) -> Either[T.List[(_coconut.typing.Tuple[Binding, T.List[KeyHandler[_coconut_typevar_K_5]]])], KeyDispatcher[_coconut_typevar_K_5]]:  #72 (line in Coconut source)
    """
    keyDispatcher :: Ord k => KeyConfig k -> [KeyEventHandler k m] ->
        Either [(Binding, [KeyHandler k m])] (KeyDispatcher k m)
    -- Left has the keys that would do more than one thing
    """  #77 (line in Coconut source)
    found = [  #78 (line in Coconut source)
        KeyHandler(handler, key)  #79 (line in Coconut source)
        for handler in handlers  #80 (line in Coconut source)
        for key in _keys_of(config, handler)]  #81 (line in Coconut source)
    by_key = collectby(((lambda _coconut_obj: _coconut_obj.khBinding) if TYPE_CHECKING else _coconut.operator.attrgetter("khBinding")), found)  #83 (line in Coconut source)
    clashes = [  #84 (line in Coconut source)
        (key, list(several)) for key, several in by_key.items() if len(several) > 1]  #85 (line in Coconut source)
    if clashes:  #89 (line in Coconut source)
        return _coconut_tail_call_of(Left)(clashes)  #88 (line in Coconut source)
    return _coconut_tail_call_of(Right)(KeyDispatcher(frozendict(((h.khBinding, h) for h in found))))  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(keyDispatcher)  #69 (line in Coconut source)


@_coconut_tco  #94 (line in Coconut source)
def handleKey(  #94 (line in Coconut source)
    dispatcher: KeyDispatcher[T.Any],  #95 (line in Coconut source)
    key: Key,  #96 (line in Coconut source)
    modifiers: _coconut.typing.Iterable[Modifier]  #97 (line in Coconut source)
    ) -> T.Any:  #98 (line in Coconut source)
    """handleKey :: Monad m => KeyDispatcher k m -> Key -> [Modifier] -> m Bool -- was there anything to do for it?"""  #99 (line in Coconut source)
    _coconut_case_match_to_2 = lookupVtyEvent(key, modifiers, dispatcher)  #100 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #101 (line in Coconut source)
    if TYPE_CHECKING:  #101 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #101 (line in Coconut source)
        _coconut_match_set_name_found = _coconut.unmatched  #101 (line in Coconut source)
        found = _coconut.unmatched  #101 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #101 (line in Coconut source)
        _coconut_match_temp_7 = _coconut_match_fields(_coconut_case_match_to_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #101 (line in Coconut source)
        if _coconut_match_temp_7 is not None:  #101 (line in Coconut source)
            _coconut_match_set_name_found = _coconut_match_temp_7[0]  #101 (line in Coconut source)
            _coconut_case_match_check_2 = True  #101 (line in Coconut source)
    if _coconut_case_match_check_2:  #101 (line in Coconut source)
        found = _coconut_match_set_name_found  #101 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #101 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(const(True), found.khHandler.kehHandler.handlerAction)  #101 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #102 (line in Coconut source)
        if TYPE_CHECKING:  #102 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #102 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #102 (line in Coconut source)
            _coconut_match_temp_8 = _coconut_match_fields(_coconut_case_match_to_2, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #102 (line in Coconut source)
            if _coconut_match_temp_8 is not None:  #102 (line in Coconut source)
                _coconut_case_match_check_2 = True  #102 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #102 (line in Coconut source)
            return _coconut_tail_call_of(pure)(False)  #102 (line in Coconut source)


    if _coconut_case_match_check_2 is False:  #100 (line in Coconut source)
        if TYPE_CHECKING:  #100 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #100 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #100 (line in Coconut source)
                _coconut.match_already_handled()  #100 (line in Coconut source)
            else:  #100 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_2)  #100 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_2)  #100 (line in Coconut source)

    raise _coconut_MatchError('match lookupVtyEvent(key, modifiers, dispatcher):', _coconut_case_match_to_2)  #100 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleKey)  #94 (line in Coconut source)


_coconut_typevar_K_6 = _coconut.typing.TypeVar("_coconut_typevar_K_6", infer_variance=True)  #105 (line in Coconut source)

@_coconut_tco  #110 (line in Coconut source)
def lookupVtyEvent(  #105 (line in Coconut source)
    key: Key,  #106 (line in Coconut source)
    modifiers: _coconut.typing.Iterable[Modifier],  #107 (line in Coconut source)
    dispatcher: KeyDispatcher[_coconut_typevar_K_6]  #108 (line in Coconut source)
    ) -> Maybe[KeyHandler[_coconut_typevar_K_6]]:  #109 (line in Coconut source)
    """lookupVtyEvent :: Key -> [Modifier] -> KeyDispatcher k m -> Maybe (KeyHandler k m)"""  #110 (line in Coconut source)
    _coconut_where_wanted_0 = Binding(key, frozenset(modifiers))  #114 (line in Coconut source)


    if _coconut_where_wanted_0 in dispatcher.handlers:  #112 (line in Coconut source)
        return _coconut_tail_call_of(Just)(dispatcher.handlers[_coconut_where_wanted_0])  #112 (line in Coconut source)
    return nothing  #112 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupVtyEvent)  #105 (line in Coconut source)


_coconut_typevar_K_7 = _coconut.typing.TypeVar("_coconut_typevar_K_7", infer_variance=True)  #117 (line in Coconut source)

def lookupEvent(event: _coconut_typevar_K_7, dispatcher: KeyDispatcher[_coconut_typevar_K_7]) -> Maybe[KeyHandler[_coconut_typevar_K_7]]:  #117 (line in Coconut source)
    """lookupEvent :: Eq k => k -> KeyDispatcher k m -> Maybe (KeyHandler k m)"""  #118 (line in Coconut source)
    return next((  #119 (line in Coconut source)
        Just(handler)  #120 (line in Coconut source)
        for handler in dispatcher.handlers.values()  #121 (line in Coconut source)
        if handler.khHandler.kehEventTrigger == ByEvent(event))  #122 (line in Coconut source)
        , nothing)  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupEvent)  #117 (line in Coconut source)


_coconut_typevar_K_8 = _coconut.typing.TypeVar("_coconut_typevar_K_8", infer_variance=True)  #126 (line in Coconut source)

def bindingsForEvent(dispatcher: KeyDispatcher[_coconut_typevar_K_8], event: _coconut_typevar_K_8) -> T.List[Binding]:  #126 (line in Coconut source)
    """bindingsForEvent :: Eq k => KeyDispatcher k m -> k -> [Binding]"""  #127 (line in Coconut source)
    return [  #128 (line in Coconut source)
        key  #129 (line in Coconut source)
        for key, handler in dispatcher.handlers.items()  #130 (line in Coconut source)
        if handler.khHandler.kehEventTrigger == ByEvent(event)]  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bindingsForEvent)  #126 (line in Coconut source)


_coconut_typevar_K_9 = _coconut.typing.TypeVar("_coconut_typevar_K_9", infer_variance=True)  #135 (line in Coconut source)

def keyDispatcherToList(  #135 (line in Coconut source)
    dispatcher: KeyDispatcher[_coconut_typevar_K_9]  #136 (line in Coconut source)
    ) -> T.List[(_coconut.typing.Tuple[Binding, KeyHandler[_coconut_typevar_K_9]])]:  #137 (line in Coconut source)
    """keyDispatcherToList :: KeyDispatcher k m -> [(Binding, KeyHandler k m)]"""  #138 (line in Coconut source)
    return list(dispatcher.handlers.items())  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(keyDispatcherToList)  #135 (line in Coconut source)


__all__ = [  #142 (line in Coconut source)
    "EventTrigger",  #143 (line in Coconut source)
    "Handler",  #144 (line in Coconut source)
    "KeyEventHandler",  #145 (line in Coconut source)
    "KeyHandler",  #146 (line in Coconut source)
    "KeyDispatcher",  #147 (line in Coconut source)
    "onEvent",  #148 (line in Coconut source)
    "onKey",  #149 (line in Coconut source)
    "keyDispatcher",  #150 (line in Coconut source)
    "handleKey",  #151 (line in Coconut source)
    "lookupVtyEvent",  #152 (line in Coconut source)
    "lookupEvent",  #153 (line in Coconut source)
    "bindingsForEvent",  #154 (line in Coconut source)
    "keyDispatcherToList",  #155 (line in Coconut source)
    "ByKey",  #156 (line in Coconut source)
    "ByEvent"]  #157 (line in Coconut source)
