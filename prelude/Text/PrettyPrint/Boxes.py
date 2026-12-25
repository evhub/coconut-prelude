#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8451b10b

# Compiled with Coconut version 3.4.0-post_dev57
# This file was compiled from ../../../prelude-source/Text/PrettyPrint/Boxes.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.PrettyPrint.Boxes (the boxes package): layouts of text in rows and
columns.

    names = vcat(left, map(text, ["one", "twenty"]))
    counts = vcat(right, map(text, ["1", "20"]))
    printBox(hsep(2, top, [names, counts]))

Rows go beside each other with <> and <+>, and columns under each other with
// and /+/.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev57', '39', True)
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_match_iterators, _coconut_pattern_call_args, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



if TYPE_CHECKING:  #13 (line in Coconut source)
    import typing as T  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    try:  #13 (line in Coconut source)
        T = _coconut.typing  #13 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #13 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #13 (line in Coconut source)

from prelude.base.io import IO  #15 (line in Coconut source)
from prelude.base.io import putStr  #15 (line in Coconut source)
from prelude.base.types import Unit  #16 (line in Coconut source)
from prelude.Data.List import intersperse  #17 (line in Coconut source)


class _coconut_union_Alignment(_coconut.union_base):  #20 (line in Coconut source)
    """data Alignment = AlignFirst | AlignCenter1 | AlignCenter2 | AlignLast -- in either direction"""  #21 (line in Coconut source)
    __slots__ = ()  #20 (line in Coconut source)
    if TYPE_CHECKING:  #20 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[AlignFirst], _coconut.typing.Type[AlignCenter1], _coconut.typing.Type[AlignCenter2], _coconut.typing.Type[AlignLast]], ...]]'  #20 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Alignment]]'  #20 (line in Coconut source)
    else:  #20 (line in Coconut source)
        _coconut_union_variants = ('AlignFirst', 'AlignCenter1', 'AlignCenter2', 'AlignLast')  #20 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Alignment = _coconut.class_named(_coconut_py_str('Alignment'))(_coconut_union_Alignment)  #20 (line in Coconut source)
class AlignFirst(_coconut_union_Alignment, _coconut.collections.namedtuple("AlignFirst", ()), _coconut.union_variant):  #22 (line in Coconut source)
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

class AlignCenter1(_coconut_union_Alignment, _coconut.collections.namedtuple("AlignCenter1", ()), _coconut.union_variant):  #23 (line in Coconut source)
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

class AlignCenter2(_coconut_union_Alignment, _coconut.collections.namedtuple("AlignCenter2", ()), _coconut.union_variant):  #24 (line in Coconut source)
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

class AlignLast(_coconut_union_Alignment, _coconut.collections.namedtuple("AlignLast", ()), _coconut.union_variant):  #25 (line in Coconut source)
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



#: top, bottom, left, right, center1, center2 :: Alignment
#: -- center1 is nearer to the start if there's an odd space, and center2 to the end
if TYPE_CHECKING:  #20 (line in Coconut source)
    Alignment = AlignFirst | AlignCenter1 | AlignCenter2 | AlignLast  #20 (line in Coconut source)
else:  #20 (line in Coconut source)
    _coconut_union_Alignment.__union_variants__ = (AlignFirst, AlignCenter1, AlignCenter2, AlignLast)  #20 (line in Coconut source)
    _coconut_union_Alignment.__union__ = _coconut_union_Alignment  #20 (line in Coconut source)
    Alignment = _coconut_union_Alignment  #20 (line in Coconut source)

top = left = AlignFirst()  #30 (line in Coconut source)
bottom = right = AlignLast()  #31 (line in Coconut source)
center1 = AlignCenter1()  #32 (line in Coconut source)
center2 = AlignCenter2()  #33 (line in Coconut source)


class _coconut_union_Content(_coconut.union_base):  #36 (line in Coconut source)
    """data Content = Blank | Text String | Row [Box] | Col [Box] | SubBox Alignment Alignment Box"""  #37 (line in Coconut source)
    __slots__ = ()  #36 (line in Coconut source)
    if TYPE_CHECKING:  #36 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Blank], _coconut.typing.Type[Text], _coconut.typing.Type[Row], _coconut.typing.Type[Col], _coconut.typing.Type[SubBox]], ...]]'  #36 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Content]]'  #36 (line in Coconut source)
    else:  #36 (line in Coconut source)
        _coconut_union_variants = ('Blank', 'Text', 'Row', 'Col', 'SubBox')  #36 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Content = _coconut.class_named(_coconut_py_str('Content'))(_coconut_union_Content)  #36 (line in Coconut source)
