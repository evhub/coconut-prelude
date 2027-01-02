#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x329119c1

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Distribution/Fields/Lexer.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Distribution.Fields.Lexer: the tokens of .cabal files, which depend on where
in a file they are, so the parser says what to look for.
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



import re  #6 (line in Coconut source)
if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)
from enum import Enum  #8 (line in Coconut source)

from prelude.Distribution.Parsec.Position import Position  #10 (line in Coconut source)
from prelude.Distribution.Parsec.Position import incPos  #10 (line in Coconut source)
from prelude.Distribution.Parsec.Position import retPos  #10 (line in Coconut source)
from prelude.Distribution.Parsec.Position import showPos  #10 (line in Coconut source)
from prelude.Distribution.Parsec.Warning import PWTInconsistentIndentation  #11 (line in Coconut source)
from prelude.Distribution.Parsec.Warning import PWTLexBOM  #11 (line in Coconut source)
from prelude.Distribution.Parsec.Warning import PWTLexNBSP  #11 (line in Coconut source)
from prelude.Distribution.Parsec.Warning import PWTLexTab  #11 (line in Coconut source)
from prelude.Distribution.Parsec.Warning import PWarning  #11 (line in Coconut source)
from prelude.base.show import show  #18 (line in Coconut source)


class Mode(Enum):  #21 (line in Coconut source)
    """
    Where in a file the lexer is: at its start, or at the start of a line or in
    it, for sections, for a field with indented lines, or for one in braces.
    """  #25 (line in Coconut source)

    START = 0  #27 (line in Coconut source)
    LINE_OF_SECTION = 1  #28 (line in Coconut source)
    SECTION = 2  #29 (line in Coconut source)
    LINE_OF_FIELD = 3  #30 (line in Coconut source)
    FIELD = 4  #31 (line in Coconut source)
    LINE_IN_BRACES = 5  #32 (line in Coconut source)
    BRACES = 6  #33 (line in Coconut source)


class _coconut_union_LexWarningType(_coconut.union_base):  #36 (line in Coconut source)
    """
    data LexWarningType = LexWarningNBSP | LexWarningBOM | LexWarningTab
        | LexInconsistentIndentation | LexBraces
        deriving (Eq, Ord, Show)
    """  #41 (line in Coconut source)

    __slots__ = ()  #36 (line in Coconut source)
    if TYPE_CHECKING:  #36 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[LexWarningNBSP], _coconut.typing.Type[LexWarningBOM], _coconut.typing.Type[LexWarningTab], _coconut.typing.Type[LexInconsistentIndentation], _coconut.typing.Type[LexBraces]], ...]]'  #36 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_LexWarningType]]'  #36 (line in Coconut source)
    else:  #36 (line in Coconut source)
        _coconut_union_variants = ('LexWarningNBSP', 'LexWarningBOM', 'LexWarningTab', 'LexInconsistentIndentation', 'LexBraces')  #36 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_LexWarningType = _coconut.class_named(_coconut_py_str('LexWarningType'))(_coconut_union_LexWarningType)  #36 (line in Coconut source)
class LexWarningNBSP(_coconut_union_LexWarningType, _coconut.collections.namedtuple("LexWarningNBSP", ()), _coconut.union_variant):  #43 (line in Coconut source)
    __slots__ = ()  #43 (line in Coconut source)
    _coconut_is_data = True  #43 (line in Coconut source)
    __match_args__ = ()  #43 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #43 (line in Coconut source)
    def __eq__(self, other):  #43 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #43 (line in Coconut source)
    def __hash__(self):  #43 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #43 (line in Coconut source)
    if not TYPE_CHECKING:  #43 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #43 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #43 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #43 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #43 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #43 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #43 (line in Coconut source)

class LexWarningBOM(_coconut_union_LexWarningType, _coconut.collections.namedtuple("LexWarningBOM", ()), _coconut.union_variant):  #44 (line in Coconut source)
    __slots__ = ()  #44 (line in Coconut source)
    _coconut_is_data = True  #44 (line in Coconut source)
    __match_args__ = ()  #44 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #44 (line in Coconut source)
    def __eq__(self, other):  #44 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #44 (line in Coconut source)
    def __hash__(self):  #44 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #44 (line in Coconut source)
    if not TYPE_CHECKING:  #44 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #44 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #44 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #44 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #44 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #44 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #44 (line in Coconut source)

class LexWarningTab(_coconut_union_LexWarningType, _coconut.collections.namedtuple("LexWarningTab", ()), _coconut.union_variant):  #45 (line in Coconut source)
    __slots__ = ()  #45 (line in Coconut source)
    _coconut_is_data = True  #45 (line in Coconut source)
    __match_args__ = ()  #45 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #45 (line in Coconut source)
    def __eq__(self, other):  #45 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #45 (line in Coconut source)
    def __hash__(self):  #45 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #45 (line in Coconut source)
    if not TYPE_CHECKING:  #45 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #45 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #45 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #45 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #45 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #45 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #45 (line in Coconut source)

class LexInconsistentIndentation(_coconut_union_LexWarningType, _coconut.collections.namedtuple("LexInconsistentIndentation", ()), _coconut.union_variant):  #46 (line in Coconut source)
    __slots__ = ()  #46 (line in Coconut source)
    _coconut_is_data = True  #46 (line in Coconut source)
    __match_args__ = ()  #46 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #46 (line in Coconut source)
    def __eq__(self, other):  #46 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #46 (line in Coconut source)
    def __hash__(self):  #46 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #46 (line in Coconut source)
    if not TYPE_CHECKING:  #46 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #46 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #46 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #46 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #46 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #46 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #46 (line in Coconut source)

class LexBraces(_coconut_union_LexWarningType, _coconut.collections.namedtuple("LexBraces", ()), _coconut.union_variant):  #47 (line in Coconut source)
    __slots__ = ()  #47 (line in Coconut source)
    _coconut_is_data = True  #47 (line in Coconut source)
    __match_args__ = ()  #47 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #47 (line in Coconut source)
    def __eq__(self, other):  #47 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #47 (line in Coconut source)
    def __hash__(self):  #47 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #47 (line in Coconut source)
    if not TYPE_CHECKING:  #47 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #47 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #47 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #47 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #47 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #47 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #47 (line in Coconut source)



