#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x3840d17e

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../prelude-source/Text/Wrap.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Wrap (the word-wrap package): breaking text into lines that fit.

    wrapText(defaultWrapSettings, 11, "the quick brown fox") == "the quick\nbrown fox"
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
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



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #7 (line in Coconut source)
from itertools import groupby  #8 (line in Coconut source)

from prelude.util import deriving  #10 (line in Coconut source)


class _coconut_union_FillStrategy(_coconut.union_base):  #13 (line in Coconut source)
    """data FillStrategy = NoFill | FillIndent Int | FillPrefix Text -- what goes before a line"""  #14 (line in Coconut source)
    __slots__ = ()  #13 (line in Coconut source)
    if TYPE_CHECKING:  #13 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[NoFill], _coconut.typing.Type[FillIndent], _coconut.typing.Type[FillPrefix]], ...]]'  #13 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_FillStrategy]]'  #13 (line in Coconut source)
    else:  #13 (line in Coconut source)
        _coconut_union_variants = ('NoFill', 'FillIndent', 'FillPrefix')  #13 (line in Coconut source)
_coconut.class_named(_coconut_py_str('FillStrategy'))(_coconut_union_FillStrategy)  #13 (line in Coconut source)
class NoFill(_coconut_union_FillStrategy, _coconut.collections.namedtuple("NoFill", ()), _coconut.union_variant):  #15 (line in Coconut source)
    __slots__ = ()  #15 (line in Coconut source)
    _coconut_is_data = True  #15 (line in Coconut source)
    __match_args__ = ()  #15 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #15 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #15 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #15 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #15 (line in Coconut source)
    def __eq__(self, other):  #15 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #15 (line in Coconut source)
    def __hash__(self):  #15 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #15 (line in Coconut source)
    if not TYPE_CHECKING:  #15 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #15 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #15 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #15 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #15 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #15 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #15 (line in Coconut source)

class FillIndent(_coconut_union_FillStrategy, _coconut.typing.NamedTuple("FillIndent", [("width", 'int')]), _coconut.union_variant):  #16 (line in Coconut source)
    __slots__ = ()  #16 (line in Coconut source)
    _coconut_is_data = True  #16 (line in Coconut source)
    __match_args__ = ('width',)  #16 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #16 (line in Coconut source)
    def __eq__(self, other):  #16 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #16 (line in Coconut source)
    def __hash__(self):  #16 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #16 (line in Coconut source)
    if not TYPE_CHECKING:  #16 (line in Coconut source)
        width: int  #16 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #16 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #16 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #16 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #16 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #16 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (width,) = _coconut.data_field_getters(1)  #16 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #16 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('width',))  #16 (line in Coconut source)
class FillPrefix(_coconut_union_FillStrategy, _coconut.typing.NamedTuple("FillPrefix", [("prefix", 'str')]), _coconut.union_variant):  #17 (line in Coconut source)
    __slots__ = ()  #17 (line in Coconut source)
    _coconut_is_data = True  #17 (line in Coconut source)
    __match_args__ = ('prefix',)  #17 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #17 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #17 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #17 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #17 (line in Coconut source)
    def __eq__(self, other):  #17 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #17 (line in Coconut source)
    def __hash__(self):  #17 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #17 (line in Coconut source)
    if not TYPE_CHECKING:  #17 (line in Coconut source)
        prefix: str  #17 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #17 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #17 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #17 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #17 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #17 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (prefix,) = _coconut.data_field_getters(1)  #17 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #17 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('prefix',))  #17 (line in Coconut source)


if TYPE_CHECKING:  #13 (line in Coconut source)
    FillStrategy = NoFill | FillIndent | FillPrefix  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    _coconut_union_FillStrategy.__union_variants__ = (NoFill, FillIndent, FillPrefix)  #13 (line in Coconut source)
    _coconut_union_FillStrategy.__union__ = _coconut_union_FillStrategy  #13 (line in Coconut source)
    FillStrategy = _coconut_union_FillStrategy  #13 (line in Coconut source)

deriving("Read")(FillStrategy)  #20 (line in Coconut source)


class _coconut_union_FillScope(_coconut.union_base):  #23 (line in Coconut source)
    """data FillScope = FillAfterFirst | FillAll -- which lines it goes before"""  #24 (line in Coconut source)
    __slots__ = ()  #23 (line in Coconut source)
    if TYPE_CHECKING:  #23 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[FillAfterFirst], _coconut.typing.Type[FillAll]], ...]]'  #23 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_FillScope]]'  #23 (line in Coconut source)
    else:  #23 (line in Coconut source)
        _coconut_union_variants = ('FillAfterFirst', 'FillAll')  #23 (line in Coconut source)
