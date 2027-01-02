#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x37aec2d0

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Brick/Keybindings/KeyConfig.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Brick.Keybindings.KeyConfig: which keys do what, by default and as someone has
changed them.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.types import Just  #8 (line in Coconut source)
from prelude.base.types import Maybe  #8 (line in Coconut source)
from prelude.base.types import nothing  #8 (line in Coconut source)
from prelude.Brick.Keybindings.KeyEvents import KeyEvents  #9 (line in Coconut source)
from prelude.Brick.Keybindings.Normalize import normalizeKey  #10 (line in Coconut source)
from prelude.Data.List import nub  #11 (line in Coconut source)
from prelude.Data.Maybe import listToMaybe  #12 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KChar  #13 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KFun  #13 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import Key  #13 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import MCtrl  #13 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import MMeta  #13 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import Modifier  #13 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import MShift  #13 (line in Coconut source)


class Binding(_coconut.NamedTuple("Binding", [("kbKey", 'Key'), ("kbMods", 'frozenset[Modifier]')])):  #24 (line in Coconut source)
    """data Binding = Binding {kbKey :: Key, kbMods :: Set Modifier}"""  #25 (line in Coconut source)


    #: class ToBinding a -- a Binding, a Key, or a character
    __slots__ = ()  #24 (line in Coconut source)
    _coconut_is_data = True  #24 (line in Coconut source)
    __match_args__ = ('kbKey', 'kbMods')  #24 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #24 (line in Coconut source)
    def __eq__(self, other):  #24 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #24 (line in Coconut source)
    def __hash__(self):  #24 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #24 (line in Coconut source)
    if not TYPE_CHECKING:  #24 (line in Coconut source)
        kbKey: Key  #24 (line in Coconut source)
        kbMods: frozenset[Modifier]  #24 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #24 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #24 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #24 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #24 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #24 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (kbKey, kbMods,) = _coconut.data_field_getters(2)  #24 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #24 (line in Coconut source)
    def __new__(cls, kbKey: Key, kbMods: frozenset[Modifier]=frozenset()):  #24 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (kbKey, kbMods))  #24 (line in Coconut source)
    if not TYPE_CHECKING:  #24 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #24 (line in Coconut source)
        _field_defaults = {"kbMods": __new__.__defaults__[0]}  #24 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('kbKey', 'kbMods'))  #24 (line in Coconut source)

if TYPE_CHECKING:  #29 (line in Coconut source)
    ToBinding = _coconut.TypeAliasType("ToBinding", '_coconut.typing.Union[Binding, Key, str]')  # type: _coconut.typing.TypeAlias  #29 (line in Coconut source)
else:  #29 (line in Coconut source)
    ToBinding = _coconut_type_alias('ToBinding', '_coconut.typing.Union[Binding, Key, str]', _coconut.globals())  #29 (line in Coconut source)



def binding(key: Key, modifiers: _coconut.typing.Iterable[Modifier]) -> Binding:  #32 (line in Coconut source)
    """binding :: Key -> [Modifier] -> Binding"""  #33 (line in Coconut source)
    _coconut_where_mods_0 = frozenset(modifiers)  #35 (line in Coconut source)


    return Binding(normalizeKey(_coconut_where_mods_0, key), _coconut_where_mods_0)  #34 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(binding)  #32 (line in Coconut source)


if TYPE_CHECKING:  #38 (line in Coconut source)
    def toBinding(x: ToBinding) -> Binding:  #38 (line in Coconut source)
        """bind :: ToBinding a => a -> Binding"""  #38 (line in Coconut source)

        if _coconut.isinstance(x, Binding):  #41 (line in Coconut source)
            _coconut_case_x_0 = x  #41 (line in Coconut source)
            return _coconut_case_x_0  #41 (line in Coconut source)
        if _coconut.isinstance(x, str):  #42 (line in Coconut source)
            c = x  #42 (line in Coconut source)
            return Binding(KChar(c))  #42 (line in Coconut source)
        key = x  #43 (line in Coconut source)
        return Binding(key)  #43 (line in Coconut source)


