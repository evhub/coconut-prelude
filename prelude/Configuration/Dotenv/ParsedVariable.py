#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb2bc34df

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Configuration/Dotenv/ParsedVariable.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Configuration.Dotenv.ParsedVariable (the dotenv package): variables as they're written in a
file, and what they stand for.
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

from prelude.base.io import IO  #8 (line in Coconut source)
from prelude.base.types import maybe  #9 (line in Coconut source)
from prelude.Configuration.Dotenv.Environment import lookupEnv  #10 (line in Coconut source)
from prelude.Control.Monad import foldM  #11 (line in Coconut source)
from prelude.Control.Monad import mapM  #11 (line in Coconut source)
from prelude.System.Process import readProcess  #12 (line in Coconut source)


class _coconut_union_VarFragment(_coconut.union_base):  #15 (line in Coconut source)
    """
    data VarFragment = VarInterpolation String | VarLiteral String
                     | CommandInterpolation String [String]
    """  #19 (line in Coconut source)
    __slots__ = ()  #15 (line in Coconut source)
    if TYPE_CHECKING:  #15 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[VarInterpolation], _coconut.typing.Type[VarLiteral], _coconut.typing.Type[CommandInterpolation]], ...]]'  #15 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_VarFragment]]'  #15 (line in Coconut source)
    else:  #15 (line in Coconut source)
        _coconut_union_variants = ('VarInterpolation', 'VarLiteral', 'CommandInterpolation')  #15 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_VarFragment = _coconut.class_named(_coconut_py_str('VarFragment'))(_coconut_union_VarFragment)  #15 (line in Coconut source)
class VarInterpolation(_coconut_union_VarFragment, _coconut.NamedTuple("VarInterpolation", [("variable", 'str')]), _coconut.union_variant):  #20 (line in Coconut source)
    __slots__ = ()  #20 (line in Coconut source)
    _coconut_is_data = True  #20 (line in Coconut source)
    __match_args__ = ('variable',)  #20 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #20 (line in Coconut source)
    def __eq__(self, other):  #20 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #20 (line in Coconut source)
    def __hash__(self):  #20 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #20 (line in Coconut source)
    if not TYPE_CHECKING:  #20 (line in Coconut source)
        variable: str  #20 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #20 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #20 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #20 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #20 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #20 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (variable,) = _coconut.data_field_getters(1)  #20 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #20 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('variable',))  #20 (line in Coconut source)
class VarLiteral(_coconut_union_VarFragment, _coconut.NamedTuple("VarLiteral", [("text", 'str')]), _coconut.union_variant):  #21 (line in Coconut source)
    __slots__ = ()  #21 (line in Coconut source)
    _coconut_is_data = True  #21 (line in Coconut source)
    __match_args__ = ('text',)  #21 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #21 (line in Coconut source)
    def __eq__(self, other):  #21 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #21 (line in Coconut source)
    def __hash__(self):  #21 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #21 (line in Coconut source)
    if not TYPE_CHECKING:  #21 (line in Coconut source)
        text: str  #21 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #21 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #21 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #21 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #21 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #21 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #21 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #21 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #21 (line in Coconut source)
class CommandInterpolation(_coconut_union_VarFragment, _coconut.NamedTuple("CommandInterpolation", [("command", 'str'), ("arguments", 'T.List[str]')]), _coconut.union_variant):  #22 (line in Coconut source)
    __slots__ = ()  #22 (line in Coconut source)
    _coconut_is_data = True  #22 (line in Coconut source)
    __match_args__ = ('command', 'arguments')  #22 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #22 (line in Coconut source)
    def __eq__(self, other):  #22 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #22 (line in Coconut source)
    def __hash__(self):  #22 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #22 (line in Coconut source)
    if not TYPE_CHECKING:  #22 (line in Coconut source)
        command: str  #22 (line in Coconut source)
        arguments: T.List[str]  #22 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #22 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #22 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #22 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #22 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #22 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (command, arguments,) = _coconut.data_field_getters(2)  #22 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #22 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('command', 'arguments'))  #22 (line in Coconut source)


