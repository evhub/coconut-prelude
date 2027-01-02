#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2304cc22

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/Graphics/Vega/VegaLite/Data.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Graphics.Vega.VegaLite.Data: values, and lists of them, of any of Vega-Lite's types."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



from prelude.Data.Aeson import toJSON  #3 (line in Coconut source)
from prelude.Graphics.Vega.VegaLite.Specification import properties  #4 (line in Coconut source)
from prelude.Graphics.Vega.VegaLite.Time import AnyDateTime  #5 (line in Coconut source)
__all__ = []  #6 (line in Coconut source)


class _coconut_union_DataValue(_coconut.union_base):  #9 (line in Coconut source)
    """One value."""  #10 (line in Coconut source)
    __slots__ = ()  #9 (line in Coconut source)
    if TYPE_CHECKING:  #9 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Boolean], _coconut.typing.Type[DateTime], _coconut.typing.Type[Number], _coconut.typing.Type[Str], _coconut.typing.Type[NullValue]], ...]]'  #9 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_DataValue]]'  #9 (line in Coconut source)
    else:  #9 (line in Coconut source)
        _coconut_union_variants = ('Boolean', 'DateTime', 'Number', 'Str', 'NullValue')  #9 (line in Coconut source)

    @_coconut_tco  #17 (line in Coconut source)
    @_coconut_match_params(('1 _coconut_match_arg_0', '0 value'))  #17 (line in Coconut source)
    def __toJSON__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #17 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #17 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #17 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #17 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #17 (line in Coconut source)
        if TYPE_CHECKING:  #17 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #17 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #17 (line in Coconut source)
        if not _coconut_match_check_0:  #18 (line in Coconut source)
            if TYPE_CHECKING:  #18 (line in Coconut source)
                _coconut_match_set_name_time = _coconut.unmatched  #18 (line in Coconut source)
                time = _coconut.unmatched  #18 (line in Coconut source)
            if _coconut_match_args_len == 1:  #18 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #18 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, DateTime):  #18 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is DateTime and _coconut.len(_coconut_match_temp_0) == 1 else _coconut_match_data_fields(_coconut_match_temp_0, DateTime, 'DateTime', 1)  #18 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #18 (line in Coconut source)
                        _coconut_match_set_name_time = _coconut_match_temp_1[0]  #18 (line in Coconut source)
                        if not _coconut_match_kwargs:  #18 (line in Coconut source)
                            _coconut_match_check_0 = True  #18 (line in Coconut source)
            if _coconut_match_check_0:  #18 (line in Coconut source)
                time = _coconut_match_set_name_time  #18 (line in Coconut source)

                return _coconut_tail_call_of(toJSON)(properties(time))  #18 (line in Coconut source)

        if not _coconut_match_check_0:  #19 (line in Coconut source)
            if TYPE_CHECKING:  #19 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #19 (line in Coconut source)
            if _coconut_match_args_len == 1:  #19 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #19 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, NullValue):  #19 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is NullValue and _coconut.len(_coconut_match_temp_2) == 0 else _coconut_match_data_fields(_coconut_match_temp_2, NullValue, 'NullValue', 0)  #19 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #19 (line in Coconut source)
                        if not _coconut_match_kwargs:  #19 (line in Coconut source)
                            _coconut_match_check_0 = True  #19 (line in Coconut source)
            if _coconut_match_check_0:  #19 (line in Coconut source)

                return _coconut_tail_call_of(toJSON)(None)  #19 (line in Coconut source)

        if not _coconut_match_check_0:  #20 (line in Coconut source)
            if TYPE_CHECKING:  #20 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #20 (line in Coconut source)
                _coconut_match_set_name_value = _coconut.unmatched  #20 (line in Coconut source)
                value = _coconut.unmatched  #20 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("value" in _coconut_match_kwargs)):  #20 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("value")  #20 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_match_temp_4  #20 (line in Coconut source)
                if not _coconut_match_kwargs:  #20 (line in Coconut source)
                    _coconut_match_check_0 = True  #20 (line in Coconut source)
            if _coconut_match_check_0:  #20 (line in Coconut source)
                value = _coconut_match_set_name_value  #20 (line in Coconut source)

                return _coconut_tail_call_of(toJSON)(value.x)  #20 (line in Coconut source)



        if _coconut_match_check_0 is False:  #17 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def __toJSON__', _coconut_match_args, _coconut_match_kwargs)  #17 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #9 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_DataValue = _coconut.class_named(_coconut_py_str('DataValue'))(_coconut_union_DataValue)  #9 (line in Coconut source)