if TYPE_CHECKING:  #36 (line in Coconut source)
    LexWarningType: _coconut.typing.TypeAlias = LexWarningNBSP | LexWarningBOM | LexWarningTab | LexInconsistentIndentation | LexBraces  #36 (line in Coconut source)
else:  #36 (line in Coconut source)
    _coconut_union_LexWarningType.__union_variants__ = (LexWarningNBSP, LexWarningBOM, LexWarningTab, LexInconsistentIndentation, LexBraces)  #36 (line in Coconut source)
    _coconut_union_LexWarningType.__union__ = _coconut_union_LexWarningType  #36 (line in Coconut source)
    LexWarningType = _coconut_union_LexWarningType  #36 (line in Coconut source)

class LexWarning(_coconut.NamedTuple("LexWarning", [("kind", 'LexWarningType'), ("pos", 'Position')])):  #50 (line in Coconut source)
    """
    data LexWarning = LexWarning LexWarningType Position
    """  #53 (line in Coconut source)


    #: the order that warnings are given in, and what they say about the places
    __slots__ = ()  #50 (line in Coconut source)
    _coconut_is_data = True  #50 (line in Coconut source)
    __match_args__ = ('kind', 'pos')  #50 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #50 (line in Coconut source)
    def __eq__(self, other):  #50 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #50 (line in Coconut source)
    def __hash__(self):  #50 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #50 (line in Coconut source)
    if not TYPE_CHECKING:  #50 (line in Coconut source)
        kind: LexWarningType  #50 (line in Coconut source)
        pos: Position  #50 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #50 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #50 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #50 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #50 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #50 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (kind, pos,) = _coconut.data_field_getters(2)  #50 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #50 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('kind', 'pos'))  #50 (line in Coconut source)

_MESSAGES: _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, T.Any, _coconut.typing.Callable[[_coconut.typing.Sequence[Position]], str]])] = [(  #57 (line in Coconut source)
        LexWarningNBSP,  #59 (line in Coconut source)
        PWTLexNBSP(),  #60 (line in Coconut source)
        lambda places: f"Non breaking spaces at {', '.join(map(showPos, places))}"), (  #61 (line in Coconut source)
        LexWarningBOM,  #64 (line in Coconut source)
        PWTLexBOM(),  #65 (line in Coconut source)
        lambda _places: "Byte-order mark found at the beginning of the file"), (  #66 (line in Coconut source)
        LexWarningTab,  #69 (line in Coconut source)
        PWTLexTab(),  #70 (line in Coconut source)
        lambda places: f"Tabs used as indentation at {', '.join(map(showPos, places))}"), (  #71 (line in Coconut source)
        LexInconsistentIndentation,  #74 (line in Coconut source)
        PWTInconsistentIndentation(),  #75 (line in Coconut source)
        lambda places: "Inconsistent indentation. Indentation jumps at lines "  #76 (line in Coconut source)
        + ", ".join([str(place.row) for place in places]))]  #77 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #57 (line in Coconut source)


def toPWarnings(warnings: _coconut.typing.Sequence[LexWarning]) -> _coconut.typing.Sequence[PWarning]:  #82 (line in Coconut source)
    """
    toPWarnings :: [LexWarning] -> [PWarning]
    -- one of each kind, at the first place
    """  #86 (line in Coconut source)
    return [  #87 (line in Coconut source)
        PWarning(kind, places[0], message(places))  #88 (line in Coconut source)
        for lexed, kind, message in _MESSAGES  #89 (line in Coconut source)
        for places in [[w.pos for w in warnings if (isinstance)(w.kind, lexed)],]  #90 (line in Coconut source)
        if places]  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toPWarnings)  #82 (line in Coconut source)


class _coconut_union_Token(_coconut.union_base):  #95 (line in Coconut source)
    """
    data Token = TokSym ByteString | TokStr ByteString | TokOther ByteString
        | Indent Int | TokFieldLine ByteString | Colon | OpenBrace | CloseBrace
        | EOF | LexicalError InputStream
        deriving Show
    """  #101 (line in Coconut source)

    __slots__ = ()  #95 (line in Coconut source)
    if TYPE_CHECKING:  #95 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[TokSym], _coconut.typing.Type[TokStr], _coconut.typing.Type[TokOther], _coconut.typing.Type[Indent], _coconut.typing.Type[TokFieldLine], _coconut.typing.Type[Colon], _coconut.typing.Type[OpenBrace], _coconut.typing.Type[CloseBrace], _coconut.typing.Type[EOF], _coconut.typing.Type[LexicalError]], ...]]'  #95 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Token]]'  #95 (line in Coconut source)
    else:  #95 (line in Coconut source)
        _coconut_union_variants = ('TokSym', 'TokStr', 'TokOther', 'Indent', 'TokFieldLine', 'Colon', 'OpenBrace', 'CloseBrace', 'EOF', 'LexicalError')  #95 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Token = _coconut.class_named(_coconut_py_str('Token'))(_coconut_union_Token)  #95 (line in Coconut source)
class TokSym(_coconut_union_Token, _coconut.NamedTuple("TokSym", [("s", 'str')]), _coconut.union_variant):  #103 (line in Coconut source)
    __slots__ = ()  #103 (line in Coconut source)
    _coconut_is_data = True  #103 (line in Coconut source)
    __match_args__ = ('s',)  #103 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #103 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #103 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #103 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #103 (line in Coconut source)
    def __eq__(self, other):  #103 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #103 (line in Coconut source)
    def __hash__(self):  #103 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #103 (line in Coconut source)
    if not TYPE_CHECKING:  #103 (line in Coconut source)
        s: str  #103 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #103 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #103 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #103 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #103 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #103 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (s,) = _coconut.data_field_getters(1)  #103 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #103 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('s',))  #103 (line in Coconut source)
class TokStr(_coconut_union_Token, _coconut.NamedTuple("TokStr", [("s", 'str')]), _coconut.union_variant):  #104 (line in Coconut source)
    __slots__ = ()  #104 (line in Coconut source)
    _coconut_is_data = True  #104 (line in Coconut source)
    __match_args__ = ('s',)  #104 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #104 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #104 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #104 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #104 (line in Coconut source)
    def __eq__(self, other):  #104 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #104 (line in Coconut source)
    def __hash__(self):  #104 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #104 (line in Coconut source)
    if not TYPE_CHECKING:  #104 (line in Coconut source)
        s: str  #104 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #104 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #104 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #104 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #104 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #104 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (s,) = _coconut.data_field_getters(1)  #104 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #104 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('s',))  #104 (line in Coconut source)
