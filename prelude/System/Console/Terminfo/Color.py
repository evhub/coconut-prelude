#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1a431b07

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/System/Console/Terminfo/Color.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
System.Console.Terminfo.Color: the colors of text.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



from prelude.base.do_notation import do  #5 (line in Coconut source)
from prelude.base.classes import alt  #6 (line in Coconut source)
from prelude.base.classes import pure  #6 (line in Coconut source)
from prelude.System.Console.Terminfo.Base import Capability  #7 (line in Coconut source)
from prelude.System.Console.Terminfo.Base import tiGetNum  #7 (line in Coconut source)
from prelude.System.Console.Terminfo.Base import tiGetOutput  #7 (line in Coconut source)
from prelude.System.Console.Terminfo.Base import tiGetOutput1  #7 (line in Coconut source)

#: termColors :: Capability Int -- the most colors that can be shown
termColors: Capability[int] = tiGetNum("colors")  #15 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #15 (line in Coconut source)


class _coconut_union_Color(_coconut.union_base):  #18 (line in Coconut source)
    """
    data Color = Black | Red | Green | Yellow | Blue | Magenta | Cyan | White | ColorNumber Int
    """  #21 (line in Coconut source)
    __slots__ = ()  #18 (line in Coconut source)
    if TYPE_CHECKING:  #18 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Black], _coconut.typing.Type[Red], _coconut.typing.Type[Green], _coconut.typing.Type[Yellow], _coconut.typing.Type[Blue], _coconut.typing.Type[Magenta], _coconut.typing.Type[Cyan], _coconut.typing.Type[White], _coconut.typing.Type[ColorNumber]], ...]]'  #18 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Color]]'  #18 (line in Coconut source)
    else:  #18 (line in Coconut source)
        _coconut_union_variants = ('Black', 'Red', 'Green', 'Yellow', 'Blue', 'Magenta', 'Cyan', 'White', 'ColorNumber')  #18 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Color = _coconut.class_named(_coconut_py_str('Color'))(_coconut_union_Color)  #18 (line in Coconut source)
class Black(_coconut_union_Color, _coconut.collections.namedtuple("Black", ()), _coconut.union_variant):  #22 (line in Coconut source)
    __slots__ = ()  #22 (line in Coconut source)
    _coconut_is_data = True  #22 (line in Coconut source)
    __match_args__ = ()  #22 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #22 (line in Coconut source)
    def __eq__(self, other):  #22 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #22 (line in Coconut source)
    def __hash__(self):  #22 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #22 (line in Coconut source)
    if not TYPE_CHECKING:  #22 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #22 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #22 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #22 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #22 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #22 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #22 (line in Coconut source)

class Red(_coconut_union_Color, _coconut.collections.namedtuple("Red", ()), _coconut.union_variant):  #23 (line in Coconut source)
    __slots__ = ()  #23 (line in Coconut source)
    _coconut_is_data = True  #23 (line in Coconut source)
    __match_args__ = ()  #23 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #23 (line in Coconut source)
    def __eq__(self, other):  #23 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #23 (line in Coconut source)
    def __hash__(self):  #23 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #23 (line in Coconut source)
    if not TYPE_CHECKING:  #23 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #23 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #23 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #23 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #23 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #23 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #23 (line in Coconut source)

class Green(_coconut_union_Color, _coconut.collections.namedtuple("Green", ()), _coconut.union_variant):  #24 (line in Coconut source)
    __slots__ = ()  #24 (line in Coconut source)
    _coconut_is_data = True  #24 (line in Coconut source)
    __match_args__ = ()  #24 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #24 (line in Coconut source)
    def __eq__(self, other):  #24 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #24 (line in Coconut source)
    def __hash__(self):  #24 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #24 (line in Coconut source)
    if not TYPE_CHECKING:  #24 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #24 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #24 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #24 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #24 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #24 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #24 (line in Coconut source)

class Yellow(_coconut_union_Color, _coconut.collections.namedtuple("Yellow", ()), _coconut.union_variant):  #25 (line in Coconut source)
    __slots__ = ()  #25 (line in Coconut source)
    _coconut_is_data = True  #25 (line in Coconut source)
    __match_args__ = ()  #25 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #25 (line in Coconut source)
    def __eq__(self, other):  #25 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #25 (line in Coconut source)
    def __hash__(self):  #25 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #25 (line in Coconut source)
    if not TYPE_CHECKING:  #25 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #25 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #25 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #25 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #25 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #25 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #25 (line in Coconut source)

