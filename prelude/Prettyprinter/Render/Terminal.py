#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd1370e94

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Prettyprinter/Render/Terminal.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Prettyprinter.Render.Terminal (the prettyprinter-ansi-terminal package):
colours and styles for terminals. The annotations are AnsiStyles, which
combine with <> (the one on the left wins):

    putDoc(annotate(color(Red()) <> bold, "error:") <+> "it broke")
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



if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #9 (line in Coconut source)

from prelude.base.io import IO  #11 (line in Coconut source)
from prelude.base.io import putStr  #11 (line in Coconut source)
from prelude.base.types import Unit  #12 (line in Coconut source)
from prelude.Prettyprinter import SimpleDocStream  #13 (line in Coconut source)
from prelude.Prettyprinter import SimpleDoc  #13 (line in Coconut source)
from prelude.Prettyprinter import SText  #13 (line in Coconut source)
from prelude.Prettyprinter import SLine  #13 (line in Coconut source)
from prelude.Prettyprinter import SAnnPush  #13 (line in Coconut source)
from prelude.Prettyprinter import SAnnPop  #13 (line in Coconut source)
from prelude.Prettyprinter import defaultLayoutOptions  #13 (line in Coconut source)
from prelude.Prettyprinter import layoutPretty  #13 (line in Coconut source)
from prelude.System.IO import Handle  #23 (line in Coconut source)
from prelude.System.IO import hPutStr  #23 (line in Coconut source)


class _coconut_union_Color(_coconut.union_base):  #26 (line in Coconut source)
    """
    data Color = Black | Red | Green | Yellow | Blue | Magenta | Cyan | White
    """  #29 (line in Coconut source)
    __slots__ = ()  #26 (line in Coconut source)
    if TYPE_CHECKING:  #26 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Black], _coconut.typing.Type[Red], _coconut.typing.Type[Green], _coconut.typing.Type[Yellow], _coconut.typing.Type[Blue], _coconut.typing.Type[Magenta], _coconut.typing.Type[Cyan], _coconut.typing.Type[White]], ...]]'  #26 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Color]]'  #26 (line in Coconut source)
    else:  #26 (line in Coconut source)
        _coconut_union_variants = ('Black', 'Red', 'Green', 'Yellow', 'Blue', 'Magenta', 'Cyan', 'White')  #26 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Color = _coconut.class_named(_coconut_py_str('Color'))(_coconut_union_Color)  #26 (line in Coconut source)
class Black(_coconut_union_Color, _coconut.collections.namedtuple("Black", ()), _coconut.union_variant):  #30 (line in Coconut source)
    __slots__ = ()  #30 (line in Coconut source)
    _coconut_is_data = True  #30 (line in Coconut source)
    __match_args__ = ()  #30 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #30 (line in Coconut source)
    def __eq__(self, other):  #30 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #30 (line in Coconut source)
    def __hash__(self):  #30 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #30 (line in Coconut source)
    if not TYPE_CHECKING:  #30 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #30 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #30 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #30 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #30 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #30 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #30 (line in Coconut source)

class Red(_coconut_union_Color, _coconut.collections.namedtuple("Red", ()), _coconut.union_variant):  #31 (line in Coconut source)
    __slots__ = ()  #31 (line in Coconut source)
    _coconut_is_data = True  #31 (line in Coconut source)
    __match_args__ = ()  #31 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #31 (line in Coconut source)
    def __eq__(self, other):  #31 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #31 (line in Coconut source)
    def __hash__(self):  #31 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #31 (line in Coconut source)
    if not TYPE_CHECKING:  #31 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #31 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #31 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #31 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #31 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #31 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #31 (line in Coconut source)