class Blank(_coconut_union_Content, _coconut.collections.namedtuple("Blank", ()), _coconut.union_variant):  #38 (line in Coconut source)
    __slots__ = ()  #38 (line in Coconut source)
    _coconut_is_data = True  #38 (line in Coconut source)
    __match_args__ = ()  #38 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #38 (line in Coconut source)
    def __eq__(self, other):  #38 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #38 (line in Coconut source)
    def __hash__(self):  #38 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #38 (line in Coconut source)
    if not TYPE_CHECKING:  #38 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #38 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #38 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #38 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #38 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #38 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #38 (line in Coconut source)

class Text(_coconut_union_Content, _coconut.NamedTuple("Text", [("written", 'str')]), _coconut.union_variant):  #39 (line in Coconut source)
    __slots__ = ()  #39 (line in Coconut source)
    _coconut_is_data = True  #39 (line in Coconut source)
    __match_args__ = ('written',)  #39 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #39 (line in Coconut source)
    def __eq__(self, other):  #39 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #39 (line in Coconut source)
    def __hash__(self):  #39 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #39 (line in Coconut source)
    if not TYPE_CHECKING:  #39 (line in Coconut source)
        written: str  #39 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #39 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #39 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #39 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #39 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #39 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (written,) = _coconut.data_field_getters(1)  #39 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #39 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('written',))  #39 (line in Coconut source)
class Row(_coconut_union_Content, _coconut.NamedTuple("Row", [("boxes", 'T.Tuple[Box, ...]')]), _coconut.union_variant):  #40 (line in Coconut source)
    __slots__ = ()  #40 (line in Coconut source)
    _coconut_is_data = True  #40 (line in Coconut source)
    __match_args__ = ('boxes',)  #40 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #40 (line in Coconut source)
    def __eq__(self, other):  #40 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #40 (line in Coconut source)
    def __hash__(self):  #40 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #40 (line in Coconut source)
    if not TYPE_CHECKING:  #40 (line in Coconut source)
        boxes: T.Tuple[Box, ...]  #40 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #40 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #40 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #40 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #40 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #40 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (boxes,) = _coconut.data_field_getters(1)  #40 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #40 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('boxes',))  #40 (line in Coconut source)
class Col(_coconut_union_Content, _coconut.NamedTuple("Col", [("boxes", 'T.Tuple[Box, ...]')]), _coconut.union_variant):  #41 (line in Coconut source)
    __slots__ = ()  #41 (line in Coconut source)
    _coconut_is_data = True  #41 (line in Coconut source)
    __match_args__ = ('boxes',)  #41 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #41 (line in Coconut source)
    def __eq__(self, other):  #41 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #41 (line in Coconut source)
    def __hash__(self):  #41 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #41 (line in Coconut source)
    if not TYPE_CHECKING:  #41 (line in Coconut source)
        boxes: T.Tuple[Box, ...]  #41 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #41 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #41 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #41 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #41 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #41 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (boxes,) = _coconut.data_field_getters(1)  #41 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #41 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('boxes',))  #41 (line in Coconut source)
class SubBox(_coconut_union_Content, _coconut.NamedTuple("SubBox", [("across", 'Alignment'), ("down", 'Alignment'), ("inside", 'Box')]), _coconut.union_variant):  #42 (line in Coconut source)
    __slots__ = ()  #42 (line in Coconut source)
    _coconut_is_data = True  #42 (line in Coconut source)
    __match_args__ = ('across', 'down', 'inside')  #42 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #42 (line in Coconut source)
    def __eq__(self, other):  #42 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #42 (line in Coconut source)
    def __hash__(self):  #42 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #42 (line in Coconut source)
    if not TYPE_CHECKING:  #42 (line in Coconut source)
        across: Alignment  #42 (line in Coconut source)
        down: Alignment  #42 (line in Coconut source)
        inside: Box  #42 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #42 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #42 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #42 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #42 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #42 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (across, down, inside,) = _coconut.data_field_getters(3)  #42 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #42 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('across', 'down', 'inside'))  #42 (line in Coconut source)


if TYPE_CHECKING:  #36 (line in Coconut source)
    Content = Blank | Text | Row | Col | SubBox  #36 (line in Coconut source)
else:  #36 (line in Coconut source)
    _coconut_union_Content.__union_variants__ = (Blank, Text, Row, Col, SubBox)  #36 (line in Coconut source)
    _coconut_union_Content.__union__ = _coconut_union_Content  #36 (line in Coconut source)
    Content = _coconut_union_Content  #36 (line in Coconut source)