_coconut.class_named(_coconut_py_str('FillScope'))(_coconut_union_FillScope)  #23 (line in Coconut source)
class FillAfterFirst(_coconut_union_FillScope, _coconut.collections.namedtuple("FillAfterFirst", ()), _coconut.union_variant):  #25 (line in Coconut source)
    __slots__ = ()  #25 (line in Coconut source)
    _coconut_is_data = True  #25 (line in Coconut source)
    __match_args__ = ()  #25 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #25 (line in Coconut source)
    def __eq__(self, other):  #25 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #25 (line in Coconut source)
    def __hash__(self):  #25 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #25 (line in Coconut source)
    if not TYPE_CHECKING:  #25 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #25 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #25 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #25 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #25 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #25 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #25 (line in Coconut source)

class FillAll(_coconut_union_FillScope, _coconut.collections.namedtuple("FillAll", ()), _coconut.union_variant):  #26 (line in Coconut source)
    __slots__ = ()  #26 (line in Coconut source)
    _coconut_is_data = True  #26 (line in Coconut source)
    __match_args__ = ()  #26 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #26 (line in Coconut source)
    def __eq__(self, other):  #26 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #26 (line in Coconut source)
    def __hash__(self):  #26 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #26 (line in Coconut source)
    if not TYPE_CHECKING:  #26 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #26 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #26 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #26 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #26 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #26 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #26 (line in Coconut source)



if TYPE_CHECKING:  #23 (line in Coconut source)
    FillScope = FillAfterFirst | FillAll  #23 (line in Coconut source)
else:  #23 (line in Coconut source)
    _coconut_union_FillScope.__union_variants__ = (FillAfterFirst, FillAll)  #23 (line in Coconut source)
    _coconut_union_FillScope.__union__ = _coconut_union_FillScope  #23 (line in Coconut source)
    FillScope = _coconut_union_FillScope  #23 (line in Coconut source)

deriving("Read")(FillScope)  #29 (line in Coconut source)


class WrapSettings(_coconut.typing.NamedTuple("WrapSettings", [("preserveIndentation", 'bool'), ("breakLongWords", 'bool'), ("fillStrategy", 'FillStrategy'), ("fillScope", 'FillScope')])):  #32 (line in Coconut source)
    """
    data WrapSettings = WrapSettings {preserveIndentation, breakLongWords :: Bool, fillStrategy :: FillStrategy,
        fillScope :: FillScope}
    """  #41 (line in Coconut source)


    __slots__ = ()  #32 (line in Coconut source)
    _coconut_is_data = True  #32 (line in Coconut source)
    __match_args__ = ('preserveIndentation', 'breakLongWords', 'fillStrategy', 'fillScope')  #32 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #32 (line in Coconut source)
    def __eq__(self, other):  #32 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #32 (line in Coconut source)
    def __hash__(self):  #32 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #32 (line in Coconut source)
    if not TYPE_CHECKING:  #32 (line in Coconut source)
        preserveIndentation: bool  #32 (line in Coconut source)
        breakLongWords: bool  #32 (line in Coconut source)
        fillStrategy: FillStrategy  #32 (line in Coconut source)
        fillScope: FillScope  #32 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #32 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #32 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #32 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #32 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #32 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (preserveIndentation, breakLongWords, fillStrategy, fillScope,) = _coconut.data_field_getters(4)  #32 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #32 (line in Coconut source)
    def __new__(cls,  #32 (line in Coconut source)
        preserveIndentation: bool=False,  #33 (line in Coconut source)
        breakLongWords: bool=False,  #34 (line in Coconut source)
        fillStrategy: FillStrategy=NoFill(),  #35 (line in Coconut source)
        fillScope: FillScope=FillAfterFirst()):  #36 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (preserveIndentation, breakLongWords, fillStrategy, fillScope))  #32 (line in Coconut source)
    if not TYPE_CHECKING:  #32 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3]}  #32 (line in Coconut source)
        _field_defaults = {"preserveIndentation": __new__.__defaults__[0], "breakLongWords": __new__.__defaults__[1], "fillStrategy": __new__.__defaults__[2], "fillScope": __new__.__defaults__[3]}  #32 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('preserveIndentation', 'breakLongWords', 'fillStrategy', 'fillScope'))  #32 (line in Coconut source)

deriving("Read")(WrapSettings)  #44 (line in Coconut source)


#: defaultWrapSettings :: WrapSettings
defaultWrapSettings = WrapSettings()  #48 (line in Coconut source)