class Boolean(_coconut_union_DataValue, _coconut.NamedTuple("Boolean", [("x", 'bool')]), _coconut.union_variant):  #11 (line in Coconut source)
    __slots__ = ()  #11 (line in Coconut source)
    _coconut_is_data = True  #11 (line in Coconut source)
    __match_args__ = ('x',)  #11 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #11 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #11 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #11 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #11 (line in Coconut source)
    def __eq__(self, other):  #11 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #11 (line in Coconut source)
    def __hash__(self):  #11 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #11 (line in Coconut source)
    if not TYPE_CHECKING:  #11 (line in Coconut source)
        x: bool  #11 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #11 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #11 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #11 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #11 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #11 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #11 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #11 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #11 (line in Coconut source)
class DateTime(_coconut_union_DataValue, _coconut.NamedTuple("DateTime", [("x", '_coconut.typing.Sequence[AnyDateTime]')]), _coconut.union_variant):  #12 (line in Coconut source)
    __slots__ = ()  #12 (line in Coconut source)
    _coconut_is_data = True  #12 (line in Coconut source)
    __match_args__ = ('x',)  #12 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #12 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #12 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #12 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #12 (line in Coconut source)
    def __eq__(self, other):  #12 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #12 (line in Coconut source)
    def __hash__(self):  #12 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #12 (line in Coconut source)
    if not TYPE_CHECKING:  #12 (line in Coconut source)
        x: _coconut.typing.Sequence[AnyDateTime]  #12 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #12 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #12 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #12 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #12 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #12 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #12 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #12 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #12 (line in Coconut source)
class Number(_coconut_union_DataValue, _coconut.NamedTuple("Number", [("x", 'float')]), _coconut.union_variant):  #13 (line in Coconut source)
    __slots__ = ()  #13 (line in Coconut source)
    _coconut_is_data = True  #13 (line in Coconut source)
    __match_args__ = ('x',)  #13 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #13 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #13 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #13 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #13 (line in Coconut source)
    def __eq__(self, other):  #13 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #13 (line in Coconut source)
    def __hash__(self):  #13 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #13 (line in Coconut source)
    if not TYPE_CHECKING:  #13 (line in Coconut source)
        x: float  #13 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #13 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #13 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #13 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #13 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #13 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #13 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #13 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #13 (line in Coconut source)
class Str(_coconut_union_DataValue, _coconut.NamedTuple("Str", [("x", 'str')]), _coconut.union_variant):  #14 (line in Coconut source)
    __slots__ = ()  #14 (line in Coconut source)
    _coconut_is_data = True  #14 (line in Coconut source)
    __match_args__ = ('x',)  #14 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #14 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #14 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #14 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #14 (line in Coconut source)
    def __eq__(self, other):  #14 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #14 (line in Coconut source)
    def __hash__(self):  #14 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #14 (line in Coconut source)
    if not TYPE_CHECKING:  #14 (line in Coconut source)
        x: str  #14 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #14 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #14 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #14 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #14 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #14 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #14 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #14 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #14 (line in Coconut source)
class NullValue(_coconut_union_DataValue, _coconut.collections.namedtuple("NullValue", ()), _coconut.union_variant):  #15 (line in Coconut source)
    __slots__ = ()  #15 (line in Coconut source)
    _coconut_is_data = True  #15 (line in Coconut source)
    __match_args__ = ()  #15 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #15 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #15 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #15 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #15 (line in Coconut source)
    def __eq__(self, other):  #15 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #15 (line in Coconut source)
    def __hash__(self):  #15 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #15 (line in Coconut source)
    if not TYPE_CHECKING:  #15 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #15 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #15 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #15 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #15 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #15 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #15 (line in Coconut source)