class Box(_coconut.NamedTuple("Box", [("rows", 'int'), ("cols", 'int'), ("content", 'Content')])):  #45 (line in Coconut source)
    """data Box = Box {rows :: Int, cols :: Int, content :: Content}; instance Monoid Box -- beside each other"""  #46 (line in Coconut source)

    __slots__ = ()  #45 (line in Coconut source)
    _coconut_is_data = True  #45 (line in Coconut source)
    __match_args__ = ('rows', 'cols', 'content')  #45 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #45 (line in Coconut source)
    def __eq__(self, other):  #45 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #45 (line in Coconut source)
    def __hash__(self):  #45 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #45 (line in Coconut source)
    if not TYPE_CHECKING:  #45 (line in Coconut source)
        rows: int  #45 (line in Coconut source)
        cols: int  #45 (line in Coconut source)
        content: Content  #45 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #45 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #45 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #45 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #45 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #45 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rows, cols, content,) = _coconut.data_field_getters(3)  #45 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #45 (line in Coconut source)

    @_coconut_tco  #48 (line in Coconut source)
    def __mappend__(self, other: Box) -> Box:  #48 (line in Coconut source)
        return _coconut_tail_call_of(hcat)(top, [self, other])  #48 (line in Coconut source)


    @staticmethod  #50 (line in Coconut source)
    def __mempty__() -> Box:  #51 (line in Coconut source)
        return nullBox  #51 (line in Coconut source)


    @_coconut_tco  #53 (line in Coconut source)
    def __floordiv__(self, other: Box) -> Box:  #53 (line in Coconut source)
        return _coconut_tail_call_of(vcat)(left, [self, other])  #53 (line in Coconut source)


    @_coconut_tco  #55 (line in Coconut source)
    def __str__(self) -> str:  #55 (line in Coconut source)
        return _coconut_tail_call_of(render)(self)  #55 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('rows', 'cols', 'content'))  #55 (line in Coconut source)

def emptyBox(rows: int, cols: int) -> Box:  #58 (line in Coconut source)
    """emptyBox :: Int -> Int -> Box"""  #59 (line in Coconut source)
    return Box(rows, cols, Blank())  #60 (line in Coconut source)


#: nullBox :: Box
if not TYPE_CHECKING: _coconut_lazy_annotate_def(emptyBox)  #58 (line in Coconut source)


nullBox = emptyBox(0, 0)  #64 (line in Coconut source)


def char(c: str) -> Box:  #67 (line in Coconut source)
    """char :: Char -> Box"""  #68 (line in Coconut source)
    return Box(1, 1, Text(c))  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(char)  #67 (line in Coconut source)


def text(t: str) -> Box:  #72 (line in Coconut source)
    """text :: String -> Box -- in one line"""  #73 (line in Coconut source)
    return Box(1, len(t), Text(t))  #74 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(text)  #72 (line in Coconut source)


@_coconut_tco  #81 (line in Coconut source)
def _coconut_op_U3c_U2b_U3e(l: Box, r: Box) -> Box:  #81 (line in Coconut source)
    """(<+>) :: Box -> Box -> Box -- with a space between them"""  #82 (line in Coconut source)
    return _coconut_tail_call_of(hcat)(top, [l, emptyBox(0, 1), r])  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U2b_U3e)  #81 (line in Coconut source)


@_coconut_tco  #86 (line in Coconut source)
def _coconut_op_U2f_U2b_U2f(t: Box, b: Box) -> Box:  #86 (line in Coconut source)
    """(/+/) :: Box -> Box -> Box -- with an empty line between them"""  #87 (line in Coconut source)
    return _coconut_tail_call_of(vcat)(left, [t, emptyBox(1, 0), b])  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2f_U2b_U2f)  #86 (line in Coconut source)


def hcat(alignment: Alignment, boxes: _coconut.typing.Iterable[Box]) -> Box:  #91 (line in Coconut source)
    """hcat :: Foldable f => Alignment -> f Box -> Box"""  #92 (line in Coconut source)
    row = tuple(boxes)  #93 (line in Coconut source)
    height = max(map(((lambda _coconut_obj: _coconut_obj.rows) if TYPE_CHECKING else _coconut.operator.attrgetter("rows")), row), default=0)  #94 (line in Coconut source)
    return Box(  #95 (line in Coconut source)
        height, sum(map(((lambda _coconut_obj: _coconut_obj.cols) if TYPE_CHECKING else _coconut.operator.attrgetter("cols")), row)), Row(tuple(map(_coconut_partial(alignVert, alignment, height), row))))  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hcat)  #91 (line in Coconut source)