class Green(_coconut_union_Color, _coconut.collections.namedtuple("Green", ()), _coconut.union_variant):  #32 (line in Coconut source)
    __slots__ = ()  #32 (line in Coconut source)
    _coconut_is_data = True  #32 (line in Coconut source)
    __match_args__ = ()  #32 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #32 (line in Coconut source)
    def __eq__(self, other):  #32 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #32 (line in Coconut source)
    def __hash__(self):  #32 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #32 (line in Coconut source)
    if not TYPE_CHECKING:  #32 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #32 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #32 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #32 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #32 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #32 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #32 (line in Coconut source)

class Yellow(_coconut_union_Color, _coconut.collections.namedtuple("Yellow", ()), _coconut.union_variant):  #33 (line in Coconut source)
    __slots__ = ()  #33 (line in Coconut source)
    _coconut_is_data = True  #33 (line in Coconut source)
    __match_args__ = ()  #33 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #33 (line in Coconut source)
    def __eq__(self, other):  #33 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #33 (line in Coconut source)
    def __hash__(self):  #33 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #33 (line in Coconut source)
    if not TYPE_CHECKING:  #33 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #33 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #33 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #33 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #33 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #33 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #33 (line in Coconut source)

class Blue(_coconut_union_Color, _coconut.collections.namedtuple("Blue", ()), _coconut.union_variant):  #34 (line in Coconut source)
    __slots__ = ()  #34 (line in Coconut source)
    _coconut_is_data = True  #34 (line in Coconut source)
    __match_args__ = ()  #34 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #34 (line in Coconut source)
    def __eq__(self, other):  #34 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #34 (line in Coconut source)
    def __hash__(self):  #34 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #34 (line in Coconut source)
    if not TYPE_CHECKING:  #34 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #34 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #34 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #34 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #34 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #34 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #34 (line in Coconut source)

class Magenta(_coconut_union_Color, _coconut.collections.namedtuple("Magenta", ()), _coconut.union_variant):  #35 (line in Coconut source)
    __slots__ = ()  #35 (line in Coconut source)
    _coconut_is_data = True  #35 (line in Coconut source)
    __match_args__ = ()  #35 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #35 (line in Coconut source)
    def __eq__(self, other):  #35 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #35 (line in Coconut source)
    def __hash__(self):  #35 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #35 (line in Coconut source)
    if not TYPE_CHECKING:  #35 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #35 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #35 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #35 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #35 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #35 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #35 (line in Coconut source)

class Cyan(_coconut_union_Color, _coconut.collections.namedtuple("Cyan", ()), _coconut.union_variant):  #36 (line in Coconut source)
    __slots__ = ()  #36 (line in Coconut source)
    _coconut_is_data = True  #36 (line in Coconut source)
    __match_args__ = ()  #36 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #36 (line in Coconut source)
    def __eq__(self, other):  #36 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #36 (line in Coconut source)
    def __hash__(self):  #36 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #36 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #36 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #36 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #36 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #36 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #36 (line in Coconut source)

class White(_coconut_union_Color, _coconut.collections.namedtuple("White", ()), _coconut.union_variant):  #37 (line in Coconut source)
    __slots__ = ()  #37 (line in Coconut source)
    _coconut_is_data = True  #37 (line in Coconut source)
    __match_args__ = ()  #37 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #37 (line in Coconut source)
    def __eq__(self, other):  #37 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #37 (line in Coconut source)
    def __hash__(self):  #37 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #37 (line in Coconut source)
    if not TYPE_CHECKING:  #37 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #37 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #37 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #37 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #37 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #37 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #37 (line in Coconut source)



if TYPE_CHECKING:  #26 (line in Coconut source)
    Color: _coconut.typing.TypeAlias = Black | Red | Green | Yellow | Blue | Magenta | Cyan | White  #26 (line in Coconut source)
else:  #26 (line in Coconut source)
    _coconut_union_Color.__union_variants__ = (Black, Red, Green, Yellow, Blue, Magenta, Cyan, White)  #26 (line in Coconut source)
    _coconut_union_Color.__union__ = _coconut_union_Color  #26 (line in Coconut source)
    Color = _coconut_union_Color  #26 (line in Coconut source)