if TYPE_CHECKING:  #9 (line in Coconut source)
    DataValue: _coconut.typing.TypeAlias = Boolean | DateTime | Number | Str | NullValue  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    _coconut_union_DataValue.__union_variants__ = (Boolean, DateTime, Number, Str, NullValue)  #9 (line in Coconut source)
    _coconut_union_DataValue.__union__ = _coconut_union_DataValue  #9 (line in Coconut source)
    DataValue = _coconut_union_DataValue  #9 (line in Coconut source)

class _coconut_union_DataValues(_coconut.union_base):  #23 (line in Coconut source)
    """Several values of one type."""  #24 (line in Coconut source)
    __slots__ = ()  #23 (line in Coconut source)
    if TYPE_CHECKING:  #23 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Booleans], _coconut.typing.Type[DateTimes], _coconut.typing.Type[Numbers], _coconut.typing.Type[Strings]], ...]]'  #23 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_DataValues]]'  #23 (line in Coconut source)
    else:  #23 (line in Coconut source)
        _coconut_union_variants = ('Booleans', 'DateTimes', 'Numbers', 'Strings')  #23 (line in Coconut source)

    @_coconut_tco  #30 (line in Coconut source)
    @_coconut_match_params(('1 _coconut_match_arg_0', '0 values'))  #30 (line in Coconut source)
    def __toJSON__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #30 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #30 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #30 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #30 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #30 (line in Coconut source)
        if TYPE_CHECKING:  #30 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #30 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #30 (line in Coconut source)
        if not _coconut_match_check_1:  #31 (line in Coconut source)
            if TYPE_CHECKING:  #31 (line in Coconut source)
                _coconut_match_set_name_times = _coconut.unmatched  #31 (line in Coconut source)
                times = _coconut.unmatched  #31 (line in Coconut source)
            if _coconut_match_args_len == 1:  #31 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #31 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, DateTimes):  #31 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_temp_5 if _coconut_type(_coconut_match_temp_5) is DateTimes and _coconut.len(_coconut_match_temp_5) == 1 else _coconut_match_data_fields(_coconut_match_temp_5, DateTimes, 'DateTimes', 1)  #31 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #31 (line in Coconut source)
                        _coconut_match_set_name_times = _coconut_match_temp_6[0]  #31 (line in Coconut source)
                        if not _coconut_match_kwargs:  #31 (line in Coconut source)
                            _coconut_match_check_1 = True  #31 (line in Coconut source)
            if _coconut_match_check_1:  #31 (line in Coconut source)
                times = _coconut_match_set_name_times  #31 (line in Coconut source)

                return _coconut_tail_call_of(toJSON)([*map(properties, times),])  #31 (line in Coconut source)

        if not _coconut_match_check_1:  #32 (line in Coconut source)
            if TYPE_CHECKING:  #32 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #32 (line in Coconut source)
                _coconut_match_set_name_values = _coconut.unmatched  #32 (line in Coconut source)
                values = _coconut.unmatched  #32 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("values" in _coconut_match_kwargs)):  #32 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("values")  #32 (line in Coconut source)
                _coconut_match_set_name_values = _coconut_match_temp_7  #32 (line in Coconut source)
                if not _coconut_match_kwargs:  #32 (line in Coconut source)
                    _coconut_match_check_1 = True  #32 (line in Coconut source)
            if _coconut_match_check_1:  #32 (line in Coconut source)
                values = _coconut_match_set_name_values  #32 (line in Coconut source)

                return _coconut_tail_call_of(toJSON)(values.x)  #32 (line in Coconut source)


        if _coconut_match_check_1 is False:  #30 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def __toJSON__', _coconut_match_args, _coconut_match_kwargs)  #30 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #23 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_DataValues = _coconut.class_named(_coconut_py_str('DataValues'))(_coconut_union_DataValues)  #23 (line in Coconut source)