def vcat(alignment: Alignment, boxes: _coconut.typing.Iterable[Box]) -> Box:  #100 (line in Coconut source)
    """vcat :: Foldable f => Alignment -> f Box -> Box"""  #101 (line in Coconut source)
    column = tuple(boxes)  #102 (line in Coconut source)
    width = max(map(((lambda _coconut_obj: _coconut_obj.cols) if TYPE_CHECKING else _coconut.operator.attrgetter("cols")), column), default=0)  #103 (line in Coconut source)
    return Box(  #104 (line in Coconut source)
        sum(map(((lambda _coconut_obj: _coconut_obj.rows) if TYPE_CHECKING else _coconut.operator.attrgetter("rows")), column)),  #105 (line in Coconut source)
        width,  #106 (line in Coconut source)
        Col(tuple(map(_coconut_partial(alignHoriz, alignment, width), column))))  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vcat)  #100 (line in Coconut source)


@_coconut_tco  #111 (line in Coconut source)
def hsep(space: int, alignment: Alignment, boxes: _coconut.typing.Iterable[Box]) -> Box:  #111 (line in Coconut source)
    """hsep :: Foldable f => Int -> Alignment -> f Box -> Box -- with this much space between them"""  #112 (line in Coconut source)
    return _coconut_tail_call_of(punctuateH)(alignment, emptyBox(0, space), boxes)  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hsep)  #111 (line in Coconut source)


@_coconut_tco  #116 (line in Coconut source)
def vsep(space: int, alignment: Alignment, boxes: _coconut.typing.Iterable[Box]) -> Box:  #116 (line in Coconut source)
    """vsep :: Foldable f => Int -> Alignment -> f Box -> Box"""  #117 (line in Coconut source)
    return _coconut_tail_call_of(punctuateV)(alignment, emptyBox(space, 0), boxes)  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vsep)  #116 (line in Coconut source)


@_coconut_tco  #121 (line in Coconut source)
def punctuateH(alignment: Alignment, between: Box, boxes: _coconut.typing.Iterable[Box]) -> Box:  #121 (line in Coconut source)
    """punctuateH :: Foldable f => Alignment -> Box -> f Box -> Box"""  #122 (line in Coconut source)
    return _coconut_tail_call_of(hcat)(alignment, intersperse(between, tuple(boxes)))  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(punctuateH)  #121 (line in Coconut source)


@_coconut_tco  #126 (line in Coconut source)
def punctuateV(alignment: Alignment, between: Box, boxes: _coconut.typing.Iterable[Box]) -> Box:  #126 (line in Coconut source)
    """punctuateV :: Foldable f => Alignment -> Box -> f Box -> Box"""  #127 (line in Coconut source)
    return _coconut_tail_call_of(vcat)(alignment, intersperse(between, tuple(boxes)))  #128 (line in Coconut source)


# Paragraphs:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(punctuateV)  #126 (line in Coconut source)


def _with_word(lines: T.Tuple[str, ...], word: str, width: int) -> T.Tuple[str, ...]:  #134 (line in Coconut source)
    _coconut_case_match_to_0 = lines  #135 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #136 (line in Coconut source)
    if TYPE_CHECKING:  #136 (line in Coconut source)
        _coconut_match_set_name_last = _coconut_sentinel  #136 (line in Coconut source)
        _coconut_match_set_name_done = _coconut_sentinel  #136 (line in Coconut source)
        last = _coconut_sentinel  #136 (line in Coconut source)
        done = _coconut_sentinel  #136 (line in Coconut source)
    if (not TYPE_CHECKING and (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Iterable)):  #136 (line in Coconut source)
        _coconut_match_temp_0 = _coconut.list(_coconut_case_match_to_0)  #136 (line in Coconut source)
        if _coconut.len(_coconut_match_temp_0) >= 1:  #136 (line in Coconut source)
            _coconut_match_set_name_last = _coconut_match_temp_0[-1]  #136 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_temp_0[:-1]  #136 (line in Coconut source)
            _coconut_match_set_name_done = _coconut_match_temp_1  #136 (line in Coconut source)
            _coconut_case_match_check_0 = True  #136 (line in Coconut source)
    if _coconut_case_match_check_0:  #136 (line in Coconut source)
        last = _coconut_match_set_name_last  #136 (line in Coconut source)
        done = _coconut_match_set_name_done  #136 (line in Coconut source)
    if _coconut_case_match_check_0 and not (len(last) + len(word) + 1 <= width):  #136 (line in Coconut source)
        _coconut_case_match_check_0 = False  #136 (line in Coconut source)
    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and (not _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types))):  #136 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (*done, last) if len(last) + len(word) + 1 <= width\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #136 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #136 (line in Coconut source)
        if TYPE_CHECKING:  #136 (line in Coconut source)
            assert len(last) + len(word) + 1 <= width  #136 (line in Coconut source)
        return (*done, last + " " + word)  #137 (line in Coconut source)
    return (*lines, word)  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_word)  #134 (line in Coconut source)