_codes = {Black: 0, Red: 1, Green: 2, Yellow: 3, Blue: 4, Magenta: 5, Cyan: 6, White: 7}  #40 (line in Coconut source)


class AnsiStyle(_coconut.NamedTuple("AnsiStyle", [("foreground", '_coconut.typing.Optional[int]'), ("background", '_coconut.typing.Optional[int]'), ("styles", 'T.Tuple[int, ...]')])):  #43 (line in Coconut source)
    """
    data AnsiStyle
    -- the codes to set for the foreground and the background, and the others
    """  #47 (line in Coconut source)

    __slots__ = ()  #43 (line in Coconut source)
    _coconut_is_data = True  #43 (line in Coconut source)
    __match_args__ = ('foreground', 'background', 'styles')  #43 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #43 (line in Coconut source)
    def __eq__(self, other):  #43 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #43 (line in Coconut source)
    def __hash__(self):  #43 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #43 (line in Coconut source)
    if not TYPE_CHECKING:  #43 (line in Coconut source)
        foreground: _coconut.typing.Optional[int]  #43 (line in Coconut source)
        background: _coconut.typing.Optional[int]  #43 (line in Coconut source)
        styles: T.Tuple[int, ...]  #43 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #43 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #43 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #43 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #43 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #43 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (foreground, background, styles,) = _coconut.data_field_getters(3)  #43 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #43 (line in Coconut source)

    @staticmethod  #49 (line in Coconut source)
    def __mempty__() -> AnsiStyle:  #50 (line in Coconut source)
        return AnsiStyle(None, None, ())  #50 (line in Coconut source)


    def __mappend__(self, other: AnsiStyle) -> AnsiStyle:  #52 (line in Coconut source)
        return AnsiStyle(  #53 (line in Coconut source)
            (other.foreground if (__coconut_none_coalesce_0__ := self.foreground) is None else __coconut_none_coalesce_0__),  #54 (line in Coconut source)
            (other.background if (__coconut_none_coalesce_1__ := self.background) is None else __coconut_none_coalesce_1__),  #55 (line in Coconut source)
            self.styles + tuple(  #56 (line in Coconut source)
                (code for code in other.styles if code not in self.styles)))  #57 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('foreground', 'background', 'styles'))  #53 (line in Coconut source)

def color(c: Color) -> AnsiStyle:  #62 (line in Coconut source)
    """
    color :: Color -> AnsiStyle
    -- the bright version of a colour
    """  #66 (line in Coconut source)
    return AnsiStyle(90 + _codes[type(c)], None, ())  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(color)  #62 (line in Coconut source)


def colorDull(c: Color) -> AnsiStyle:  #70 (line in Coconut source)
    """
    colorDull :: Color -> AnsiStyle
    """  #73 (line in Coconut source)
    return AnsiStyle(30 + _codes[type(c)], None, ())  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(colorDull)  #70 (line in Coconut source)


def bgColor(c: Color) -> AnsiStyle:  #77 (line in Coconut source)
    """
    bgColor :: Color -> AnsiStyle
    """  #80 (line in Coconut source)
    return AnsiStyle(None, 100 + _codes[type(c)], ())  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bgColor)  #77 (line in Coconut source)


def bgColorDull(c: Color) -> AnsiStyle:  #84 (line in Coconut source)
    """
    bgColorDull :: Color -> AnsiStyle
    """  #87 (line in Coconut source)
    return AnsiStyle(None, 40 + _codes[type(c)], ())  #88 (line in Coconut source)


#: bold :: AnsiStyle
if not TYPE_CHECKING: _coconut_lazy_annotate_def(bgColorDull)  #84 (line in Coconut source)


bold = AnsiStyle(None, None, (1,))  #92 (line in Coconut source)
#: italicized :: AnsiStyle
italicized = AnsiStyle(None, None, (3,))  #94 (line in Coconut source)
#: underlined :: AnsiStyle
underlined = AnsiStyle(None, None, (4,))  #96 (line in Coconut source)