if TYPE_CHECKING:  #15 (line in Coconut source)
    VarFragment: _coconut.typing.TypeAlias = VarInterpolation | VarLiteral | CommandInterpolation  #15 (line in Coconut source)
else:  #15 (line in Coconut source)
    _coconut_union_VarFragment.__union_variants__ = (VarInterpolation, VarLiteral, CommandInterpolation)  #15 (line in Coconut source)
    _coconut_union_VarFragment.__union__ = _coconut_union_VarFragment  #15 (line in Coconut source)
    VarFragment = _coconut_union_VarFragment  #15 (line in Coconut source)

class _coconut_union_VarValue(_coconut.union_base):  #25 (line in Coconut source)
    """
    data VarValue = Unquoted VarContents | SingleQuoted VarContents | DoubleQuoted VarContents
    """  #28 (line in Coconut source)
    __slots__ = ()  #25 (line in Coconut source)
    if TYPE_CHECKING:  #25 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Unquoted], _coconut.typing.Type[SingleQuoted], _coconut.typing.Type[DoubleQuoted]], ...]]'  #25 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_VarValue]]'  #25 (line in Coconut source)
    else:  #25 (line in Coconut source)
        _coconut_union_variants = ('Unquoted', 'SingleQuoted', 'DoubleQuoted')  #25 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_VarValue = _coconut.class_named(_coconut_py_str('VarValue'))(_coconut_union_VarValue)  #25 (line in Coconut source)
class Unquoted(_coconut_union_VarValue, _coconut.NamedTuple("Unquoted", [("contents", 'T.List[VarFragment]')]), _coconut.union_variant):  #29 (line in Coconut source)
    __slots__ = ()  #29 (line in Coconut source)
    _coconut_is_data = True  #29 (line in Coconut source)
    __match_args__ = ('contents',)  #29 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #29 (line in Coconut source)
    def __eq__(self, other):  #29 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #29 (line in Coconut source)
    def __hash__(self):  #29 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #29 (line in Coconut source)
    if not TYPE_CHECKING:  #29 (line in Coconut source)
        contents: T.List[VarFragment]  #29 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #29 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #29 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #29 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #29 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #29 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (contents,) = _coconut.data_field_getters(1)  #29 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #29 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('contents',))  #29 (line in Coconut source)
class SingleQuoted(_coconut_union_VarValue, _coconut.NamedTuple("SingleQuoted", [("contents", 'T.List[VarFragment]')]), _coconut.union_variant):  #30 (line in Coconut source)
    __slots__ = ()  #30 (line in Coconut source)
    _coconut_is_data = True  #30 (line in Coconut source)
    __match_args__ = ('contents',)  #30 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #30 (line in Coconut source)
    def __eq__(self, other):  #30 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #30 (line in Coconut source)
    def __hash__(self):  #30 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #30 (line in Coconut source)
    if not TYPE_CHECKING:  #30 (line in Coconut source)
        contents: T.List[VarFragment]  #30 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #30 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #30 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #30 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #30 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #30 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (contents,) = _coconut.data_field_getters(1)  #30 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #30 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('contents',))  #30 (line in Coconut source)
class DoubleQuoted(_coconut_union_VarValue, _coconut.NamedTuple("DoubleQuoted", [("contents", 'T.List[VarFragment]')]), _coconut.union_variant):  #31 (line in Coconut source)
    __slots__ = ()  #31 (line in Coconut source)
    _coconut_is_data = True  #31 (line in Coconut source)
    __match_args__ = ('contents',)  #31 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #31 (line in Coconut source)
    def __eq__(self, other):  #31 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #31 (line in Coconut source)
    def __hash__(self):  #31 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #31 (line in Coconut source)
    if not TYPE_CHECKING:  #31 (line in Coconut source)
        contents: T.List[VarFragment]  #31 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #31 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #31 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #31 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #31 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #31 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (contents,) = _coconut.data_field_getters(1)  #31 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #31 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('contents',))  #31 (line in Coconut source)


if TYPE_CHECKING:  #25 (line in Coconut source)
    VarValue: _coconut.typing.TypeAlias = Unquoted | SingleQuoted | DoubleQuoted  #25 (line in Coconut source)