def _flow(width: int, t: str) -> T.List[str]:  #142 (line in Coconut source)
    """The lines of a paragraph; what's too long for one is cut off."""  #143 (line in Coconut source)
    return [line[:width] for line in reduce(_coconut_complex_partial(_with_word, {2: width}, 3, ()), t.split(), ())]  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_flow)  #142 (line in Coconut source)


@_coconut_tco  #147 (line in Coconut source)
def _column(alignment: Alignment, height: int, lines: _coconut.typing.Sequence[str]) -> Box:  #147 (line in Coconut source)
    return _coconut_tail_call_of(alignVert)(top, height, vcat(alignment, map(text, lines)))  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_column)  #147 (line in Coconut source)


@_coconut_tco  #151 (line in Coconut source)
def para(alignment: Alignment, width: int, t: str) -> Box:  #151 (line in Coconut source)
    """para :: Alignment -> Int -> String -> Box -- text in lines of up to this many characters"""  #152 (line in Coconut source)
    _coconut_where_lines_0 = _flow(width, t)  #154 (line in Coconut source)


    return _coconut_tail_call_of(_column)(alignment, len(_coconut_where_lines_0), _coconut_where_lines_0)  #153 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(para)  #151 (line in Coconut source)


def columns(alignment: Alignment, width: int, height: int, t: str) -> T.List[Box]:  #157 (line in Coconut source)
    """columns :: Alignment -> Int -> Int -> String -> [Box] -- text in as many columns as it needs"""  #158 (line in Coconut source)
    _coconut_where_lines_1 = _flow(width, t)  #163 (line in Coconut source)


    # Putting boxes in larger ones:


    return [  #159 (line in Coconut source)
        _column(alignment, height, _coconut_where_lines_1[at:at + height])  #160 (line in Coconut source)
        for at in range(0, len(_coconut_where_lines_1), height)]  #161 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(columns)  #157 (line in Coconut source)


def align(across: Alignment, down: Alignment, rows: int, cols: int, box: Box) -> Box:  #169 (line in Coconut source)
    """align :: Alignment -> Alignment -> Int -> Int -> Box -> Box -- in a box of this many rows and columns"""  #170 (line in Coconut source)
    return Box(rows, cols, SubBox(across, down, box))  #171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(align)  #169 (line in Coconut source)


@_coconut_tco  #174 (line in Coconut source)
def alignHoriz(alignment: Alignment, cols: int, box: Box) -> Box:  #174 (line in Coconut source)
    """alignHoriz :: Alignment -> Int -> Box -> Box"""  #175 (line in Coconut source)
    return _coconut_tail_call_of(align)(alignment, AlignFirst(), box.rows, cols, box)  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alignHoriz)  #174 (line in Coconut source)


@_coconut_tco  #179 (line in Coconut source)
def alignVert(alignment: Alignment, rows: int, box: Box) -> Box:  #179 (line in Coconut source)
    """alignVert :: Alignment -> Int -> Box -> Box"""  #180 (line in Coconut source)
    return _coconut_tail_call_of(align)(AlignFirst(), alignment, rows, box.cols, box)  #181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alignVert)  #179 (line in Coconut source)


@_coconut_tco  #184 (line in Coconut source)
def moveUp(n: int, box: Box) -> Box:  #184 (line in Coconut source)
    """moveUp :: Int -> Box -> Box -- with this much space under it"""  #185 (line in Coconut source)
    return _coconut_tail_call_of(alignVert)(top, box.rows + n, box)  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(moveUp)  #184 (line in Coconut source)


@_coconut_tco  #189 (line in Coconut source)
def moveDown(n: int, box: Box) -> Box:  #189 (line in Coconut source)
    """moveDown :: Int -> Box -> Box"""  #190 (line in Coconut source)
    return _coconut_tail_call_of(alignVert)(bottom, box.rows + n, box)  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(moveDown)  #189 (line in Coconut source)


@_coconut_tco  #194 (line in Coconut source)
def moveLeft(n: int, box: Box) -> Box:  #194 (line in Coconut source)
    """moveLeft :: Int -> Box -> Box"""  #195 (line in Coconut source)
    return _coconut_tail_call_of(alignHoriz)(left, box.cols + n, box)  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(moveLeft)  #194 (line in Coconut source)


@_coconut_tco  #199 (line in Coconut source)
def moveRight(n: int, box: Box) -> Box:  #199 (line in Coconut source)
    """moveRight :: Int -> Box -> Box"""  #200 (line in Coconut source)
    return _coconut_tail_call_of(alignHoriz)(right, box.cols + n, box)  #201 (line in Coconut source)


# Rendering:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(moveRight)  #199 (line in Coconut source)


def render(box: Box) -> str:  #207 (line in Coconut source)
    """render :: Box -> String -- every line ends with a newline, and is as wide as the box"""  #208 (line in Coconut source)
    return "".join((line + "\n" for line in _rendered(box.rows, box.cols, box.content)))  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(render)  #207 (line in Coconut source)