class Booleans(_coconut_union_DataValues, _coconut.NamedTuple("Booleans", [("x", '_coconut.typing.Sequence[bool]')]), _coconut.union_variant):  #25 (line in Coconut source)
    __slots__ = ()  #25 (line in Coconut source)
    _coconut_is_data = True  #25 (line in Coconut source)
    __match_args__ = ('x',)  #25 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #25 (line in Coconut source)
    def __eq__(self, other):  #25 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #25 (line in Coconut source)
    def __hash__(self):  #25 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #25 (line in Coconut source)
    if not TYPE_CHECKING:  #25 (line in Coconut source)
        x: _coconut.typing.Sequence[bool]  #25 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #25 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #25 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #25 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #25 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #25 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #25 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #25 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #25 (line in Coconut source)
class DateTimes(_coconut_union_DataValues, _coconut.NamedTuple("DateTimes", [("x", '_coconut.typing.Sequence[_coconut.typing.Sequence[AnyDateTime]]')]), _coconut.union_variant):  #26 (line in Coconut source)
    __slots__ = ()  #26 (line in Coconut source)
    _coconut_is_data = True  #26 (line in Coconut source)
    __match_args__ = ('x',)  #26 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #26 (line in Coconut source)
    def __eq__(self, other):  #26 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #26 (line in Coconut source)
    def __hash__(self):  #26 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #26 (line in Coconut source)
    if not TYPE_CHECKING:  #26 (line in Coconut source)
        x: _coconut.typing.Sequence[_coconut.typing.Sequence[AnyDateTime]]  #26 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #26 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #26 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #26 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #26 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #26 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #26 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #26 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #26 (line in Coconut source)
class Numbers(_coconut_union_DataValues, _coconut.NamedTuple("Numbers", [("x", '_coconut.typing.Sequence[float]')]), _coconut.union_variant):  #27 (line in Coconut source)
    __slots__ = ()  #27 (line in Coconut source)
    _coconut_is_data = True  #27 (line in Coconut source)
    __match_args__ = ('x',)  #27 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #27 (line in Coconut source)
    def __eq__(self, other):  #27 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #27 (line in Coconut source)
    def __hash__(self):  #27 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #27 (line in Coconut source)
    if not TYPE_CHECKING:  #27 (line in Coconut source)
        x: _coconut.typing.Sequence[float]  #27 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #27 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #27 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #27 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #27 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #27 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #27 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #27 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #27 (line in Coconut source)
class Strings(_coconut_union_DataValues, _coconut.NamedTuple("Strings", [("x", '_coconut.typing.Sequence[str]')]), _coconut.union_variant):  #28 (line in Coconut source)
    __slots__ = ()  #28 (line in Coconut source)
    _coconut_is_data = True  #28 (line in Coconut source)
    __match_args__ = ('x',)  #28 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #28 (line in Coconut source)
    def __eq__(self, other):  #28 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #28 (line in Coconut source)
    def __hash__(self):  #28 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #28 (line in Coconut source)
    if not TYPE_CHECKING:  #28 (line in Coconut source)
        x: _coconut.typing.Sequence[str]  #28 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #28 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #28 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #28 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #28 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #28 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #28 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #28 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #28 (line in Coconut source)
if TYPE_CHECKING:  #23 (line in Coconut source)
    DataValues: _coconut.typing.TypeAlias = Booleans | DateTimes | Numbers | Strings  #23 (line in Coconut source)
else:  #23 (line in Coconut source)
    _coconut_union_DataValues.__union_variants__ = (Booleans, DateTimes, Numbers, Strings)  #23 (line in Coconut source)
    _coconut_union_DataValues.__union__ = _coconut_union_DataValues  #23 (line in Coconut source)
    DataValues = _coconut_union_DataValues  #23 (line in Coconut source)