else:  #25 (line in Coconut source)
    _coconut_union_VarValue.__union_variants__ = (Unquoted, SingleQuoted, DoubleQuoted)  #25 (line in Coconut source)
    _coconut_union_VarValue.__union__ = _coconut_union_VarValue  #25 (line in Coconut source)
    VarValue = _coconut_union_VarValue  #25 (line in Coconut source)

class ParsedVariable(_coconut.NamedTuple("ParsedVariable", [("name", 'str'), ("setting", 'VarValue')])):  #34 (line in Coconut source)
    """
    data ParsedVariable = ParsedVariable VarName VarValue
    """  #37 (line in Coconut source)


    __slots__ = ()  #34 (line in Coconut source)
    _coconut_is_data = True  #34 (line in Coconut source)
    __match_args__ = ('name', 'setting')  #34 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #34 (line in Coconut source)
    def __eq__(self, other):  #34 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #34 (line in Coconut source)
    def __hash__(self):  #34 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #34 (line in Coconut source)
    if not TYPE_CHECKING:  #34 (line in Coconut source)
        name: str  #34 (line in Coconut source)
        setting: VarValue  #34 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #34 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #34 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #34 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #34 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #34 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, setting,) = _coconut.data_field_getters(2)  #34 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #34 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'setting'))  #34 (line in Coconut source)

def _as_written(fragment: VarFragment) -> str:  #40 (line in Coconut source)
    _coconut_case_match_to_0 = fragment  #40 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #41 (line in Coconut source)
    if TYPE_CHECKING:  #41 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #41 (line in Coconut source)
        _coconut_match_set_name_command = _coconut.unmatched  #41 (line in Coconut source)
        _coconut_match_set_name_arguments = _coconut.unmatched  #41 (line in Coconut source)
        command = _coconut.unmatched  #41 (line in Coconut source)
        arguments = _coconut.unmatched  #41 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, CommandInterpolation):  #41 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is CommandInterpolation and _coconut.len(_coconut_case_match_to_0) == 2 else _coconut_match_data_fields(_coconut_case_match_to_0, CommandInterpolation, 'CommandInterpolation', 2)  #41 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #41 (line in Coconut source)
            _coconut_match_set_name_command = _coconut_match_temp_0[0]  #41 (line in Coconut source)
            _coconut_match_set_name_arguments = _coconut_match_temp_0[1]  #41 (line in Coconut source)
            _coconut_case_match_check_0 = True  #41 (line in Coconut source)
    if _coconut_case_match_check_0:  #41 (line in Coconut source)
        command = _coconut_match_set_name_command  #41 (line in Coconut source)
        arguments = _coconut_match_set_name_arguments  #41 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #41 (line in Coconut source)
        return " ".join([command, *arguments])  #41 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #42 (line in Coconut source)
        if TYPE_CHECKING:  #42 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #42 (line in Coconut source)
            _coconut_match_set_name_name = _coconut.unmatched  #42 (line in Coconut source)
            name = _coconut.unmatched  #42 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, VarInterpolation):  #42 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is VarInterpolation and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, VarInterpolation, 'VarInterpolation', 1)  #42 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #42 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_1[0]  #42 (line in Coconut source)
                _coconut_case_match_check_0 = True  #42 (line in Coconut source)
        if _coconut_case_match_check_0:  #42 (line in Coconut source)
            name = _coconut_match_set_name_name  #42 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #42 (line in Coconut source)
            return name  #42 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #43 (line in Coconut source)
        if TYPE_CHECKING:  #43 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #43 (line in Coconut source)
            _coconut_match_set_name_text = _coconut.unmatched  #43 (line in Coconut source)
            text = _coconut.unmatched  #43 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, VarLiteral):  #43 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is VarLiteral and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, VarLiteral, 'VarLiteral', 1)  #43 (line in Coconut source)
            if _coconut_match_temp_2 is not None:  #43 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_match_temp_2[0]  #43 (line in Coconut source)
                _coconut_case_match_check_0 = True  #43 (line in Coconut source)
        if _coconut_case_match_check_0:  #43 (line in Coconut source)
            text = _coconut_match_set_name_text  #43 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #43 (line in Coconut source)
            return text  #43 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #40 (line in Coconut source)
        if TYPE_CHECKING:  #40 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #40 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, CommandInterpolation) or _coconut.isinstance(_coconut_case_match_to_0, VarInterpolation) or _coconut.isinstance(_coconut_case_match_to_0, VarLiteral):  #40 (line in Coconut source)
                _coconut.match_already_handled()  #40 (line in Coconut source)
            else:  #40 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #40 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #40 (line in Coconut source)

    raise _coconut_MatchError('def _as_written(fragment: VarFragment) -> str = match fragment:', _coconut_case_match_to_0)  #40 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_as_written)  #40 (line in Coconut source)