else:  #38 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'ToBinding', "return": 'Binding'})  #38 (line in Coconut source)
    def toBinding(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #38 (line in Coconut source)
        """bind :: ToBinding a => a -> Binding"""  #38 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #38 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #38 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #38 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #38 (line in Coconut source)
        if not _coconut_match_check_0:  #41 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #41 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #41 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #41 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_0, Binding):  #41 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_0  #41 (line in Coconut source)
                    if not _coconut_match_kwargs:  #41 (line in Coconut source)
                        _coconut_match_check_0 = True  #41 (line in Coconut source)
            if _coconut_match_check_0:  #41 (line in Coconut source)
                x = _coconut_match_set_name_x  #41 (line in Coconut source)

                return x  #41 (line in Coconut source)

        if not _coconut_match_check_0:  #42 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #42 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("c" in _coconut_match_kwargs)):  #42 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("c")  #42 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_1, str):  #42 (line in Coconut source)
                    _coconut_match_set_name_c = _coconut_match_temp_1  #42 (line in Coconut source)
                    if not _coconut_match_kwargs:  #42 (line in Coconut source)
                        _coconut_match_check_0 = True  #42 (line in Coconut source)
            if _coconut_match_check_0:  #42 (line in Coconut source)
                c = _coconut_match_set_name_c  #42 (line in Coconut source)

                return Binding(KChar(c))  #42 (line in Coconut source)

        if not _coconut_match_check_0:  #43 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #43 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("key" in _coconut_match_kwargs)):  #43 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("key")  #43 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_2  #43 (line in Coconut source)
                if not _coconut_match_kwargs:  #43 (line in Coconut source)
                    _coconut_match_check_0 = True  #43 (line in Coconut source)
            if _coconut_match_check_0:  #43 (line in Coconut source)
                key = _coconut_match_set_name_key  #43 (line in Coconut source)

                return Binding(key)  #43 (line in Coconut source)



        if _coconut_match_check_0 is False:  #38 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def toBinding', _coconut_match_args, _coconut_match_kwargs)  #38 (line in Coconut source)




@_coconut_tco  #46 (line in Coconut source)
def _with_modifier(modifier: Modifier, x: ToBinding) -> Binding:  #46 (line in Coconut source)
    _coconut_where_plain_0 = toBinding(x)  #48 (line in Coconut source)


    return _coconut_tail_call_of(binding)(_coconut_where_plain_0.kbKey, _coconut_where_plain_0.kbMods | {modifier})  #47 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_modifier)  #46 (line in Coconut source)


@_coconut_tco  #51 (line in Coconut source)
def meta(x: ToBinding) -> Binding:  #51 (line in Coconut source)
    """meta :: ToBinding a => a -> Binding -- meta("x")"""  #52 (line in Coconut source)
    return _coconut_tail_call_of(_with_modifier)(MMeta(), x)  #53 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(meta)  #51 (line in Coconut source)


@_coconut_tco  #56 (line in Coconut source)
def ctrl(x: ToBinding) -> Binding:  #56 (line in Coconut source)
    """ctrl :: ToBinding a => a -> Binding"""  #57 (line in Coconut source)
    return _coconut_tail_call_of(_with_modifier)(MCtrl(), x)  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ctrl)  #56 (line in Coconut source)


@_coconut_tco  #61 (line in Coconut source)
def shift(x: ToBinding) -> Binding:  #61 (line in Coconut source)
    """shift :: ToBinding a => a -> Binding"""  #62 (line in Coconut source)
    return _coconut_tail_call_of(_with_modifier)(MShift(), x)  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shift)  #61 (line in Coconut source)


def fn(number: int) -> Binding:  #66 (line in Coconut source)
    """fn :: Int -> Binding -- a function key"""  #67 (line in Coconut source)
    return Binding(KFun(number))  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fn)  #66 (line in Coconut source)