class TokOther(_coconut_union_Token, _coconut.NamedTuple("TokOther", [("s", 'str')]), _coconut.union_variant):  #105 (line in Coconut source)
    __slots__ = ()  #105 (line in Coconut source)
    _coconut_is_data = True  #105 (line in Coconut source)
    __match_args__ = ('s',)  #105 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #105 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #105 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #105 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #105 (line in Coconut source)
    def __eq__(self, other):  #105 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #105 (line in Coconut source)
    def __hash__(self):  #105 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #105 (line in Coconut source)
    if not TYPE_CHECKING:  #105 (line in Coconut source)
        s: str  #105 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #105 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #105 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #105 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #105 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #105 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (s,) = _coconut.data_field_getters(1)  #105 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #105 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('s',))  #105 (line in Coconut source)
class Indent(_coconut_union_Token, _coconut.NamedTuple("Indent", [("size", 'int')]), _coconut.union_variant):  #106 (line in Coconut source)
    __slots__ = ()  #106 (line in Coconut source)
    _coconut_is_data = True  #106 (line in Coconut source)
    __match_args__ = ('size',)  #106 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #106 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #106 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #106 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #106 (line in Coconut source)
    def __eq__(self, other):  #106 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #106 (line in Coconut source)
    def __hash__(self):  #106 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #106 (line in Coconut source)
    if not TYPE_CHECKING:  #106 (line in Coconut source)
        size: int  #106 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #106 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #106 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #106 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #106 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #106 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (size,) = _coconut.data_field_getters(1)  #106 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #106 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('size',))  #106 (line in Coconut source)
class TokFieldLine(_coconut_union_Token, _coconut.NamedTuple("TokFieldLine", [("s", 'str')]), _coconut.union_variant):  #107 (line in Coconut source)
    __slots__ = ()  #107 (line in Coconut source)
    _coconut_is_data = True  #107 (line in Coconut source)
    __match_args__ = ('s',)  #107 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #107 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #107 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #107 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #107 (line in Coconut source)
    def __eq__(self, other):  #107 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #107 (line in Coconut source)
    def __hash__(self):  #107 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #107 (line in Coconut source)
    if not TYPE_CHECKING:  #107 (line in Coconut source)
        s: str  #107 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #107 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #107 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #107 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #107 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #107 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (s,) = _coconut.data_field_getters(1)  #107 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #107 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('s',))  #107 (line in Coconut source)
class Colon(_coconut_union_Token, _coconut.collections.namedtuple("Colon", ()), _coconut.union_variant):  #108 (line in Coconut source)
    __slots__ = ()  #108 (line in Coconut source)
    _coconut_is_data = True  #108 (line in Coconut source)
    __match_args__ = ()  #108 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #108 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #108 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #108 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #108 (line in Coconut source)
    def __eq__(self, other):  #108 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #108 (line in Coconut source)
    def __hash__(self):  #108 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #108 (line in Coconut source)
    if not TYPE_CHECKING:  #108 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #108 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #108 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #108 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #108 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #108 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #108 (line in Coconut source)

class OpenBrace(_coconut_union_Token, _coconut.collections.namedtuple("OpenBrace", ()), _coconut.union_variant):  #109 (line in Coconut source)
    __slots__ = ()  #109 (line in Coconut source)
    _coconut_is_data = True  #109 (line in Coconut source)
    __match_args__ = ()  #109 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #109 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #109 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #109 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #109 (line in Coconut source)
    def __eq__(self, other):  #109 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #109 (line in Coconut source)
    def __hash__(self):  #109 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #109 (line in Coconut source)
    if not TYPE_CHECKING:  #109 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #109 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #109 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #109 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #109 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #109 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #109 (line in Coconut source)

class CloseBrace(_coconut_union_Token, _coconut.collections.namedtuple("CloseBrace", ()), _coconut.union_variant):  #110 (line in Coconut source)
    __slots__ = ()  #110 (line in Coconut source)
    _coconut_is_data = True  #110 (line in Coconut source)
    __match_args__ = ()  #110 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #110 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #110 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #110 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #110 (line in Coconut source)
    def __eq__(self, other):  #110 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #110 (line in Coconut source)
    def __hash__(self):  #110 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #110 (line in Coconut source)
    if not TYPE_CHECKING:  #110 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #110 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #110 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #110 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #110 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #110 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #110 (line in Coconut source)

class EOF(_coconut_union_Token, _coconut.collections.namedtuple("EOF", ()), _coconut.union_variant):  #111 (line in Coconut source)
    __slots__ = ()  #111 (line in Coconut source)
    _coconut_is_data = True  #111 (line in Coconut source)
    __match_args__ = ()  #111 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #111 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #111 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #111 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #111 (line in Coconut source)
    def __eq__(self, other):  #111 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #111 (line in Coconut source)
    def __hash__(self):  #111 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #111 (line in Coconut source)
    if not TYPE_CHECKING:  #111 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #111 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #111 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #111 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #111 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #111 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #111 (line in Coconut source)

class LexicalError(_coconut_union_Token, _coconut.NamedTuple("LexicalError", [("rest", 'str')]), _coconut.union_variant):  #112 (line in Coconut source)
    __slots__ = ()  #112 (line in Coconut source)
    _coconut_is_data = True  #112 (line in Coconut source)
    __match_args__ = ('rest',)  #112 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #112 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #112 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #112 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #112 (line in Coconut source)
    def __eq__(self, other):  #112 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #112 (line in Coconut source)
    def __hash__(self):  #112 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #112 (line in Coconut source)
    if not TYPE_CHECKING:  #112 (line in Coconut source)
        rest: str  #112 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #112 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #112 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #112 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #112 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #112 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rest,) = _coconut.data_field_getters(1)  #112 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #112 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('rest',))  #112 (line in Coconut source)


if TYPE_CHECKING:  #95 (line in Coconut source)
    Token: _coconut.typing.TypeAlias = TokSym | TokStr | TokOther | Indent | TokFieldLine | Colon | OpenBrace | CloseBrace | EOF | LexicalError  #95 (line in Coconut source)