def _escape(style: AnsiStyle) -> str:  #99 (line in Coconut source)
    """The escape sequence that sets a style (and nothing else)."""  #100 (line in Coconut source)
    _coconut_where_codes_0 = [  #102 (line in Coconut source)
        code  #103 (line in Coconut source)
        for code in (0, *style.styles, style.foreground, style.background)  #104 (line in Coconut source)
        if code is not None]  #105 (line in Coconut source)


    return "\x1b[" + ";".join(_coconut.map(str, _coconut_where_codes_0)) + "m"  #101 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_escape)  #99 (line in Coconut source)


def _style_after(styles: T.Any, elem: SimpleDoc) -> T.Any:  #109 (line in Coconut source)
    """The styles that are on after elem (innermost first, as a cons list, each including those outside it)."""  #110 (line in Coconut source)
    _coconut_case_match_to_0 = elem  #111 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #112 (line in Coconut source)
    if TYPE_CHECKING:  #112 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #112 (line in Coconut source)
        _coconut_match_set_name_style = _coconut.unmatched  #112 (line in Coconut source)
        style = _coconut.unmatched  #112 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, SAnnPush if TYPE_CHECKING or _coconut_type(SAnnPush) is _coconut_type else _coconut_checkable(SAnnPush)):  #112 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, SAnnPush, 'SAnnPush', 1)  # type: _coconut_matched_fields  #112 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #112 (line in Coconut source)
            _coconut_match_set_name_style = _coconut_match_temp_0[0]  #112 (line in Coconut source)
            _coconut_case_match_check_0 = True  #112 (line in Coconut source)
    if _coconut_case_match_check_0:  #112 (line in Coconut source)
        style = _coconut_match_set_name_style  #112 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #112 (line in Coconut source)
        return (style.__mappend__(styles[0]), styles)  #112 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #113 (line in Coconut source)
        if TYPE_CHECKING:  #113 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #113 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, SAnnPop if TYPE_CHECKING or _coconut_type(SAnnPop) is _coconut_type else _coconut_checkable(SAnnPop)):  #113 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, SAnnPop, 'SAnnPop', 0)  # type: _coconut_matched_fields  #113 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #113 (line in Coconut source)
                _coconut_case_match_check_0 = True  #113 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #113 (line in Coconut source)
            return styles[1]  #113 (line in Coconut source)
    return styles  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_style_after)  #109 (line in Coconut source)


@_coconut_tco  #117 (line in Coconut source)
def _render(elem: SimpleDoc, style: AnsiStyle) -> str:  #117 (line in Coconut source)
    _coconut_case_match_to_1 = elem  #118 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #119 (line in Coconut source)
    if TYPE_CHECKING:  #119 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #119 (line in Coconut source)
        _coconut_match_set_name_text = _coconut.unmatched  #119 (line in Coconut source)
        text = _coconut.unmatched  #119 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, SText if TYPE_CHECKING or _coconut_type(SText) is _coconut_type else _coconut_checkable(SText)):  #119 (line in Coconut source)
        _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_1, SText, 'SText', 1)  # type: _coconut_matched_fields  #119 (line in Coconut source)
        if _coconut_match_temp_2 is not None:  #119 (line in Coconut source)
            _coconut_match_set_name_text = _coconut_match_temp_2[0]  #119 (line in Coconut source)
            _coconut_case_match_check_1 = True  #119 (line in Coconut source)
    if _coconut_case_match_check_1:  #119 (line in Coconut source)
        text = _coconut_match_set_name_text  #119 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #119 (line in Coconut source)
        return text  #119 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #120 (line in Coconut source)
        if TYPE_CHECKING:  #120 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #120 (line in Coconut source)
            _coconut_match_set_name_indent = _coconut.unmatched  #120 (line in Coconut source)
            indent = _coconut.unmatched  #120 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, SLine if TYPE_CHECKING or _coconut_type(SLine) is _coconut_type else _coconut_checkable(SLine)):  #120 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_1, SLine, 'SLine', 1)  # type: _coconut_matched_fields  #120 (line in Coconut source)
            if _coconut_match_temp_3 is not None:  #120 (line in Coconut source)
                _coconut_match_set_name_indent = _coconut_match_temp_3[0]  #120 (line in Coconut source)
                _coconut_case_match_check_1 = True  #120 (line in Coconut source)
        if _coconut_case_match_check_1:  #120 (line in Coconut source)
            indent = _coconut_match_set_name_indent  #120 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #120 (line in Coconut source)
            return "\n" + " " * indent  #120 (line in Coconut source)
    return _coconut_tail_call_of(_escape)(style)  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_render)  #117 (line in Coconut source)