class _coconut_union_BindingState(_coconut.union_base):  #71 (line in Coconut source)
    """data BindingState = BindingList [Binding] | Unbound -- what a file says about an event"""  #72 (line in Coconut source)
    __slots__ = ()  #71 (line in Coconut source)
    if TYPE_CHECKING:  #71 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[BindingList], _coconut.typing.Type[Unbound]], ...]]'  #71 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_BindingState]]'  #71 (line in Coconut source)
    else:  #71 (line in Coconut source)
        _coconut_union_variants = ('BindingList', 'Unbound')  #71 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_BindingState = _coconut.class_named(_coconut_py_str('BindingState'))(_coconut_union_BindingState)  #71 (line in Coconut source)
class BindingList(_coconut_union_BindingState, _coconut.NamedTuple("BindingList", [("bindings", '_coconut.typing.Sequence[Binding]')]), _coconut.union_variant):  #73 (line in Coconut source)
    __slots__ = ()  #73 (line in Coconut source)
    _coconut_is_data = True  #73 (line in Coconut source)
    __match_args__ = ('bindings',)  #73 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #73 (line in Coconut source)
    def __eq__(self, other):  #73 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #73 (line in Coconut source)
    def __hash__(self):  #73 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #73 (line in Coconut source)
    if not TYPE_CHECKING:  #73 (line in Coconut source)
        bindings: _coconut.typing.Sequence[Binding]  #73 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #73 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #73 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #73 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #73 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #73 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (bindings,) = _coconut.data_field_getters(1)  #73 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #73 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('bindings',))  #73 (line in Coconut source)
class Unbound(_coconut_union_BindingState, _coconut.collections.namedtuple("Unbound", ()), _coconut.union_variant):  #74 (line in Coconut source)
    __slots__ = ()  #74 (line in Coconut source)
    _coconut_is_data = True  #74 (line in Coconut source)
    __match_args__ = ()  #74 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #74 (line in Coconut source)
    def __eq__(self, other):  #74 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #74 (line in Coconut source)
    def __hash__(self):  #74 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #74 (line in Coconut source)
    if not TYPE_CHECKING:  #74 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #74 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #74 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #74 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #74 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #74 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #74 (line in Coconut source)



if TYPE_CHECKING:  #71 (line in Coconut source)
    BindingState: _coconut.typing.TypeAlias = BindingList | Unbound  #71 (line in Coconut source)
else:  #71 (line in Coconut source)
    _coconut_union_BindingState.__union_variants__ = (BindingList, Unbound)  #71 (line in Coconut source)
    _coconut_union_BindingState.__union__ = _coconut_union_BindingState  #71 (line in Coconut source)
    BindingState = _coconut_union_BindingState  #71 (line in Coconut source)