else:  #95 (line in Coconut source)
    _coconut_union_Token.__union_variants__ = (TokSym, TokStr, TokOther, Indent, TokFieldLine, Colon, OpenBrace, CloseBrace, EOF, LexicalError)  #95 (line in Coconut source)
    _coconut_union_Token.__union__ = _coconut_union_Token  #95 (line in Coconut source)
    Token = _coconut_union_Token  #95 (line in Coconut source)

if TYPE_CHECKING:  #115 (line in Coconut source)
    def describeToken(token: Token) -> str:  #115 (line in Coconut source)
        """
    describeToken :: Token -> String
    """  #115 (line in Coconut source)


        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #115 (line in Coconut source)
            if _coconut.isinstance(token, TokSym) or _coconut.isinstance(token, TokStr) or _coconut.isinstance(token, TokOther) or _coconut.isinstance(token, Indent) or _coconut.isinstance(token, TokFieldLine) or _coconut.isinstance(token, Colon) or _coconut.isinstance(token, OpenBrace) or _coconut.isinstance(token, CloseBrace) or _coconut.isinstance(token, EOF) or _coconut.isinstance(token, LexicalError):  #115 (line in Coconut source)
                pass  #115 (line in Coconut source)
            else:  #115 (line in Coconut source)
                _coconut.match_must_be_total(token)  #115 (line in Coconut source)
        if _coconut.isinstance(token, TokSym):  #122 (line in Coconut source)
            _coconut_case_s_0 = token.s  #122 (line in Coconut source)
            return f"symbol {show(_coconut_case_s_0)}"  #122 (line in Coconut source)
        if _coconut.isinstance(token, TokStr):  #123 (line in Coconut source)
            _coconut_case_s_1 = token.s  #123 (line in Coconut source)
            return f"string {show(_coconut_case_s_1)}"  #123 (line in Coconut source)
        if _coconut.isinstance(token, TokOther):  #124 (line in Coconut source)
            _coconut_case_s_2 = token.s  #124 (line in Coconut source)
            return f"operator {show(_coconut_case_s_2)}"  #124 (line in Coconut source)
        if _coconut.isinstance(token, Indent):  #125 (line in Coconut source)
            return "new line"  #125 (line in Coconut source)
        if _coconut.isinstance(token, TokFieldLine):  #126 (line in Coconut source)
            return "field content"  #126 (line in Coconut source)
        if _coconut.isinstance(token, Colon):  #127 (line in Coconut source)
            return '":"'  #127 (line in Coconut source)
        if _coconut.isinstance(token, OpenBrace):  #128 (line in Coconut source)
            return '"{"'  #128 (line in Coconut source)
        if _coconut.isinstance(token, CloseBrace):  #129 (line in Coconut source)
            return '"}"'  #129 (line in Coconut source)
        if _coconut.isinstance(token, EOF):  #130 (line in Coconut source)
            return "end of file"  #130 (line in Coconut source)
        if _coconut.isinstance(token, LexicalError):  #131 (line in Coconut source)
            rest = token.rest  #131 (line in Coconut source)
            return "character in input " + show(rest[:1]).replace('"', "'")  #131 (line in Coconut source)


        raise _coconut.NotImplementedError  #115 (line in Coconut source)