if TYPE_CHECKING:  #46 (line in Coconut source)
    @_coconut_tco  #46 (line in Coconut source)
    def _expanded(previous: T.List[(_coconut.typing.Tuple[str, str])], fragment: VarFragment) -> IO[str]:  #46 (line in Coconut source)
        """A fragment's text, where variables from earlier in the file go before the environment's."""  #46 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #46 (line in Coconut source)
            if _coconut.isinstance(fragment, VarLiteral) or _coconut.isinstance(fragment, VarInterpolation) or _coconut.isinstance(fragment, CommandInterpolation):  #46 (line in Coconut source)
                pass  #46 (line in Coconut source)
            else:  #46 (line in Coconut source)
                _coconut.match_must_be_total(fragment)  #46 (line in Coconut source)
        if _coconut.isinstance(fragment, VarLiteral):  #49 (line in Coconut source)
            text = fragment.text  #49 (line in Coconut source)
            return IO.__pure__(text)  #49 (line in Coconut source)
        if _coconut.isinstance(fragment, VarInterpolation):  #50 (line in Coconut source)
            name = fragment.variable  #50 (line in Coconut source)
            found = [value for key, value in previous if key == name]  #51 (line in Coconut source)
            return IO.__pure__(found[-1]) if found else lookupEnv(name).__fmap__(_coconut_partial(maybe, "", ident))  #52 (line in Coconut source)
        # (without the newline that a command ends its output with)
        if _coconut.isinstance(fragment, CommandInterpolation):  #54 (line in Coconut source)
            command = fragment.command  #54 (line in Coconut source)
            arguments = fragment.arguments  #54 (line in Coconut source)
            return readProcess(command, arguments, "").__fmap__(_coconut.operator.itemgetter((_coconut.slice(None, -1))))  #55 (line in Coconut source)


        raise _coconut.NotImplementedError  #46 (line in Coconut source)