if TYPE_CHECKING:  #51 (line in Coconut source)
    def _fill(strategy: FillStrategy) -> str:  #51 (line in Coconut source)

        if _coconut.isinstance(strategy, NoFill):  #53 (line in Coconut source)
            return ""  #53 (line in Coconut source)
        if _coconut.isinstance(strategy, FillIndent):  #54 (line in Coconut source)
            n = strategy.width  #54 (line in Coconut source)
            return " " * n  #54 (line in Coconut source)
        if _coconut.isinstance(strategy, FillPrefix):  #55 (line in Coconut source)
            prefix = strategy.prefix  #55 (line in Coconut source)
            return prefix  #55 (line in Coconut source)


        raise _coconut.NotImplementedError  #51 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(strategy: FillStrategy) -> None:  #51 (line in Coconut source)
        if _coconut.isinstance(strategy, NoFill) or _coconut.isinstance(strategy, FillIndent) or _coconut.isinstance(strategy, FillPrefix):  #51 (line in Coconut source)
            pass  #51 (line in Coconut source)
        else:  #51 (line in Coconut source)
            _coconut.match_must_be_total(strategy)  #51 (line in Coconut source)

else:  #51 (line in Coconut source)
    @_coconut_match_params('1 strategy', {"strategy": 'FillStrategy', "return": 'str'})  #51 (line in Coconut source)
    def _fill(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #51 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #51 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #51 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #51 (line in Coconut source)
        if not _coconut_match_check_0:  #53 (line in Coconut source)
            if _coconut_match_args_len == 1:  #53 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #53 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, NoFill):  #53 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is NoFill and _coconut.len(_coconut_match_temp_0) == 0 else _coconut_match_data_fields(_coconut_match_temp_0, NoFill, 'NoFill', 0)  #53 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #53 (line in Coconut source)
                        if not _coconut_match_kwargs:  #53 (line in Coconut source)
                            _coconut_match_check_0 = True  #53 (line in Coconut source)
            if _coconut_match_check_0:  #53 (line in Coconut source)

                return ""  #53 (line in Coconut source)

        if not _coconut_match_check_0:  #54 (line in Coconut source)
            if _coconut_match_args_len == 1:  #54 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #54 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, FillIndent):  #54 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is FillIndent and _coconut.len(_coconut_match_temp_2) == 1 else _coconut_match_data_fields(_coconut_match_temp_2, FillIndent, 'FillIndent', 1)  #54 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #54 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_3[0]  #54 (line in Coconut source)
                        if not _coconut_match_kwargs:  #54 (line in Coconut source)
                            _coconut_match_check_0 = True  #54 (line in Coconut source)
            if _coconut_match_check_0:  #54 (line in Coconut source)
                n = _coconut_match_set_name_n  #54 (line in Coconut source)

                return " " * n  #54 (line in Coconut source)

        if not _coconut_match_check_0:  #55 (line in Coconut source)
            if _coconut_match_args_len == 1:  #55 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #55 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, FillPrefix):  #55 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is FillPrefix and _coconut.len(_coconut_match_temp_4) == 1 else _coconut_match_data_fields(_coconut_match_temp_4, FillPrefix, 'FillPrefix', 1)  #55 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #55 (line in Coconut source)
                        _coconut_match_set_name_prefix = _coconut_match_temp_5[0]  #55 (line in Coconut source)
                        if not _coconut_match_kwargs:  #55 (line in Coconut source)
                            _coconut_match_check_0 = True  #55 (line in Coconut source)
            if _coconut_match_check_0:  #55 (line in Coconut source)
                prefix = _coconut_match_set_name_prefix  #55 (line in Coconut source)

                return prefix  #55 (line in Coconut source)



        if _coconut_match_check_0 is False:  #51 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _fill:', _coconut_match_args, _coconut_match_kwargs)  #51 (line in Coconut source)




def wrapText(settings: WrapSettings, width: int, text: str) -> str:  #58 (line in Coconut source)
    """wrapText :: WrapSettings -> Int -> Text -> Text"""  #59 (line in Coconut source)
    return "\n".join(wrapTextToLines(settings, width, text))  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(wrapText)  #58 (line in Coconut source)


def wrapTextToLines(settings: WrapSettings, width: int, text: str) -> T.List[str]:  #63 (line in Coconut source)
    """wrapTextToLines :: WrapSettings -> Int -> Text -> [Text] -- each of its lines is wrapped by itself"""  #64 (line in Coconut source)
    return (  #65 (line in Coconut source)
        (list)(  #69 (line in Coconut source)
        (flatten)(  #68 (line in Coconut source)
        (map)(_coconut_partial(_wrap_line, settings, width),  #67 (line in Coconut source)
        _lines(text)))))  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(wrapTextToLines)  #63 (line in Coconut source)


def _lines(text: str) -> T.List[str]:  #73 (line in Coconut source)
    """Data.Text's lines: a line break at the end doesn't start another line."""  #74 (line in Coconut source)
    return text.split("\n")[:None if text and not text.endswith("\n") else -1]  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lines)  #73 (line in Coconut source)