else:  #115 (line in Coconut source)
    @_coconut_match_params('1 token', {"token": 'Token', "return": 'str'})  #115 (line in Coconut source)
    def describeToken(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #115 (line in Coconut source)
        """
    describeToken :: Token -> String
    """  #115 (line in Coconut source)


        _coconut_match_check_0 = False  # type: _coconut.bool  #115 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #115 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #115 (line in Coconut source)
        if not _coconut_match_check_0:  #122 (line in Coconut source)
            if _coconut_match_args_len == 1:  #122 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #122 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, TokSym):  #122 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is TokSym and _coconut.len(_coconut_match_temp_0) == 1 else _coconut_match_data_fields(_coconut_match_temp_0, TokSym, 'TokSym', 1)  #122 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #122 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_1[0]  #122 (line in Coconut source)
                        if not _coconut_match_kwargs:  #122 (line in Coconut source)
                            _coconut_match_check_0 = True  #122 (line in Coconut source)
            if _coconut_match_check_0:  #122 (line in Coconut source)
                s = _coconut_match_set_name_s  #122 (line in Coconut source)

                return f"symbol {show(s)}"  #122 (line in Coconut source)

        if not _coconut_match_check_0:  #123 (line in Coconut source)
            if _coconut_match_args_len == 1:  #123 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #123 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, TokStr):  #123 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is TokStr and _coconut.len(_coconut_match_temp_2) == 1 else _coconut_match_data_fields(_coconut_match_temp_2, TokStr, 'TokStr', 1)  #123 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #123 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_3[0]  #123 (line in Coconut source)
                        if not _coconut_match_kwargs:  #123 (line in Coconut source)
                            _coconut_match_check_0 = True  #123 (line in Coconut source)
            if _coconut_match_check_0:  #123 (line in Coconut source)
                s = _coconut_match_set_name_s  #123 (line in Coconut source)

                return f"string {show(s)}"  #123 (line in Coconut source)

        if not _coconut_match_check_0:  #124 (line in Coconut source)
            if _coconut_match_args_len == 1:  #124 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #124 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, TokOther):  #124 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is TokOther and _coconut.len(_coconut_match_temp_4) == 1 else _coconut_match_data_fields(_coconut_match_temp_4, TokOther, 'TokOther', 1)  #124 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #124 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_5[0]  #124 (line in Coconut source)
                        if not _coconut_match_kwargs:  #124 (line in Coconut source)
                            _coconut_match_check_0 = True  #124 (line in Coconut source)
            if _coconut_match_check_0:  #124 (line in Coconut source)
                s = _coconut_match_set_name_s  #124 (line in Coconut source)

                return f"operator {show(s)}"  #124 (line in Coconut source)

        if not _coconut_match_check_0:  #125 (line in Coconut source)
            if _coconut_match_args_len == 1:  #125 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #125 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Indent):  #125 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is Indent and _coconut.len(_coconut_match_temp_6) == 1 else _coconut_match_data_fields(_coconut_match_temp_6, Indent, 'Indent', 1)  #125 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #125 (line in Coconut source)
                        if not _coconut_match_kwargs:  #125 (line in Coconut source)
                            _coconut_match_check_0 = True  #125 (line in Coconut source)
            if _coconut_match_check_0:  #125 (line in Coconut source)

                return "new line"  #125 (line in Coconut source)

        if not _coconut_match_check_0:  #126 (line in Coconut source)
            if _coconut_match_args_len == 1:  #126 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #126 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, TokFieldLine):  #126 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is TokFieldLine and _coconut.len(_coconut_match_temp_8) == 1 else _coconut_match_data_fields(_coconut_match_temp_8, TokFieldLine, 'TokFieldLine', 1)  #126 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #126 (line in Coconut source)
                        if not _coconut_match_kwargs:  #126 (line in Coconut source)
                            _coconut_match_check_0 = True  #126 (line in Coconut source)
            if _coconut_match_check_0:  #126 (line in Coconut source)

                return "field content"  #126 (line in Coconut source)

        if not _coconut_match_check_0:  #127 (line in Coconut source)
            if _coconut_match_args_len == 1:  #127 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #127 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, Colon):  #127 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is Colon and _coconut.len(_coconut_match_temp_10) == 0 else _coconut_match_data_fields(_coconut_match_temp_10, Colon, 'Colon', 0)  #127 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #127 (line in Coconut source)
                        if not _coconut_match_kwargs:  #127 (line in Coconut source)
                            _coconut_match_check_0 = True  #127 (line in Coconut source)
            if _coconut_match_check_0:  #127 (line in Coconut source)

                return '":"'  #127 (line in Coconut source)

        if not _coconut_match_check_0:  #128 (line in Coconut source)
            if _coconut_match_args_len == 1:  #128 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #128 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, OpenBrace):  #128 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is OpenBrace and _coconut.len(_coconut_match_temp_12) == 0 else _coconut_match_data_fields(_coconut_match_temp_12, OpenBrace, 'OpenBrace', 0)  #128 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #128 (line in Coconut source)
                        if not _coconut_match_kwargs:  #128 (line in Coconut source)
                            _coconut_match_check_0 = True  #128 (line in Coconut source)
            if _coconut_match_check_0:  #128 (line in Coconut source)

                return '"{"'  #128 (line in Coconut source)

        if not _coconut_match_check_0:  #129 (line in Coconut source)
            if _coconut_match_args_len == 1:  #129 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0]  #129 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, CloseBrace):  #129 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is CloseBrace and _coconut.len(_coconut_match_temp_14) == 0 else _coconut_match_data_fields(_coconut_match_temp_14, CloseBrace, 'CloseBrace', 0)  #129 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #129 (line in Coconut source)
                        if not _coconut_match_kwargs:  #129 (line in Coconut source)
                            _coconut_match_check_0 = True  #129 (line in Coconut source)
            if _coconut_match_check_0:  #129 (line in Coconut source)

                return '"}"'  #129 (line in Coconut source)

        if not _coconut_match_check_0:  #130 (line in Coconut source)
            if _coconut_match_args_len == 1:  #130 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #130 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, EOF):  #130 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_temp_16 if _coconut_type(_coconut_match_temp_16) is EOF and _coconut.len(_coconut_match_temp_16) == 0 else _coconut_match_data_fields(_coconut_match_temp_16, EOF, 'EOF', 0)  #130 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #130 (line in Coconut source)
                        if not _coconut_match_kwargs:  #130 (line in Coconut source)
                            _coconut_match_check_0 = True  #130 (line in Coconut source)
            if _coconut_match_check_0:  #130 (line in Coconut source)

                return "end of file"  #130 (line in Coconut source)

        if not _coconut_match_check_0:  #131 (line in Coconut source)
            if _coconut_match_args_len == 1:  #131 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #131 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, LexicalError):  #131 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_temp_18 if _coconut_type(_coconut_match_temp_18) is LexicalError and _coconut.len(_coconut_match_temp_18) == 1 else _coconut_match_data_fields(_coconut_match_temp_18, LexicalError, 'LexicalError', 1)  #131 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #131 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_19[0]  #131 (line in Coconut source)
                        if not _coconut_match_kwargs:  #131 (line in Coconut source)
                            _coconut_match_check_0 = True  #131 (line in Coconut source)
            if _coconut_match_check_0:  #131 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #131 (line in Coconut source)

                return "character in input " + show(rest[:1]).replace('"', "'")  #131 (line in Coconut source)



        if _coconut_match_check_0 is False:  #115 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def describeToken', _coconut_match_args, _coconut_match_kwargs)  #115 (line in Coconut source)




class LexState(_coconut.NamedTuple("LexState", [("source", 'bytes'), ("offset", 'int'), ("pos", 'Position'), ("mode", 'Mode'), ("warnings", '_coconut.typing.Sequence[LexWarning]')])):  #134 (line in Coconut source)
    """
    data LexState = LexState
        { curPos :: Position, curInput :: ByteString, curCode :: StartCode
        , warnings :: [LexWarning] }
    -- the newest warning is first
    """  #146 (line in Coconut source)


    __slots__ = ()  #134 (line in Coconut source)
    _coconut_is_data = True  #134 (line in Coconut source)
    __match_args__ = ('source', 'offset', 'pos', 'mode', 'warnings')  #134 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #134 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #134 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #134 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #134 (line in Coconut source)
    def __eq__(self, other):  #134 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #134 (line in Coconut source)
    def __hash__(self):  #134 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #134 (line in Coconut source)
    if not TYPE_CHECKING:  #134 (line in Coconut source)
        source: bytes  #134 (line in Coconut source)
        offset: int  #134 (line in Coconut source)
        pos: Position  #134 (line in Coconut source)
        mode: Mode  #134 (line in Coconut source)
        warnings: _coconut.typing.Sequence[LexWarning]  #134 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #134 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #134 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #134 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #134 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #134 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (source, offset, pos, mode, warnings,) = _coconut.data_field_getters(5)  #134 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #134 (line in Coconut source)
    def __new__(cls,  #134 (line in Coconut source)
        source: bytes,  #135 (line in Coconut source)
        offset: int=0,  #136 (line in Coconut source)
        pos: Position=Position(1, 1),  #137 (line in Coconut source)
        mode: Mode=Mode.START,  #138 (line in Coconut source)
        warnings: _coconut.typing.Sequence[LexWarning]=()):  #139 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (source, offset, pos, mode, warnings))  #134 (line in Coconut source)
    if not TYPE_CHECKING:  #134 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0], 2: __new__.__defaults__[1], 3: __new__.__defaults__[2], 4: __new__.__defaults__[3]}  #134 (line in Coconut source)
        _field_defaults = {"offset": __new__.__defaults__[0], "pos": __new__.__defaults__[1], "mode": __new__.__defaults__[2], "warnings": __new__.__defaults__[3]}  #134 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('source', 'offset', 'pos', 'mode', 'warnings'))  #134 (line in Coconut source)

@_coconut_tco  #149 (line in Coconut source)
def _advanced(state: LexState, size: int) -> LexState:  #149 (line in Coconut source)
    return _coconut_tail_call_of(state._replace)(offset=state.offset + size, pos=incPos(size, state.pos))  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_advanced)  #149 (line in Coconut source)