else:  #46 (line in Coconut source)
    @_coconut_tco  #46 (line in Coconut source)
    @_coconut_match_params('2 previous, fragment', {"previous": 'T.List[(_coconut.typing.Tuple[str, str])]', "fragment": 'VarFragment', "return": 'IO[str]'})  #46 (line in Coconut source)
    def _expanded(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #46 (line in Coconut source)
        """A fragment's text, where variables from earlier in the file go before the environment's."""  #46 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #46 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #46 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #46 (line in Coconut source)
        if not _coconut_match_check_0:  #49 (line in Coconut source)
            if _coconut_match_args_len == 2:  #49 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1]  #49 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, VarLiteral):  #49 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is VarLiteral and _coconut.len(_coconut_match_temp_3) == 1 else _coconut_match_data_fields(_coconut_match_temp_3, VarLiteral, 'VarLiteral', 1)  #49 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #49 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_4[0]  #49 (line in Coconut source)
                        if not _coconut_match_kwargs:  #49 (line in Coconut source)
                            _coconut_match_check_0 = True  #49 (line in Coconut source)
            if _coconut_match_check_0:  #49 (line in Coconut source)
                text = _coconut_match_set_name_text  #49 (line in Coconut source)

                return _coconut_tail_call_of(IO.__pure__)(text)  #49 (line in Coconut source)

        if not _coconut_match_check_0:  #50 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("previous" not in _coconut_match_kwargs):  #50 (line in Coconut source)
                _coconut_match_set_name_previous = _coconut_match_args[0]  #50 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1]  #50 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, VarInterpolation):  #50 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_temp_5 if _coconut_type(_coconut_match_temp_5) is VarInterpolation and _coconut.len(_coconut_match_temp_5) == 1 else _coconut_match_data_fields(_coconut_match_temp_5, VarInterpolation, 'VarInterpolation', 1)  #50 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #50 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_6[0]  #50 (line in Coconut source)
                        if not _coconut_match_kwargs:  #50 (line in Coconut source)
                            _coconut_match_check_0 = True  #50 (line in Coconut source)
            if _coconut_match_check_0:  #50 (line in Coconut source)
                previous = _coconut_match_set_name_previous  #50 (line in Coconut source)
                name = _coconut_match_set_name_name  #50 (line in Coconut source)

                found = [value for key, value in previous if key == name]  #51 (line in Coconut source)
                if found:  #52 (line in Coconut source)
                    return _coconut_tail_call_of(IO.__pure__)(found[-1])  #52 (line in Coconut source)
                return _coconut_tail_call_of(lookupEnv(name).__fmap__)(_coconut_partial(maybe, "", ident))  #52 (line in Coconut source)


        if not _coconut_match_check_0:  #54 (line in Coconut source)
            if _coconut_match_args_len == 2:  #54 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1]  #54 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, CommandInterpolation):  #54 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_temp_7 if _coconut_type(_coconut_match_temp_7) is CommandInterpolation and _coconut.len(_coconut_match_temp_7) == 2 else _coconut_match_data_fields(_coconut_match_temp_7, CommandInterpolation, 'CommandInterpolation', 2)  #54 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #54 (line in Coconut source)
                        _coconut_match_set_name_command = _coconut_match_temp_8[0]  #54 (line in Coconut source)
                        _coconut_match_set_name_arguments = _coconut_match_temp_8[1]  #54 (line in Coconut source)
                        if not _coconut_match_kwargs:  #54 (line in Coconut source)
                            _coconut_match_check_0 = True  #54 (line in Coconut source)
            if _coconut_match_check_0:  #54 (line in Coconut source)
                command = _coconut_match_set_name_command  #54 (line in Coconut source)
                arguments = _coconut_match_set_name_arguments  #54 (line in Coconut source)

                return _coconut_tail_call_of(readProcess(command, arguments, "").__fmap__)(_coconut.operator.itemgetter((_coconut.slice(None, -1))))  #55 (line in Coconut source)



        if _coconut_match_check_0 is False:  #46 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _expanded', _coconut_match_args, _coconut_match_kwargs)  #46 (line in Coconut source)




@_coconut_tco  #58 (line in Coconut source)
def _expand(previous: T.List[(_coconut.typing.Tuple[str, str])], value: VarValue) -> IO[str]:  #58 (line in Coconut source)
    if (_coconut.isinstance)(value, SingleQuoted):  #59 (line in Coconut source)
        return _coconut_tail_call_of(IO.__pure__)("".join(map(_as_written, value.contents)))  #59 (line in Coconut source)
    return _coconut_tail_call_of(_joined)(previous, value.contents)  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_expand)  #58 (line in Coconut source)


@_coconut_tco  #64 (line in Coconut source)
def _joined(previous: T.List[(_coconut.typing.Tuple[str, str])], contents: T.List[VarFragment]) -> IO[str]:  #64 (line in Coconut source)
    if contents:  #66 (line in Coconut source)
        return _coconut_tail_call_of(mapM(_coconut_partial(_expanded, previous), contents).__fmap__)("".join)  #65 (line in Coconut source)
    return _coconut_tail_call_of(IO.__pure__)("")  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_joined)  #64 (line in Coconut source)