def _before(alignment: Alignment, n: int) -> int:  #212 (line in Coconut source)
    """How many of n places are before the middle of an alignment."""  #213 (line in Coconut source)
    _coconut_case_match_to_1 = alignment  #214 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #215 (line in Coconut source)
    if TYPE_CHECKING:  #215 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #215 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, AlignFirst):  #215 (line in Coconut source)
        _coconut_match_temp_2 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is AlignFirst and _coconut.len(_coconut_case_match_to_1) == 0 else _coconut_match_data_fields(_coconut_case_match_to_1, AlignFirst, 'AlignFirst', 0)  #215 (line in Coconut source)
        if _coconut_match_temp_2 is not None:  #215 (line in Coconut source)
            _coconut_case_match_check_1 = True  #215 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #215 (line in Coconut source)
        return 0  #215 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #216 (line in Coconut source)
        if TYPE_CHECKING:  #216 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #216 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, AlignCenter1):  #216 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is AlignCenter1 and _coconut.len(_coconut_case_match_to_1) == 0 else _coconut_match_data_fields(_coconut_case_match_to_1, AlignCenter1, 'AlignCenter1', 0)  #216 (line in Coconut source)
            if _coconut_match_temp_3 is not None:  #216 (line in Coconut source)
                _coconut_case_match_check_1 = True  #216 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #216 (line in Coconut source)
            return (n + 1) // 2  #216 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #217 (line in Coconut source)
        if TYPE_CHECKING:  #217 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #217 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, AlignCenter2):  #217 (line in Coconut source)
            _coconut_match_temp_4 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is AlignCenter2 and _coconut.len(_coconut_case_match_to_1) == 0 else _coconut_match_data_fields(_coconut_case_match_to_1, AlignCenter2, 'AlignCenter2', 0)  #217 (line in Coconut source)
            if _coconut_match_temp_4 is not None:  #217 (line in Coconut source)
                _coconut_case_match_check_1 = True  #217 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #217 (line in Coconut source)
            return n // 2  #217 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #218 (line in Coconut source)
        if TYPE_CHECKING:  #218 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #218 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, AlignLast):  #218 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is AlignLast and _coconut.len(_coconut_case_match_to_1) == 0 else _coconut_match_data_fields(_coconut_case_match_to_1, AlignLast, 'AlignLast', 0)  #218 (line in Coconut source)
            if _coconut_match_temp_5 is not None:  #218 (line in Coconut source)
                _coconut_case_match_check_1 = True  #218 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #218 (line in Coconut source)
            return n  #218 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #214 (line in Coconut source)
        if TYPE_CHECKING:  #214 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #214 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, AlignFirst) or _coconut.isinstance(_coconut_case_match_to_1, AlignCenter1) or _coconut.isinstance(_coconut_case_match_to_1, AlignCenter2) or _coconut.isinstance(_coconut_case_match_to_1, AlignLast):  #214 (line in Coconut source)
                _coconut.match_already_handled()  #214 (line in Coconut source)
            else:  #214 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #214 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #214 (line in Coconut source)

    raise _coconut_MatchError('match alignment:', _coconut_case_match_to_1)  #214 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_before)  #212 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #221 (line in Coconut source)

def _fit(alignment: Alignment, filler: _coconut_typevar_A_0, size: int, xs: _coconut.typing.Sequence[_coconut_typevar_A_0]) -> T.List[_coconut_typevar_A_0]:  #221 (line in Coconut source)
    """As many as size of xs, keeping what's nearest to the alignment, or more with filler."""  #222 (line in Coconut source)
    skipped = _before(alignment, len(xs)) - _before(alignment, size)  #223 (line in Coconut source)
    kept = xs[max(skipped, 0):max(skipped + size, 0)]  #224 (line in Coconut source)
    padding = [filler,] * max(-skipped, 0)  #225 (line in Coconut source)
    return [*padding, *kept, *[filler,] * (size - len(padding) - len(kept))]  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fit)  #221 (line in Coconut source)


def _fit_line(  #229 (line in Coconut source)
    alignment: Alignment,  #230 (line in Coconut source)
    cols: int,  #231 (line in Coconut source)
    line: str  #232 (line in Coconut source)
    ) -> str:  #233 (line in Coconut source)
    return "".join(_fit(alignment, " ", cols, line))  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fit_line)  #229 (line in Coconut source)


@_coconut_tco  #236 (line in Coconut source)
def _resized(  #236 (line in Coconut source)
    rows: int,  #237 (line in Coconut source)
    cols: int,  #238 (line in Coconut source)
    across: Alignment,  #239 (line in Coconut source)
    down: Alignment,  #240 (line in Coconut source)
    lines: T.List[str]  #241 (line in Coconut source)
    ) -> T.List[str]:  #242 (line in Coconut source)
    return _coconut_tail_call_of(_fit)(down, " " * cols, rows, [_fit_line(across, cols, line) for line in lines])  #243 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_resized)  #236 (line in Coconut source)