class Blue(_coconut_union_Color, _coconut.collections.namedtuple("Blue", ()), _coconut.union_variant):  #26 (line in Coconut source)
    __slots__ = ()  #26 (line in Coconut source)
    _coconut_is_data = True  #26 (line in Coconut source)
    __match_args__ = ()  #26 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #26 (line in Coconut source)
    def __eq__(self, other):  #26 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #26 (line in Coconut source)
    def __hash__(self):  #26 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #26 (line in Coconut source)
    if not TYPE_CHECKING:  #26 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #26 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #26 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #26 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #26 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #26 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #26 (line in Coconut source)

class Magenta(_coconut_union_Color, _coconut.collections.namedtuple("Magenta", ()), _coconut.union_variant):  #27 (line in Coconut source)
    __slots__ = ()  #27 (line in Coconut source)
    _coconut_is_data = True  #27 (line in Coconut source)
    __match_args__ = ()  #27 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #27 (line in Coconut source)
    def __eq__(self, other):  #27 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #27 (line in Coconut source)
    def __hash__(self):  #27 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #27 (line in Coconut source)
    if not TYPE_CHECKING:  #27 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #27 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #27 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #27 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #27 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #27 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #27 (line in Coconut source)

class Cyan(_coconut_union_Color, _coconut.collections.namedtuple("Cyan", ()), _coconut.union_variant):  #28 (line in Coconut source)
    __slots__ = ()  #28 (line in Coconut source)
    _coconut_is_data = True  #28 (line in Coconut source)
    __match_args__ = ()  #28 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #28 (line in Coconut source)
    def __eq__(self, other):  #28 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #28 (line in Coconut source)
    def __hash__(self):  #28 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #28 (line in Coconut source)
    if not TYPE_CHECKING:  #28 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #28 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #28 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #28 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #28 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #28 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #28 (line in Coconut source)

class White(_coconut_union_Color, _coconut.collections.namedtuple("White", ()), _coconut.union_variant):  #29 (line in Coconut source)
    __slots__ = ()  #29 (line in Coconut source)
    _coconut_is_data = True  #29 (line in Coconut source)
    __match_args__ = ()  #29 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #29 (line in Coconut source)
    def __eq__(self, other):  #29 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #29 (line in Coconut source)
    def __hash__(self):  #29 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #29 (line in Coconut source)
    if not TYPE_CHECKING:  #29 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #29 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #29 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #29 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #29 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #29 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #29 (line in Coconut source)

class ColorNumber(_coconut_union_Color, _coconut.NamedTuple("ColorNumber", [("number", 'int')]), _coconut.union_variant):  #30 (line in Coconut source)
    __slots__ = ()  #30 (line in Coconut source)
    _coconut_is_data = True  #30 (line in Coconut source)
    __match_args__ = ('number',)  #30 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #30 (line in Coconut source)
    def __eq__(self, other):  #30 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #30 (line in Coconut source)
    def __hash__(self):  #30 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #30 (line in Coconut source)
    if not TYPE_CHECKING:  #30 (line in Coconut source)
        number: int  #30 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #30 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #30 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #30 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #30 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #30 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (number,) = _coconut.data_field_getters(1)  #30 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #30 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('number',))  #30 (line in Coconut source)


if TYPE_CHECKING:  #18 (line in Coconut source)
    Color = Black | Red | Green | Yellow | Blue | Magenta | Cyan | White | ColorNumber  #18 (line in Coconut source)
else:  #18 (line in Coconut source)
    _coconut_union_Color.__union_variants__ = (Black, Red, Green, Yellow, Blue, Magenta, Cyan, White, ColorNumber)  #18 (line in Coconut source)
    _coconut_union_Color.__union__ = _coconut_union_Color  #18 (line in Coconut source)
    Color = _coconut_union_Color  #18 (line in Coconut source)

_ansi: _coconut.typing.Sequence[Color] = (Black(), Red(), Green(), Yellow(), Blue(), Magenta(), Cyan(), White())  #33 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #33 (line in Coconut source)
_other: _coconut.typing.Sequence[Color] = (Black(), Blue(), Green(), Cyan(), Red(), Magenta(), Yellow(), White())  #34 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #34 (line in Coconut source)


if TYPE_CHECKING:  #37 (line in Coconut source)
    @_coconut_tco  #37 (line in Coconut source)
    def _number(order: _coconut.typing.Sequence[Color], color: Color) -> int:  #37 (line in Coconut source)

        if _coconut.isinstance(color, ColorNumber):  #39 (line in Coconut source)
            n = color.number  #39 (line in Coconut source)
            return n  #39 (line in Coconut source)
        return order.index(color)  #40 (line in Coconut source)