@_coconut_tco  #153 (line in Coconut source)
def _next_line(state: LexState, size: int, mode: Mode) -> LexState:  #153 (line in Coconut source)
    return _coconut_tail_call_of(state._replace)(offset=state.offset + size, pos=retPos(state.pos), mode=mode)  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_next_line)  #153 (line in Coconut source)


@_coconut_tco  #157 (line in Coconut source)
def _warned(state: LexState, kind: LexWarningType) -> LexState:  #157 (line in Coconut source)
    return _coconut_tail_call_of(state._replace)(warnings=[LexWarning(kind, state.pos), *state.warnings])  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_warned)  #157 (line in Coconut source)


@_coconut_tco  #161 (line in Coconut source)
def _checked(state: LexState, space: bytes, leading: bool) -> LexState:  #161 (line in Coconut source)
    _coconut_where_tabs_0 = _warned(state, LexWarningTab()) if leading and b"\t" in space else state  #163 (line in Coconut source)


    # printable is any byte but the control characters
    if b"\xc2" in space:  #162 (line in Coconut source)
        return _coconut_tail_call_of(_warned)(_coconut_where_tabs_0, LexWarningNBSP())  #162 (line in Coconut source)
    return _coconut_where_tabs_0  #162 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_checked)  #161 (line in Coconut source)


_SPACE = br"(?:[ \t]|\xc2\xa0)*"  #167 (line in Coconut source)
_BLANK_LINE = re.compile(_SPACE + br"(?:\r\n|\n|\r)")  #168 (line in Coconut source)
_COMMENT = re.compile(br"[ \t]*--[^\x00-\x08\x0a-\x1f\x7f]*")  #169 (line in Coconut source)
_BRACE = re.compile(br"[ \t]*([{}])")  #170 (line in Coconut source)
_INDENT = re.compile(_SPACE)  #171 (line in Coconut source)
_NEW_LINE = re.compile(br"\r\n|\n|\r")  #172 (line in Coconut source)
_IGNORED = re.compile(br"[ \t]+|--[^\x00-\x08\x0a-\x1f\x7f]*")  #173 (line in Coconut source)
_IGNORED_SPACE = re.compile(br"[ \t]+")  #174 (line in Coconut source)
_SYMBOL = re.compile(br"""[^\x00-\x1f\x7f \:"{}()\[\],=<>+*&|!$%^@#?/\\~]+""")  #175 (line in Coconut source)
_OPERATOR = re.compile(br"[,=<>+*&|!$%^@#?/\\~.-]+|[()\[\]]")  #176 (line in Coconut source)
_STRING = re.compile(br"""\"((?:[^\x00-\x1f\x7f"]|(?<=\\)")*)\"""")  #177 (line in Coconut source)
_UNFINISHED = re.compile(br"""\"[^\x00-\x1f\x7f]*""")  #178 (line in Coconut source)
_LINE = re.compile(br"[^\x00-\x20\x7f][^\x00-\x08\x0a-\x1f\x7f]*")  #179 (line in Coconut source)
_LINE_IN_BRACES = re.compile(br"[^\x00-\x20\x7f{}][^\x00-\x08\x0a-\x1f\x7f{}]*")  #180 (line in Coconut source)


@_coconut_tco  #183 (line in Coconut source)
def _decode(s: bytes) -> str:  #183 (line in Coconut source)
    return _coconut_tail_call_of(s.decode)("utf-8", "replace")  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decode)  #183 (line in Coconut source)


if TYPE_CHECKING:  #186 (line in Coconut source)
    Lexed = _coconut.TypeAliasType("Lexed", '(_coconut.typing.Tuple[Position, Token, LexState])')  # type: _coconut.typing.TypeAlias  #186 (line in Coconut source)
else:  #186 (line in Coconut source)
    Lexed = _coconut_type_alias('Lexed', '(_coconut.typing.Tuple[Position, Token, LexState])', _coconut.globals())  #186 (line in Coconut source)



@_coconut_tco  #189 (line in Coconut source)
def _braces_or(state: LexState, other: _coconut.typing.Callable[[LexState], Lexed]) -> Lexed:  #189 (line in Coconut source)
    _coconut_where_token_0: _coconut.typing.Optional[Token] = {  #191 (line in Coconut source)
        b"{": OpenBrace(), b"}": CloseBrace()  #192 (line in Coconut source)
        }.get(state.source[state.offset:state.offset + 1])  #193 (line in Coconut source)


    if _coconut_where_token_0 is not None:  #190 (line in Coconut source)
        return (state.pos, _coconut_where_token_0, _advanced(state, 1))  #190 (line in Coconut source)
    return _coconut_tail_call_of(other)(state)  #190 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_braces_or)  #189 (line in Coconut source)


def _failed(state: LexState) -> Lexed:  #196 (line in Coconut source)
    # nothing can be there; what's after it isn't looked at
    _coconut_where_found_0 = _UNFINISHED.match(state.source, state.offset)  #203 (line in Coconut source)
    _coconut_where_size_0 = len(_coconut_where_found_0[0]) if _coconut_where_found_0 is not None else 0  #204 (line in Coconut source)
    _coconut_where_rest_0 = state.source[state.offset + _coconut_where_size_0:state.offset + _coconut_where_size_0 + 4]  #205 (line in Coconut source)
    _coconut_where_ended_0 = state._replace(offset=len(state.source))  #206 (line in Coconut source)


    return (  #198 (line in Coconut source)
        (incPos(_coconut_where_size_0, state.pos), LexicalError(_decode(_coconut_where_rest_0)), _coconut_where_ended_0)  #199 (line in Coconut source)
        if state.offset < len(state.source)  #200 (line in Coconut source)
        else (state.pos, EOF(), state))  #201 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_failed)  #196 (line in Coconut source)