_coconut_typevar_K_0 = _coconut.typing.TypeVar("_coconut_typevar_K_0", infer_variance=True)  #77 (line in Coconut source)
if TYPE_CHECKING:  #77 (line in Coconut source)
    class _coconut_data_fields_KeyConfig(_coconut.typing.Tuple['KeyEvents[_coconut_typevar_K_0]', 'T.Tuple[(_coconut.typing.Tuple[_coconut_typevar_K_0, _coconut.typing.Sequence[Binding]]), ...]', 'T.Tuple[(_coconut.typing.Tuple[_coconut_typevar_K_0, BindingState]), ...]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_K_0]):  #77 (line in Coconut source)
        __match_args__ = ('keyConfigEvents', 'keyConfigDefaultBindings', 'keyConfigCustomBindings')  #77 (line in Coconut source)
        def __new__(cls,  #77 (line in Coconut source)
            keyConfigEvents: 'KeyEvents[_coconut_typevar_K_0]',  #78 (line in Coconut source)
            keyConfigDefaultBindings: 'T.Tuple[(_coconut.typing.Tuple[_coconut_typevar_K_0, _coconut.typing.Sequence[Binding]]), ...]',  #79 (line in Coconut source)
            keyConfigCustomBindings: 'T.Tuple[(_coconut.typing.Tuple[_coconut_typevar_K_0, BindingState]), ...]'):  #80 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #77 (line in Coconut source)
        @_coconut.property  #77 (line in Coconut source)
        def keyConfigEvents(self) -> 'KeyEvents[_coconut_typevar_K_0]':  #77 (line in Coconut source)
            raise _coconut.NotImplementedError()  #77 (line in Coconut source)
        @_coconut.property  #77 (line in Coconut source)
        def keyConfigDefaultBindings(self) -> 'T.Tuple[(_coconut.typing.Tuple[_coconut_typevar_K_0, _coconut.typing.Sequence[Binding]]), ...]':  #77 (line in Coconut source)
            raise _coconut.NotImplementedError()  #77 (line in Coconut source)
        @_coconut.property  #77 (line in Coconut source)
        def keyConfigCustomBindings(self) -> 'T.Tuple[(_coconut.typing.Tuple[_coconut_typevar_K_0, BindingState]), ...]':  #77 (line in Coconut source)
            raise _coconut.NotImplementedError()  #77 (line in Coconut source)
else:  #77 (line in Coconut source)
    class _coconut_data_fields_KeyConfig(_coconut.NamedTuple("KeyConfig", [("keyConfigEvents", 'KeyEvents[_coconut_typevar_K_0]'), ("keyConfigDefaultBindings", 'T.Tuple[(_coconut.typing.Tuple[_coconut_typevar_K_0, _coconut.typing.Sequence[Binding]]), ...]'), ("keyConfigCustomBindings", 'T.Tuple[(_coconut.typing.Tuple[_coconut_typevar_K_0, BindingState]), ...]')]), _coconut.typing.Generic[_coconut_typevar_K_0]):  #77 (line in Coconut source)
        __slots__ = ()  #77 (line in Coconut source)
class KeyConfig(_coconut_data_fields_KeyConfig[_coconut_typevar_K_0], _coconut.typing.Generic[_coconut_typevar_K_0]):  #77 (line in Coconut source)
    """data KeyConfig k"""  #82 (line in Coconut source)


    __slots__ = ()  #77 (line in Coconut source)
    _coconut_is_data = True  #77 (line in Coconut source)
    __match_args__ = ('keyConfigEvents', 'keyConfigDefaultBindings', 'keyConfigCustomBindings')  #77 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #77 (line in Coconut source)
    def __eq__(self, other):  #77 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #77 (line in Coconut source)
    def __hash__(self):  #77 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #77 (line in Coconut source)
    if not TYPE_CHECKING:  #77 (line in Coconut source)
        keyConfigEvents: KeyEvents[_coconut_typevar_K_0]  #77 (line in Coconut source)
        keyConfigDefaultBindings: T.Tuple[(_coconut.typing.Tuple[_coconut_typevar_K_0, _coconut.typing.Sequence[Binding]]), ...]  #77 (line in Coconut source)
        keyConfigCustomBindings: T.Tuple[(_coconut.typing.Tuple[_coconut_typevar_K_0, BindingState]), ...]  #77 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #77 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #77 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #77 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #77 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #77 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #77 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (keyConfigEvents, keyConfigDefaultBindings, keyConfigCustomBindings,) = _coconut.data_field_getters(3)  #77 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #77 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('keyConfigEvents', 'keyConfigDefaultBindings', 'keyConfigCustomBindings'))  #77 (line in Coconut source)

_coconut_typevar_K_1 = _coconut.typing.TypeVar("_coconut_typevar_K_1", infer_variance=True)  #85 (line in Coconut source)

def newKeyConfig(  #85 (line in Coconut source)
    events: KeyEvents[_coconut_typevar_K_1],  #86 (line in Coconut source)
    defaults: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_K_1, _coconut.typing.Sequence[Binding]])],  #87 (line in Coconut source)
    custom: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_K_1, BindingState])]  #88 (line in Coconut source)
    ) -> KeyConfig[_coconut_typevar_K_1]:  #89 (line in Coconut source)
    """newKeyConfig :: Ord k => KeyEvents k -> [(k, [Binding])] -> [(k, BindingState)] -> KeyConfig k"""  #90 (line in Coconut source)
    return KeyConfig(events, tuple(defaults), tuple(custom))  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newKeyConfig)  #85 (line in Coconut source)


_coconut_typevar_K_2 = _coconut.typing.TypeVar("_coconut_typevar_K_2", infer_variance=True)  #94 (line in Coconut source)