else:  #37 (line in Coconut source)
    @_coconut_tco  #37 (line in Coconut source)
    @_coconut_match_params('0 order, color', {"order": '_coconut.typing.Sequence[Color]', "color": 'Color', "return": 'int'})  #37 (line in Coconut source)
    def _number(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #37 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #37 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #37 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #37 (line in Coconut source)
        if not _coconut_match_check_0:  #39 (line in Coconut source)
            if _coconut_match_args_len == 2:  #39 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #39 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, ColorNumber):  #39 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is ColorNumber and _coconut.len(_coconut_match_temp_0) == 1 else _coconut_match_data_fields(_coconut_match_temp_0, ColorNumber, 'ColorNumber', 1)  #39 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #39 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_1[0]  #39 (line in Coconut source)
                        if not _coconut_match_kwargs:  #39 (line in Coconut source)
                            _coconut_match_check_0 = True  #39 (line in Coconut source)
            if _coconut_match_check_0:  #39 (line in Coconut source)
                n = _coconut_match_set_name_n  #39 (line in Coconut source)

                return n  #39 (line in Coconut source)

        if not _coconut_match_check_0:  #40 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("order" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("color" in _coconut_match_kwargs)):  #40 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("order")  #40 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("color")  #40 (line in Coconut source)
                _coconut_match_set_name_order = _coconut_match_temp_2  #40 (line in Coconut source)
                _coconut_match_set_name_color = _coconut_match_temp_3  #40 (line in Coconut source)
                if not _coconut_match_kwargs:  #40 (line in Coconut source)
                    _coconut_match_check_0 = True  #40 (line in Coconut source)
            if _coconut_match_check_0:  #40 (line in Coconut source)
                order = _coconut_match_set_name_order  #40 (line in Coconut source)
                color = _coconut_match_set_name_color  #40 (line in Coconut source)

                return _coconut_tail_call_of(order.index)(color)  #40 (line in Coconut source)



        if _coconut_match_check_0 is False:  #37 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _number', _coconut_match_args, _coconut_match_kwargs)  #37 (line in Coconut source)




@_coconut_tco  #43 (line in Coconut source)
def _setter(ansi: str, other: str) -> Capability[_coconut.typing.Callable[[Color], str]]:  #43 (line in Coconut source)
    # (setf's colors are in another order than setaf's)
    return _coconut_tail_call_of((alt))(tiGetOutput(ansi).__fmap__(lambda set_: _coconut_base_compose(_coconut_partial(_number, _ansi), (set_, 0, False))), tiGetOutput(other).__fmap__(  #45 (line in Coconut source)
        lambda set_: _coconut_base_compose(_coconut_partial(_number, _other), (set_, 0, False))))  #46 (line in Coconut source)


#: setForegroundColor, setBackgroundColor :: TermStr s => Capability (Color -> s)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_setter)  #43 (line in Coconut source)


setForegroundColor: Capability[_coconut.typing.Callable[[Color], str]] = _setter("setaf", "setf")  #51 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #51 (line in Coconut source)
setBackgroundColor: Capability[_coconut.typing.Callable[[Color], str]] = _setter("setab", "setb")  #52 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #52 (line in Coconut source)

#: restoreDefaultColors :: TermStr s => Capability s
restoreDefaultColors: Capability[str] = tiGetOutput1("op")  #55 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #55 (line in Coconut source)


@do  #58 (line in Coconut source)
async def _with(setter: Capability[_coconut.typing.Callable[[Color], str]]) -> Capability[_coconut.typing.Callable[[Color, str], str]]:  #59 (line in Coconut source)
    set_ = await setter  #60 (line in Coconut source)
    restore = await restoreDefaultColors  #61 (line in Coconut source)
    return pure(lambda color, text: set_(color) + text + restore)  #62 (line in Coconut source)


#: withForegroundColor, withBackgroundColor :: TermStr s => Capability (Color -> s -> s)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with)  #58 (line in Coconut source)


withForegroundColor: Capability[_coconut.typing.Callable[[Color, str], str]] = _with(setForegroundColor)  #66 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #66 (line in Coconut source)
withBackgroundColor: Capability[_coconut.typing.Callable[[Color, str], str]] = _with(setBackgroundColor)  #67 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #67 (line in Coconut source)


__all__ = [  #70 (line in Coconut source)
    "termColors",  #71 (line in Coconut source)
    "Color",  #72 (line in Coconut source)
    "setForegroundColor",  #73 (line in Coconut source)
    "setBackgroundColor",  #74 (line in Coconut source)
    "restoreDefaultColors",  #75 (line in Coconut source)
    "withForegroundColor",  #76 (line in Coconut source)
    "withBackgroundColor",  #77 (line in Coconut source)
    "Black",  #78 (line in Coconut source)
    "Red",  #79 (line in Coconut source)
    "Green",  #80 (line in Coconut source)
    "Yellow",  #81 (line in Coconut source)
    "Blue",  #82 (line in Coconut source)
    "Magenta",  #83 (line in Coconut source)
    "Cyan",  #84 (line in Coconut source)
    "White",  #85 (line in Coconut source)
    "ColorNumber"]  #86 (line in Coconut source)