@_coconut_tco  #209 (line in Coconut source)
def _section_token(state: LexState) -> Lexed:  #209 (line in Coconut source)
    string = _STRING.match(state.source, state.offset)  #210 (line in Coconut source)
    if string is not None:  #211 (line in Coconut source)
        return (state.pos, TokStr(_decode(string[1])), _advanced(state, len(string[0])))  #212 (line in Coconut source)
    symbol = _SYMBOL.match(state.source, state.offset)  #213 (line in Coconut source)
    operator = _OPERATOR.match(state.source, state.offset)  #214 (line in Coconut source)
    size = len(symbol[0]) if symbol is not None else 0  #215 (line in Coconut source)
    if operator is not None and len(operator[0]) > size:  #216 (line in Coconut source)
        return (  #217 (line in Coconut source)
            state.pos,  #218 (line in Coconut source)
            TokOther(_decode(operator[0])),  #219 (line in Coconut source)
            _advanced(state, len(operator[0])))  #220 (line in Coconut source)
    if symbol is not None:  #222 (line in Coconut source)
        return (state.pos, TokSym(_decode(symbol[0])), _advanced(state, size))  #223 (line in Coconut source)
    if state.source.startswith(b":", state.offset):  #224 (line in Coconut source)
        return (state.pos, Colon(), _advanced(state, 1))  #225 (line in Coconut source)
    return _coconut_tail_call_of(_braces_or)(state, _failed)  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_section_token)  #209 (line in Coconut source)


def _indented(state: LexState, mode: Mode) -> Lexed:  #229 (line in Coconut source)
    space = T.cast(T.Any, _INDENT.match(state.source, state.offset))[0]  #230 (line in Coconut source)
    checked = _checked(state, space, True)  #231 (line in Coconut source)
    if state.offset + len(space) == len(state.source):  #232 (line in Coconut source)
        return (state.pos, EOF(), _advanced(checked, len(space)))  #233 (line in Coconut source)
    # a non-breaking space takes two bytes, but only one column
    size = len(space) - space.count(b"\xc2")  #235 (line in Coconut source)
    return (  #236 (line in Coconut source)
        state.pos,  #237 (line in Coconut source)
        Indent(size),  #238 (line in Coconut source)
        checked._replace(  #239 (line in Coconut source)
            offset=state.offset + len(space), pos=incPos(size, state.pos), mode=mode))  #240 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_indented)  #229 (line in Coconut source)


if TYPE_CHECKING:  #245 (line in Coconut source)
    @_coconut_tco  #245 (line in Coconut source)
    def _line_of_section(state: LexState, brace: _coconut.typing.Optional[re.Match[bytes]]) -> Lexed:  #245 (line in Coconut source)

        if brace is None:  #247 (line in Coconut source)
            return _indented(state, Mode.SECTION)  #247 (line in Coconut source)
        return (  #248 (line in Coconut source)
            state.pos,  #249 (line in Coconut source)
            OpenBrace() if brace[1] == b"{" else CloseBrace(),  #250 (line in Coconut source)
            _advanced(state, len(brace[0])))  #251 (line in Coconut source)