def keyEventMappings(config: KeyConfig[_coconut_typevar_K_2]) -> T.List[(_coconut.typing.Tuple[Binding, frozenset[_coconut_typevar_K_2]])]:  #94 (line in Coconut source)
    """
    keyEventMappings :: Ord k => KeyConfig k -> [(Binding, Set k)]
    -- everything that each key does, to find those that do more than one thing
    """  #98 (line in Coconut source)
    unbound = [  #99 (line in Coconut source)
        event for event, state in config.keyConfigCustomBindings if state == Unbound()]  #100 (line in Coconut source)
    pairs = [  #102 (line in Coconut source)
        (key, event)  #103 (line in Coconut source)
        for event, keys in config.keyConfigDefaultBindings  #104 (line in Coconut source)
        if event not in unbound  #105 (line in Coconut source)
        for key in keys  #106 (line in Coconut source)
        ] + [  #107 (line in Coconut source)
        (key, event)  #108 (line in Coconut source)
        for event, state in config.keyConfigCustomBindings  #109 (line in Coconut source)
        if (_coconut.isinstance)(state, BindingList)  #110 (line in Coconut source)
        for key in state.bindings]  #111 (line in Coconut source)
    return [  #113 (line in Coconut source)
        (key, frozenset((event for other, event in pairs if other == key)))  #114 (line in Coconut source)
        for key in nub((key for key, _ in pairs))]  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(keyEventMappings)  #94 (line in Coconut source)


_coconut_typevar_K_3 = _coconut.typing.TypeVar("_coconut_typevar_K_3", infer_variance=True)  #119 (line in Coconut source)

def lookupKeyConfigBindings(config: KeyConfig[_coconut_typevar_K_3], event: _coconut_typevar_K_3) -> Maybe[BindingState]:  #119 (line in Coconut source)
    """lookupKeyConfigBindings :: Ord k => KeyConfig k -> k -> Maybe BindingState -- only if it's been changed"""  #120 (line in Coconut source)
    return next((  #121 (line in Coconut source)
            Just(state)  #123 (line in Coconut source)
            for other, state in config.keyConfigCustomBindings  #124 (line in Coconut source)
            if other == event),  #125 (line in Coconut source)
        nothing)  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupKeyConfigBindings)  #119 (line in Coconut source)


_coconut_typevar_K_4 = _coconut.typing.TypeVar("_coconut_typevar_K_4", infer_variance=True)  #131 (line in Coconut source)

def allDefaultBindings(config: KeyConfig[_coconut_typevar_K_4], event: _coconut_typevar_K_4) -> _coconut.typing.Sequence[Binding]:  #131 (line in Coconut source)
    """allDefaultBindings :: Ord k => KeyConfig k -> k -> [Binding]"""  #132 (line in Coconut source)
    return next((keys for other, keys in config.keyConfigDefaultBindings if other == event), ())  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(allDefaultBindings)  #131 (line in Coconut source)


_coconut_typevar_K_5 = _coconut.typing.TypeVar("_coconut_typevar_K_5", infer_variance=True)  #136 (line in Coconut source)

@_coconut_tco  #137 (line in Coconut source)
def firstDefaultBinding(config: KeyConfig[_coconut_typevar_K_5], event: _coconut_typevar_K_5) -> Maybe[Binding]:  #136 (line in Coconut source)
    """firstDefaultBinding :: (Show k, Ord k) => KeyConfig k -> k -> Maybe Binding"""  #137 (line in Coconut source)
    return _coconut_tail_call_of(listToMaybe)(allDefaultBindings(config, event))  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(firstDefaultBinding)  #136 (line in Coconut source)


_coconut_typevar_K_6 = _coconut.typing.TypeVar("_coconut_typevar_K_6", infer_variance=True)  #141 (line in Coconut source)