@_coconut_tco  #246 (line in Coconut source)
def _rendered(rows: int, cols: int, content: Content) -> T.List[str]:  #246 (line in Coconut source)
    _coconut_case_match_to_2 = content  #247 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #248 (line in Coconut source)
    if TYPE_CHECKING:  #248 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #248 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Blank):  #248 (line in Coconut source)
        _coconut_match_temp_6 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is Blank and _coconut.len(_coconut_case_match_to_2) == 0 else _coconut_match_data_fields(_coconut_case_match_to_2, Blank, 'Blank', 0)  #248 (line in Coconut source)
        if _coconut_match_temp_6 is not None:  #248 (line in Coconut source)
            _coconut_case_match_check_2 = True  #248 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #248 (line in Coconut source)
        return [" " * cols,] * rows  #248 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #249 (line in Coconut source)
        if TYPE_CHECKING:  #249 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #249 (line in Coconut source)
            _coconut_match_set_name_t = _coconut_sentinel  #249 (line in Coconut source)
            t = _coconut_sentinel  #249 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Text):  #249 (line in Coconut source)
            _coconut_match_temp_7 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is Text and _coconut.len(_coconut_case_match_to_2) == 1 else _coconut_match_data_fields(_coconut_case_match_to_2, Text, 'Text', 1)  #249 (line in Coconut source)
            if _coconut_match_temp_7 is not None:  #249 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_temp_7[0]  #249 (line in Coconut source)
                _coconut_case_match_check_2 = True  #249 (line in Coconut source)
        if _coconut_case_match_check_2:  #249 (line in Coconut source)
            t = _coconut_match_set_name_t  #249 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #249 (line in Coconut source)
            return _coconut_tail_call_of(_resized)(rows, cols, top, left, [t,])  #249 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #250 (line in Coconut source)
        if TYPE_CHECKING:  #250 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #250 (line in Coconut source)
            _coconut_match_set_name_boxes = _coconut_sentinel  #250 (line in Coconut source)
            boxes = _coconut_sentinel  #250 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Row):  #250 (line in Coconut source)
            _coconut_match_temp_8 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is Row and _coconut.len(_coconut_case_match_to_2) == 1 else _coconut_match_data_fields(_coconut_case_match_to_2, Row, 'Row', 1)  #250 (line in Coconut source)
            if _coconut_match_temp_8 is not None:  #250 (line in Coconut source)
                _coconut_match_set_name_boxes = _coconut_match_temp_8[0]  #250 (line in Coconut source)
                _coconut_case_match_check_2 = True  #250 (line in Coconut source)
        if _coconut_case_match_check_2:  #250 (line in Coconut source)
            boxes = _coconut_match_set_name_boxes  #250 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #250 (line in Coconut source)
            return _coconut_tail_call_of(_resized)(rows, cols, top, left, list(map(  #250 (line in Coconut source)
                "".join, zip(*(_rendered(rows, box.cols, box.content) for box in boxes)))))  #251 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #253 (line in Coconut source)
        if TYPE_CHECKING:  #253 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #253 (line in Coconut source)
            _coconut_match_set_name_boxes = _coconut_sentinel  #253 (line in Coconut source)
            boxes = _coconut_sentinel  #253 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Col):  #253 (line in Coconut source)
            _coconut_match_temp_9 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is Col and _coconut.len(_coconut_case_match_to_2) == 1 else _coconut_match_data_fields(_coconut_case_match_to_2, Col, 'Col', 1)  #253 (line in Coconut source)
            if _coconut_match_temp_9 is not None:  #253 (line in Coconut source)
                _coconut_match_set_name_boxes = _coconut_match_temp_9[0]  #253 (line in Coconut source)
                _coconut_case_match_check_2 = True  #253 (line in Coconut source)
        if _coconut_case_match_check_2:  #253 (line in Coconut source)
            boxes = _coconut_match_set_name_boxes  #253 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #253 (line in Coconut source)
            return _coconut_tail_call_of(_resized)(rows, cols, top, left, [  #253 (line in Coconut source)
                line for box in boxes for line in _rendered(box.rows, cols, box.content)])  #254 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #256 (line in Coconut source)
        if TYPE_CHECKING:  #256 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #256 (line in Coconut source)
            _coconut_match_set_name_across = _coconut_sentinel  #256 (line in Coconut source)
            _coconut_match_set_name_down = _coconut_sentinel  #256 (line in Coconut source)
            _coconut_match_set_name_box = _coconut_sentinel  #256 (line in Coconut source)
            across = _coconut_sentinel  #256 (line in Coconut source)
            down = _coconut_sentinel  #256 (line in Coconut source)
            box = _coconut_sentinel  #256 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, SubBox):  #256 (line in Coconut source)
            _coconut_match_temp_10 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is SubBox and _coconut.len(_coconut_case_match_to_2) == 3 else _coconut_match_data_fields(_coconut_case_match_to_2, SubBox, 'SubBox', 3)  #256 (line in Coconut source)
            if _coconut_match_temp_10 is not None:  #256 (line in Coconut source)
                _coconut_match_set_name_across = _coconut_match_temp_10[0]  #256 (line in Coconut source)
                _coconut_match_set_name_down = _coconut_match_temp_10[1]  #256 (line in Coconut source)
                _coconut_match_set_name_box = _coconut_match_temp_10[2]  #256 (line in Coconut source)
                _coconut_case_match_check_2 = True  #256 (line in Coconut source)
        if _coconut_case_match_check_2:  #256 (line in Coconut source)
            across = _coconut_match_set_name_across  #256 (line in Coconut source)
            down = _coconut_match_set_name_down  #256 (line in Coconut source)
            box = _coconut_match_set_name_box  #256 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #256 (line in Coconut source)
            return _coconut_tail_call_of(_resized)(  #256 (line in Coconut source)
                rows, cols, across, down, _rendered(box.rows, box.cols, box.content))  #257 (line in Coconut source)


    if _coconut_case_match_check_2 is False:  #247 (line in Coconut source)
        if TYPE_CHECKING:  #247 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #247 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, Blank) or _coconut.isinstance(_coconut_case_match_to_2, Text) or _coconut.isinstance(_coconut_case_match_to_2, Row) or _coconut.isinstance(_coconut_case_match_to_2, Col) or _coconut.isinstance(_coconut_case_match_to_2, SubBox):  #247 (line in Coconut source)
                _coconut.match_already_handled()  #247 (line in Coconut source)
            else:  #247 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_2)  #247 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_2)  #247 (line in Coconut source)

    raise _coconut_MatchError('match content:', _coconut_case_match_to_2)  #247 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rendered)  #246 (line in Coconut source)