def _wrap_line(settings: WrapSettings, width: int, line: str) -> T.List[str]:  #78 (line in Coconut source)
    words = line.lstrip()  #79 (line in Coconut source)
    indent = line[:len(line) - len(words)][:max(0, width - 1)] if settings.preserveIndentation else ""  #80 (line in Coconut source)
    fill = _fill(settings.fillStrategy)  #81 (line in Coconut source)
    first_fill = fill if settings.fillScope == FillAll() else ""  #82 (line in Coconut source)
    limits = [width - len(indent) - len(f) for f in (first_fill, fill)]  #83 (line in Coconut source)
    tokens = ["".join(run) for _, run in groupby(words if settings.preserveIndentation else line, str.isspace)]  #84 (line in Coconut source)
    wrapped = _wrap(settings.breakLongWords, limits[0], limits[1], tokens, [])  #85 (line in Coconut source)
    return [indent + (fill if n else first_fill) + text for n, text in enumerate(wrapped)]  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wrap_line)  #78 (line in Coconut source)


@_coconut_tco  #89 (line in Coconut source)
def _wrap(break_words: bool, limit: int, rest_limit: int, tokens: T.List[str], done: T.List[str]) -> T.List[str]:  #89 (line in Coconut source)
    while True:  #89 (line in Coconut source)
        if not tokens or len(tokens) == 1 and tokens[0].isspace():  #90 (line in Coconut source)
            return done + ["",]  #91 (line in Coconut source)
        line, rest = _break(break_words, limit, tokens)  #92 (line in Coconut source)
        text = "".join(line).rstrip()  #93 (line in Coconut source)
        if rest:  #94 (line in Coconut source)
            try:  #94 (line in Coconut source)
                _coconut_tre_check_0 = _wrap is _coconut_recursive_func_0  #94 (line in Coconut source)
            except _coconut.NameError:  #94 (line in Coconut source)
                _coconut_tre_check_0 = False  #94 (line in Coconut source)
            if _coconut_tre_check_0:  #94 (line in Coconut source)
                (break_words, limit, rest_limit, tokens, done,) = (break_words, rest_limit, rest_limit, rest, done + [text,],)  #94 (line in Coconut source)
                continue  #94 (line in Coconut source)
            else:  #94 (line in Coconut source)
                return _coconut_tail_call_of(_wrap)(break_words, rest_limit, rest_limit, rest, done + [text,])  #94 (line in Coconut source)
        return done + [text,]  #94 (line in Coconut source)
        return None  #89 (line in Coconut source)


_coconut_recursive_func_0 = _wrap  #89 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wrap)  #89 (line in Coconut source)


def _break(break_words: bool, limit: int, tokens: T.List[str]) -> (_coconut.typing.Tuple[T.List[str], T.List[str]]):  #97 (line in Coconut source)
    """The tokens that fit on a line, and what goes on the next."""  #98 (line in Coconut source)
    widths = (  #99 (line in Coconut source)
        (list)(  #102 (line in Coconut source)
        (scan)(  #101 (line in Coconut source)
        _coconut.operator.add, [len(token) for token in tokens])))  #100 (line in Coconut source)
    fits = next((n for n, w in enumerate(widths) if w > limit), len(tokens))  #104 (line in Coconut source)
    line, rest = tokens[:fits], tokens[fits:]  #105 (line in Coconut source)
    used = widths[fits - 1] if fits else 0  #106 (line in Coconut source)
    if not rest or rest[0].isspace():  #107 (line in Coconut source)
        return line, rest[1:]  #108 (line in Coconut source)
    if used:  #109 (line in Coconut source)
        return line, rest  #110 (line in Coconut source)
# (a word that's too long by itself)
    first, after = rest[0], rest[1:]  #112 (line in Coconut source)
    line_, rest_ = ([first[:limit],], [first[limit:], *after]) if break_words and limit > 0 else ([first,], after)  #113 (line in Coconut source)
    return line + line_, rest_[1:] if rest_ and rest_[0].isspace() else rest_  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_break)  #97 (line in Coconut source)


__all__ = [  #117 (line in Coconut source)
    "FillStrategy",  #118 (line in Coconut source)
    "FillScope",  #119 (line in Coconut source)
    "WrapSettings",  #120 (line in Coconut source)
    "defaultWrapSettings",  #121 (line in Coconut source)
    "wrapText",  #122 (line in Coconut source)
    "wrapTextToLines",  #123 (line in Coconut source)
    "NoFill",  #124 (line in Coconut source)
    "FillIndent",  #125 (line in Coconut source)
    "FillPrefix",  #126 (line in Coconut source)
    "FillAfterFirst",  #127 (line in Coconut source)
    "FillAll"]  #128 (line in Coconut source)