def allActiveBindings(config: KeyConfig[_coconut_typevar_K_6], event: _coconut_typevar_K_6) -> T.List[Binding]:  #141 (line in Coconut source)
    """allActiveBindings :: (Show k, Ord k) => KeyConfig k -> k -> [Binding]"""  #142 (line in Coconut source)
    _coconut_case_match_to_0 = lookupKeyConfigBindings(config, event)  #143 (line in Coconut source)
    if not TYPE_CHECKING:  #144 (line in Coconut source)
        _coconut_match_temp_3 = _coconut_sentinel  #144 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #144 (line in Coconut source)
    if not TYPE_CHECKING:  #144 (line in Coconut source)
        _coconut_case_fact_0 = _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))  #144 (line in Coconut source)
    if TYPE_CHECKING or _coconut_case_fact_0:  #144 (line in Coconut source)
        if TYPE_CHECKING:  #144 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #144 (line in Coconut source)
            _coconut_match_set_name_keys = _coconut.unmatched  #144 (line in Coconut source)
            keys = _coconut.unmatched  #144 (line in Coconut source)
        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #144 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #144 (line in Coconut source)
            if _coconut_match_temp_3 is not None:  #144 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_temp_3[0]  #144 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, BindingList):  #144 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is BindingList and _coconut.len(_coconut_match_temp_4) == 1 else _coconut_match_data_fields(_coconut_match_temp_4, BindingList, 'BindingList', 1)  #144 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #144 (line in Coconut source)
                        _coconut_match_set_name_keys = _coconut_match_temp_5[0]  #144 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #144 (line in Coconut source)
        if _coconut_case_match_check_0:  #144 (line in Coconut source)
            keys = _coconut_match_set_name_keys  #144 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #144 (line in Coconut source)
        return list(nub(keys))  #144 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #145 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0:  #145 (line in Coconut source)
            if TYPE_CHECKING:  #145 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #145 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #145 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_3 is not _coconut_case_match_to_0 else _coconut_case_match_to_0  # type: _coconut_matched_fields  #145 (line in Coconut source)
                if _coconut_match_temp_6 is not None:  #145 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_6[0]  #145 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_7, Unbound):  #145 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_temp_7 if _coconut_type(_coconut_match_temp_7) is Unbound and _coconut.len(_coconut_match_temp_7) == 0 else _coconut_match_data_fields(_coconut_match_temp_7, Unbound, 'Unbound', 0)  #145 (line in Coconut source)
                        if _coconut_match_temp_8 is not None:  #145 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #145 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #145 (line in Coconut source)
            return []  #145 (line in Coconut source)
    return list(nub(allDefaultBindings(config, event)))  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(allActiveBindings)  #141 (line in Coconut source)


_coconut_typevar_K_7 = _coconut.typing.TypeVar("_coconut_typevar_K_7", infer_variance=True)  #149 (line in Coconut source)

@_coconut_tco  #150 (line in Coconut source)
def firstActiveBinding(config: KeyConfig[_coconut_typevar_K_7], event: _coconut_typevar_K_7) -> Maybe[Binding]:  #149 (line in Coconut source)
    """firstActiveBinding :: (Show k, Ord k) => KeyConfig k -> k -> Maybe Binding"""  #150 (line in Coconut source)
    return _coconut_tail_call_of(listToMaybe)(allActiveBindings(config, event))  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(firstActiveBinding)  #149 (line in Coconut source)


__all__ = [  #154 (line in Coconut source)
    "Binding",  #155 (line in Coconut source)
    "binding",  #156 (line in Coconut source)
    "toBinding",  #157 (line in Coconut source)
    "meta",  #158 (line in Coconut source)
    "ctrl",  #159 (line in Coconut source)
    "shift",  #160 (line in Coconut source)
    "fn",  #161 (line in Coconut source)
    "BindingState",  #162 (line in Coconut source)
    "KeyConfig",  #163 (line in Coconut source)
    "newKeyConfig",  #164 (line in Coconut source)
    "keyEventMappings",  #165 (line in Coconut source)
    "lookupKeyConfigBindings",  #166 (line in Coconut source)
    "allDefaultBindings",  #167 (line in Coconut source)
    "firstDefaultBinding",  #168 (line in Coconut source)
    "allActiveBindings",  #169 (line in Coconut source)
    "firstActiveBinding",  #170 (line in Coconut source)
    "ToBinding",  #171 (line in Coconut source)
    "BindingList",  #172 (line in Coconut source)
    "Unbound"]  #173 (line in Coconut source)