@_coconut_tco  #261 (line in Coconut source)
def printBox(box: Box) -> IO[Unit]:  #261 (line in Coconut source)
    """printBox :: Box -> IO ()"""  #262 (line in Coconut source)
    return _coconut_tail_call_of(putStr)(render(box))  #263 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(printBox)  #261 (line in Coconut source)


__all__ = [  #266 (line in Coconut source)
    "columns",  #267 (line in Coconut source)
    "Alignment",  #268 (line in Coconut source)
    "top",  #269 (line in Coconut source)
    "bottom",  #270 (line in Coconut source)
    "left",  #271 (line in Coconut source)
    "right",  #272 (line in Coconut source)
    "center1",  #273 (line in Coconut source)
    "center2",  #274 (line in Coconut source)
    "Content",  #275 (line in Coconut source)
    "Box",  #276 (line in Coconut source)
    "emptyBox",  #277 (line in Coconut source)
    "nullBox",  #278 (line in Coconut source)
    "char",  #279 (line in Coconut source)
    "text",  #280 (line in Coconut source)
    "hcat",  #281 (line in Coconut source)
    "vcat",  #282 (line in Coconut source)
    "hsep",  #283 (line in Coconut source)
    "vsep",  #284 (line in Coconut source)
    "punctuateH",  #285 (line in Coconut source)
    "punctuateV",  #286 (line in Coconut source)
    "para",  #287 (line in Coconut source)
    "align",  #288 (line in Coconut source)
    "alignHoriz",  #289 (line in Coconut source)
    "alignVert",  #290 (line in Coconut source)
    "moveUp",  #291 (line in Coconut source)
    "moveDown",  #292 (line in Coconut source)
    "moveLeft",  #293 (line in Coconut source)
    "moveRight",  #294 (line in Coconut source)
    "render",  #295 (line in Coconut source)
    "printBox",  #296 (line in Coconut source)
    "AlignFirst",  #297 (line in Coconut source)
    "AlignCenter1",  #298 (line in Coconut source)
    "AlignCenter2",  #299 (line in Coconut source)
    "AlignLast",  #300 (line in Coconut source)
    "Blank",  #301 (line in Coconut source)
    "Text",  #302 (line in Coconut source)
    "Row",  #303 (line in Coconut source)
    "Col",  #304 (line in Coconut source)
    "SubBox", "_coconut_op_U3c_U2b_U3e", "_coconut_op_U2f_U2b_U2f"]  #305 (line in Coconut source)