def renderStrict(stream: SimpleDocStream) -> str:  #124 (line in Coconut source)
    """
    renderStrict :: SimpleDocStream AnsiStyle -> Text
    -- the text with ANSI escape sequences for its styles
    """  #128 (line in Coconut source)
    _coconut_where_after_0 = _coconut_iter_getitem(scan(_style_after, stream, (AnsiStyle.__mempty__(), ())), _coconut.slice(1, None))  #130 (line in Coconut source)


    return "".join([_render(elem, styles[0]) for elem, styles in zip(stream, _coconut_where_after_0)])  #129 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderStrict)  #124 (line in Coconut source)


renderLazy = renderStrict  #133 (line in Coconut source)


@_coconut_tco  #136 (line in Coconut source)
def renderIO(handle: Handle, stream: SimpleDocStream) -> IO[Unit]:  #136 (line in Coconut source)
    """
    renderIO :: Handle -> SimpleDocStream AnsiStyle -> IO ()
    """  #139 (line in Coconut source)
    return _coconut_tail_call_of(hPutStr)(handle, renderStrict(stream))  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderIO)  #136 (line in Coconut source)


@_coconut_tco  #143 (line in Coconut source)
def putDoc(doc: T.Any) -> IO[Unit]:  #143 (line in Coconut source)
    """
    putDoc :: Doc AnsiStyle -> IO ()
    """  #146 (line in Coconut source)
    return _coconut_tail_call_of(putStr)(renderStrict(layoutPretty(defaultLayoutOptions, doc)))  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putDoc)  #143 (line in Coconut source)


@_coconut_tco  #150 (line in Coconut source)
def hPutDoc(handle: Handle, doc: T.Any) -> IO[Unit]:  #150 (line in Coconut source)
    """
    hPutDoc :: Handle -> Doc AnsiStyle -> IO ()
    """  #153 (line in Coconut source)
    return _coconut_tail_call_of(renderIO)(handle, layoutPretty(defaultLayoutOptions, doc))  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hPutDoc)  #150 (line in Coconut source)


__all__ = [  #157 (line in Coconut source)
    "Color",  #158 (line in Coconut source)
    "Black",  #159 (line in Coconut source)
    "Red",  #160 (line in Coconut source)
    "Green",  #161 (line in Coconut source)
    "Yellow",  #162 (line in Coconut source)
    "Blue",  #163 (line in Coconut source)
    "Magenta",  #164 (line in Coconut source)
    "Cyan",  #165 (line in Coconut source)
    "White",  #166 (line in Coconut source)
    "AnsiStyle",  #167 (line in Coconut source)
    "color",  #168 (line in Coconut source)
    "colorDull",  #169 (line in Coconut source)
    "bgColor",  #170 (line in Coconut source)
    "bgColorDull",  #171 (line in Coconut source)
    "bold",  #172 (line in Coconut source)
    "italicized",  #173 (line in Coconut source)
    "underlined",  #174 (line in Coconut source)
    "renderStrict",  #175 (line in Coconut source)
    "renderLazy",  #176 (line in Coconut source)
    "renderIO",  #177 (line in Coconut source)
    "putDoc",  #178 (line in Coconut source)
    "hPutDoc"]  #179 (line in Coconut source)