#: what a mode at the start of a line turns into inside it, and the other way
else:  #245 (line in Coconut source)
    @_coconut_tco  #245 (line in Coconut source)
    @_coconut_match_params('0 state, brace', {"state": 'LexState', "brace": '_coconut.typing.Optional[re.Match[bytes]]', "return": 'Lexed'})  #245 (line in Coconut source)
    def _line_of_section(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #245 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #245 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #245 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #245 (line in Coconut source)
        if not _coconut_match_check_1:  #247 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("state" not in _coconut_match_kwargs):  #247 (line in Coconut source)
                if _coconut_match_args[1] is None:  #247 (line in Coconut source)
                    _coconut_match_set_name_state = _coconut_match_args[0]  #247 (line in Coconut source)
                    if not _coconut_match_kwargs:  #247 (line in Coconut source)
                        _coconut_match_check_1 = True  #247 (line in Coconut source)
            if _coconut_match_check_1:  #247 (line in Coconut source)
                state = _coconut_match_set_name_state  #247 (line in Coconut source)

                return _coconut_tail_call_of(_indented)(state, Mode.SECTION)  #247 (line in Coconut source)

        if not _coconut_match_check_1:  #248 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("state" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("brace" in _coconut_match_kwargs)):  #248 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("state")  #248 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("brace")  #248 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_temp_20  #248 (line in Coconut source)
                _coconut_match_set_name_brace = _coconut_match_temp_21  #248 (line in Coconut source)
                if not _coconut_match_kwargs:  #248 (line in Coconut source)
                    _coconut_match_check_1 = True  #248 (line in Coconut source)
            if _coconut_match_check_1:  #248 (line in Coconut source)
                state = _coconut_match_set_name_state  #248 (line in Coconut source)
                brace = _coconut_match_set_name_brace  #248 (line in Coconut source)

                return (state.pos,  #249 (line in Coconut source)
                    OpenBrace() if brace[1] == b"{" else CloseBrace(),  #250 (line in Coconut source)
                    _advanced(state, len(brace[0])))  #251 (line in Coconut source)




        if _coconut_match_check_1 is False:  #245 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _line_of_section', _coconut_match_args, _coconut_match_kwargs)  #245 (line in Coconut source)




_INSIDE = {  #256 (line in Coconut source)
    Mode.LINE_OF_SECTION: Mode.SECTION,  #257 (line in Coconut source)
    Mode.LINE_OF_FIELD: Mode.FIELD,  #258 (line in Coconut source)
    Mode.LINE_IN_BRACES: Mode.BRACES}  #259 (line in Coconut source)
_AT_LINE = {inside: line for line, inside in _INSIDE.items()}  #261 (line in Coconut source)


@_coconut_tco  #264 (line in Coconut source)
def lexToken(state: LexState) -> Lexed:  #264 (line in Coconut source)
    """
    lexToken :: Lex LToken
    -- the next token, with its position, and the state after it
    """  #268 (line in Coconut source)
    while True:  #264 (line in Coconut source)
        if state.mode == Mode.START:  #269 (line in Coconut source)
            try:  #270 (line in Coconut source)
                _coconut_tre_check_0 = lexToken is _coconut_recursive_func_0  #270 (line in Coconut source)
            except _coconut.NameError:  #270 (line in Coconut source)
                _coconut_tre_check_0 = False  #270 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #270 (line in Coconut source)
                (state,) = (  #270 (line in Coconut source)
                    _warned(  #271 (line in Coconut source)
                        state._replace(offset=3, mode=Mode.LINE_OF_SECTION), LexWarningBOM())  #272 (line in Coconut source)
                    if state.source.startswith(b"\xef\xbb\xbf")  #274 (line in Coconut source)
                    else state._replace(mode=Mode.LINE_OF_SECTION),)  #275 (line in Coconut source)
                continue  #270 (line in Coconut source)
            else:  #270 (line in Coconut source)
                return _coconut_tail_call_of(lexToken)(  #270 (line in Coconut source)
                    _warned(  #271 (line in Coconut source)
                        state._replace(offset=3, mode=Mode.LINE_OF_SECTION), LexWarningBOM())  #272 (line in Coconut source)
                    if state.source.startswith(b"\xef\xbb\xbf")  #274 (line in Coconut source)
                    else state._replace(mode=Mode.LINE_OF_SECTION))  #275 (line in Coconut source)

        if state.mode in _INSIDE:  #279 (line in Coconut source)
            return _coconut_tail_call_of(_at_line)(state)  #278 (line in Coconut source)
        return _coconut_tail_call_of(_inside)(state)  #280 (line in Coconut source)
        return None  #264 (line in Coconut source)


_coconut_recursive_func_0 = lexToken  #264 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(lexToken)  #264 (line in Coconut source)


@_coconut_tco  #284 (line in Coconut source)
def _at_line(state: LexState) -> Lexed:  #284 (line in Coconut source)
    blank = _BLANK_LINE.match(state.source, state.offset)  #285 (line in Coconut source)
    if blank is not None:  #286 (line in Coconut source)
        return _coconut_tail_call_of(lexToken)(  #287 (line in Coconut source)
            _next_line(_checked(state, blank[0], False), len(blank[0]), state.mode))  #288 (line in Coconut source)
    comment = _COMMENT.match(state.source, state.offset)  #290 (line in Coconut source)
    if comment is not None:  #291 (line in Coconut source)
        return _coconut_tail_call_of(lexToken)(_advanced(state, len(comment[0])))  #292 (line in Coconut source)
    if state.mode == Mode.LINE_OF_SECTION:  #293 (line in Coconut source)
        return _coconut_tail_call_of(_line_of_section)(state, _BRACE.match(state.source, state.offset))  #294 (line in Coconut source)
    if state.mode == Mode.LINE_OF_FIELD:  #295 (line in Coconut source)
        return _coconut_tail_call_of(_indented)(state, Mode.FIELD)  #296 (line in Coconut source)
    return _coconut_tail_call_of(lexToken)(state._replace(mode=Mode.BRACES))  #297 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_at_line)  #284 (line in Coconut source)


@_coconut_tco  #300 (line in Coconut source)
def _inside(state: LexState) -> Lexed:  #300 (line in Coconut source)
    in_section = state.mode == Mode.SECTION  #301 (line in Coconut source)
    ignored = (_IGNORED if in_section else _IGNORED_SPACE).match(  #302 (line in Coconut source)
        state.source, state.offset)  #303 (line in Coconut source)
    if ignored is not None:  #305 (line in Coconut source)
        return _coconut_tail_call_of(lexToken)(_advanced(state, len(ignored[0])))  #306 (line in Coconut source)
    new_line = _NEW_LINE.match(state.source, state.offset)  #307 (line in Coconut source)
    if new_line is not None:  #308 (line in Coconut source)
        return _coconut_tail_call_of(lexToken)(_next_line(state, len(new_line[0]), _AT_LINE[state.mode]))  #309 (line in Coconut source)
    if in_section:  #310 (line in Coconut source)
        return _coconut_tail_call_of(_section_token)(state)  #311 (line in Coconut source)
    line = (_LINE if state.mode == Mode.FIELD else _LINE_IN_BRACES).match(  #312 (line in Coconut source)
        state.source, state.offset)  #313 (line in Coconut source)
    if line is not None:  #315 (line in Coconut source)
        return (  #316 (line in Coconut source)
            state.pos,  #317 (line in Coconut source)
            TokFieldLine(_decode(line[0])),  #318 (line in Coconut source)
            _advanced(state, len(line[0])))  #319 (line in Coconut source)
    if state.mode == Mode.FIELD:  #321 (line in Coconut source)
        return _coconut_tail_call_of(_failed)(state)  #321 (line in Coconut source)
    return _coconut_tail_call_of(_braces_or)(state, _failed)  #321 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_inside)  #300 (line in Coconut source)


__all__ = [  #324 (line in Coconut source)
    "CloseBrace",  #325 (line in Coconut source)
    "Colon",  #326 (line in Coconut source)
    "describeToken",  #327 (line in Coconut source)
    "EOF",  #328 (line in Coconut source)
    "Indent",  #329 (line in Coconut source)
    "LexBraces",  #330 (line in Coconut source)
    "Lexed",  #331 (line in Coconut source)
    "LexicalError",  #332 (line in Coconut source)
    "LexInconsistentIndentation",  #333 (line in Coconut source)
    "LexState",  #334 (line in Coconut source)
    "lexToken",  #335 (line in Coconut source)
    "LexWarning",  #336 (line in Coconut source)
    "LexWarningBOM",  #337 (line in Coconut source)
    "LexWarningNBSP",  #338 (line in Coconut source)
    "LexWarningTab",  #339 (line in Coconut source)
    "LexWarningType",  #340 (line in Coconut source)
    "Mode",  #341 (line in Coconut source)
    "OpenBrace",  #342 (line in Coconut source)
    "Token",  #343 (line in Coconut source)
    "TokFieldLine",  #344 (line in Coconut source)
    "TokOther",  #345 (line in Coconut source)
    "TokStr",  #346 (line in Coconut source)
    "TokSym",  #347 (line in Coconut source)
    "toPWarnings"]  #348 (line in Coconut source)