@_coconut_tco  #71 (line in Coconut source)
def interpolateParsedVariables(  #71 (line in Coconut source)
    variables: T.List[ParsedVariable]  #72 (line in Coconut source)
    ) -> IO[T.List[(_coconut.typing.Tuple[str, str])]]:  #73 (line in Coconut source)
    """
    interpolateParsedVariables :: [ParsedVariable] -> IO [(String, String)]
    """  #76 (line in Coconut source)

    @_coconut_tco  #78 (line in Coconut source)
    @_coconut_match_params('2 previous, _coconut_match_arg_1', {"_coconut_match_arg_1": 'ParsedVariable'}, closure={"ParsedVariable": lambda: ParsedVariable})  #78 (line in Coconut source)
    def add(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  # pyright: ignore[reportRedeclaration]  #78 (line in Coconut source)
        if TYPE_CHECKING:  #78 (line in Coconut source)
            _coconut_match_set_name_previous = _coconut.unmatched  #78 (line in Coconut source)
            _coconut_match_set_name_name = _coconut.unmatched  #78 (line in Coconut source)
            _coconut_match_set_name_value = _coconut.unmatched  #78 (line in Coconut source)
            previous = _coconut.unmatched  #78 (line in Coconut source)
            name = _coconut.unmatched  #78 (line in Coconut source)
            value = _coconut.unmatched  #78 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #78 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #78 (line in Coconut source)
        if not (_coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("previous" not in _coconut_match_kwargs)):  #78 (line in Coconut source)
            raise _coconut_FunctionMatchError('def add(previous, ParsedVariable(name, value))', _coconut_match_args, _coconut_match_kwargs)  #78 (line in Coconut source)
        _coconut_match_set_name_previous = _coconut_match_args[0]  #78 (line in Coconut source)
        _coconut_match_temp_9 = _coconut_match_args[1]  #78 (line in Coconut source)
        if not (_coconut.isinstance(_coconut_match_temp_9, ParsedVariable)):  #78 (line in Coconut source)
            raise _coconut_FunctionMatchError('def add(previous, ParsedVariable(name, value))', _coconut_match_args, _coconut_match_kwargs)  #78 (line in Coconut source)
        _coconut_match_temp_10 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is ParsedVariable and _coconut.len(_coconut_match_temp_9) == 2 else _coconut_match_data_fields(_coconut_match_temp_9, ParsedVariable, 'ParsedVariable', 2)  #78 (line in Coconut source)
        if _coconut_match_temp_10 is None:  #78 (line in Coconut source)
            raise _coconut_FunctionMatchError('def add(previous, ParsedVariable(name, value))', _coconut_match_args, _coconut_match_kwargs)  #78 (line in Coconut source)
        _coconut_match_set_name_name = _coconut_match_temp_10[0]  #78 (line in Coconut source)
        _coconut_match_set_name_value = _coconut_match_temp_10[1]  #78 (line in Coconut source)
        if _coconut_match_kwargs:  #78 (line in Coconut source)
            raise _coconut_FunctionMatchError('def add(previous, ParsedVariable(name, value))', _coconut_match_args, _coconut_match_kwargs)  #78 (line in Coconut source)
        previous = _coconut_match_set_name_previous  #78 (line in Coconut source)
        name = _coconut_match_set_name_name  #78 (line in Coconut source)
        value = _coconut_match_set_name_value  #78 (line in Coconut source)

        return _coconut_tail_call_of(_expand(previous, value).__fmap__)(lambda text: [*previous, (name, text)])  #79 (line in Coconut source)

    if TYPE_CHECKING:  #78 (line in Coconut source)
        @_coconut_match_signature(add)  # type: ignore  #78 (line in Coconut source)
        def add(previous: _coconut.typing.Any, _coconut_match_arg_1: "ParsedVariable", /): ...  #78 (line in Coconut source)


    start: T.List[(_coconut.typing.Tuple[str, str])] = []  #81 (line in Coconut source)
    if variables:  #82 (line in Coconut source)
        return _coconut_tail_call_of(foldM)(add, start, variables)  #82 (line in Coconut source)
    return _coconut_tail_call_of(IO.__pure__)(start)  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(interpolateParsedVariables)  #71 (line in Coconut source)


__all__ = [  #85 (line in Coconut source)
    "ParsedVariable",  #86 (line in Coconut source)
    "VarValue",  #87 (line in Coconut source)
    "Unquoted",  #88 (line in Coconut source)
    "SingleQuoted",  #89 (line in Coconut source)
    "DoubleQuoted",  #90 (line in Coconut source)
    "VarFragment",  #91 (line in Coconut source)
    "VarInterpolation",  #92 (line in Coconut source)
    "VarLiteral",  #93 (line in Coconut source)
    "CommandInterpolation",  #94 (line in Coconut source)
    "interpolateParsedVariables"]  #95 (line in Coconut source)
