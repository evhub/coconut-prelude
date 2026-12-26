#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8ac3582e

# Compiled with Coconut version 3.4.0-post_dev75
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
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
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



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)
from itertools import groupby  #8 (line in Coconut source)

from prelude.base.deriving import deriving  #10 (line in Coconut source)
from prelude.base.deriving import Read  #10 (line in Coconut source)


@deriving(Read)  #13 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('FillStrategy'))  #14 (line in Coconut source)
class _coconut_union_FillStrategy(_coconut.union_base):  #14 (line in Coconut source)
    """data FillStrategy = NoFill | FillIndent Int | FillPrefix Text -- what goes before a line"""  #15 (line in Coconut source)
    __slots__ = ()  #14 (line in Coconut source)
    if TYPE_CHECKING:  #14 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[NoFill], _coconut.typing.Type[FillIndent], _coconut.typing.Type[FillPrefix]], ...]]'  #14 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_FillStrategy]]'  #14 (line in Coconut source)
    else:  #14 (line in Coconut source)
        _coconut_union_variants = ('NoFill', 'FillIndent', 'FillPrefix')  #14 (line in Coconut source)
class NoFill(_coconut_union_FillStrategy, _coconut.collections.namedtuple("NoFill", ()), _coconut.union_variant):  #16 (line in Coconut source)
    __slots__ = ()  #16 (line in Coconut source)
    _coconut_is_data = True  #16 (line in Coconut source)
    __match_args__ = ()  #16 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #16 (line in Coconut source)
    def __eq__(self, other):  #16 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #16 (line in Coconut source)
    def __hash__(self):  #16 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #16 (line in Coconut source)
    if not TYPE_CHECKING:  #16 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #16 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #16 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #16 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #16 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #16 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #16 (line in Coconut source)

class FillIndent(_coconut_union_FillStrategy, _coconut.NamedTuple("FillIndent", [("width", 'int')]), _coconut.union_variant):  #17 (line in Coconut source)
    __slots__ = ()  #17 (line in Coconut source)
    _coconut_is_data = True  #17 (line in Coconut source)
    __match_args__ = ('width',)  #17 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #17 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #17 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #17 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #17 (line in Coconut source)
    def __eq__(self, other):  #17 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #17 (line in Coconut source)
    def __hash__(self):  #17 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #17 (line in Coconut source)
    if not TYPE_CHECKING:  #17 (line in Coconut source)
        width: int  #17 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #17 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #17 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #17 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #17 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #17 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (width,) = _coconut.data_field_getters(1)  #17 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #17 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('width',))  #17 (line in Coconut source)
class FillPrefix(_coconut_union_FillStrategy, _coconut.NamedTuple("FillPrefix", [("prefix", 'str')]), _coconut.union_variant):  #18 (line in Coconut source)
    __slots__ = ()  #18 (line in Coconut source)
    _coconut_is_data = True  #18 (line in Coconut source)
    __match_args__ = ('prefix',)  #18 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #18 (line in Coconut source)
    def __eq__(self, other):  #18 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #18 (line in Coconut source)
    def __hash__(self):  #18 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #18 (line in Coconut source)
    if not TYPE_CHECKING:  #18 (line in Coconut source)
        prefix: str  #18 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #18 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #18 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #18 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #18 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #18 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (prefix,) = _coconut.data_field_getters(1)  #18 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #18 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('prefix',))  #18 (line in Coconut source)


if TYPE_CHECKING:  #14 (line in Coconut source)
    FillStrategy = NoFill | FillIndent | FillPrefix  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    _coconut_union_FillStrategy.__union_variants__ = (NoFill, FillIndent, FillPrefix)  #14 (line in Coconut source)
    _coconut_union_FillStrategy.__union__ = _coconut_union_FillStrategy  #14 (line in Coconut source)
    FillStrategy = _coconut_union_FillStrategy  #14 (line in Coconut source)

@deriving(Read)  #21 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('FillScope'))  #22 (line in Coconut source)
class _coconut_union_FillScope(_coconut.union_base):  #22 (line in Coconut source)
    """data FillScope = FillAfterFirst | FillAll -- which lines it goes before"""  #23 (line in Coconut source)
    __slots__ = ()  #22 (line in Coconut source)
    if TYPE_CHECKING:  #22 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[FillAfterFirst], _coconut.typing.Type[FillAll]], ...]]'  #22 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_FillScope]]'  #22 (line in Coconut source)
    else:  #22 (line in Coconut source)
        _coconut_union_variants = ('FillAfterFirst', 'FillAll')  #22 (line in Coconut source)
class FillAfterFirst(_coconut_union_FillScope, _coconut.collections.namedtuple("FillAfterFirst", ()), _coconut.union_variant):  #24 (line in Coconut source)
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

class FillAll(_coconut_union_FillScope, _coconut.collections.namedtuple("FillAll", ()), _coconut.union_variant):  #25 (line in Coconut source)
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



if TYPE_CHECKING:  #22 (line in Coconut source)
    FillScope = FillAfterFirst | FillAll  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    _coconut_union_FillScope.__union_variants__ = (FillAfterFirst, FillAll)  #22 (line in Coconut source)
    _coconut_union_FillScope.__union__ = _coconut_union_FillScope  #22 (line in Coconut source)
    FillScope = _coconut_union_FillScope  #22 (line in Coconut source)

@deriving(Read)  #28 (line in Coconut source)
class WrapSettings(_coconut.NamedTuple("WrapSettings", [("preserveIndentation", 'bool'), ("breakLongWords", 'bool'), ("fillStrategy", 'FillStrategy'), ("fillScope", 'FillScope')])):  #29 (line in Coconut source)
    """
    data WrapSettings = WrapSettings {preserveIndentation, breakLongWords :: Bool, fillStrategy :: FillStrategy,
        fillScope :: FillScope}
    """  #38 (line in Coconut source)


    #: defaultWrapSettings :: WrapSettings
    __slots__ = ()  #29 (line in Coconut source)
    _coconut_is_data = True  #29 (line in Coconut source)
    __match_args__ = ('preserveIndentation', 'breakLongWords', 'fillStrategy', 'fillScope')  #29 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #29 (line in Coconut source)
    def __eq__(self, other):  #29 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #29 (line in Coconut source)
    def __hash__(self):  #29 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #29 (line in Coconut source)
    if not TYPE_CHECKING:  #29 (line in Coconut source)
        preserveIndentation: bool  #29 (line in Coconut source)
        breakLongWords: bool  #29 (line in Coconut source)
        fillStrategy: FillStrategy  #29 (line in Coconut source)
        fillScope: FillScope  #29 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #29 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #29 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #29 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #29 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #29 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (preserveIndentation, breakLongWords, fillStrategy, fillScope,) = _coconut.data_field_getters(4)  #29 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #29 (line in Coconut source)
    def __new__(cls,  #29 (line in Coconut source)
        preserveIndentation: bool=False,  #30 (line in Coconut source)
        breakLongWords: bool=False,  #31 (line in Coconut source)
        fillStrategy: FillStrategy=NoFill(),  #32 (line in Coconut source)
        fillScope: FillScope=FillAfterFirst()):  #33 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (preserveIndentation, breakLongWords, fillStrategy, fillScope))  #29 (line in Coconut source)
    if not TYPE_CHECKING:  #29 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3]}  #29 (line in Coconut source)
        _field_defaults = {"preserveIndentation": __new__.__defaults__[0], "breakLongWords": __new__.__defaults__[1], "fillStrategy": __new__.__defaults__[2], "fillScope": __new__.__defaults__[3]}  #29 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('preserveIndentation', 'breakLongWords', 'fillStrategy', 'fillScope'))  #29 (line in Coconut source)

defaultWrapSettings = WrapSettings()  #42 (line in Coconut source)


if TYPE_CHECKING:  #45 (line in Coconut source)
    def _fill(strategy: FillStrategy) -> str:  #45 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #45 (line in Coconut source)
            if _coconut.isinstance(strategy, NoFill) or _coconut.isinstance(strategy, FillIndent) or _coconut.isinstance(strategy, FillPrefix):  #45 (line in Coconut source)
                pass  #45 (line in Coconut source)
            else:  #45 (line in Coconut source)
                _coconut.match_must_be_total(strategy)  #45 (line in Coconut source)
        if _coconut.isinstance(strategy, NoFill):  #47 (line in Coconut source)
            return ""  #47 (line in Coconut source)
        if _coconut.isinstance(strategy, FillIndent):  #48 (line in Coconut source)
            n = strategy.width  #48 (line in Coconut source)
            return " " * n  #48 (line in Coconut source)
        if _coconut.isinstance(strategy, FillPrefix):  #49 (line in Coconut source)
            prefix = strategy.prefix  #49 (line in Coconut source)
            return prefix  #49 (line in Coconut source)


        raise _coconut.NotImplementedError  #45 (line in Coconut source)
else:  #45 (line in Coconut source)
    @_coconut_match_params('1 strategy', {"strategy": 'FillStrategy', "return": 'str'})  #45 (line in Coconut source)
    def _fill(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #45 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #45 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #45 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #45 (line in Coconut source)
        if not _coconut_match_check_0:  #47 (line in Coconut source)
            if _coconut_match_args_len == 1:  #47 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #47 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, NoFill):  #47 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_match_temp_0, NoFill, 'NoFill', 0)  #47 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #47 (line in Coconut source)
                        if not _coconut_match_kwargs:  #47 (line in Coconut source)
                            _coconut_match_check_0 = True  #47 (line in Coconut source)
            if _coconut_match_check_0:  #47 (line in Coconut source)

                return ""  #47 (line in Coconut source)

        if not _coconut_match_check_0:  #48 (line in Coconut source)
            if _coconut_match_args_len == 1:  #48 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #48 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, FillIndent):  #48 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_match_temp_2, FillIndent, 'FillIndent', 1)  #48 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #48 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_3[0]  #48 (line in Coconut source)
                        if not _coconut_match_kwargs:  #48 (line in Coconut source)
                            _coconut_match_check_0 = True  #48 (line in Coconut source)
            if _coconut_match_check_0:  #48 (line in Coconut source)
                n = _coconut_match_set_name_n  #48 (line in Coconut source)

                return " " * n  #48 (line in Coconut source)

        if not _coconut_match_check_0:  #49 (line in Coconut source)
            if _coconut_match_args_len == 1:  #49 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #49 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, FillPrefix):  #49 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_data_fields(_coconut_match_temp_4, FillPrefix, 'FillPrefix', 1)  #49 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #49 (line in Coconut source)
                        _coconut_match_set_name_prefix = _coconut_match_temp_5[0]  #49 (line in Coconut source)
                        if not _coconut_match_kwargs:  #49 (line in Coconut source)
                            _coconut_match_check_0 = True  #49 (line in Coconut source)
            if _coconut_match_check_0:  #49 (line in Coconut source)
                prefix = _coconut_match_set_name_prefix  #49 (line in Coconut source)

                return prefix  #49 (line in Coconut source)



        if _coconut_match_check_0 is False:  #45 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _fill', _coconut_match_args, _coconut_match_kwargs)  #45 (line in Coconut source)




def wrapText(settings: WrapSettings, width: int, text: str) -> str:  #52 (line in Coconut source)
    """wrapText :: WrapSettings -> Int -> Text -> Text"""  #53 (line in Coconut source)
    return "\n".join(wrapTextToLines(settings, width, text))  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(wrapText)  #52 (line in Coconut source)


def wrapTextToLines(settings: WrapSettings, width: int, text: str) -> T.List[str]:  #57 (line in Coconut source)
    """wrapTextToLines :: WrapSettings -> Int -> Text -> [Text] -- each of its lines is wrapped by itself"""  #58 (line in Coconut source)
    return (  #59 (line in Coconut source)
        (list)(  #63 (line in Coconut source)
        (flatten)(  #62 (line in Coconut source)
        (map)(_coconut_partial(_wrap_line, settings, width),  #61 (line in Coconut source)
        _lines(text)))))  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(wrapTextToLines)  #57 (line in Coconut source)


def _lines(text: str) -> T.List[str]:  #67 (line in Coconut source)
    """Data.Text's lines: a line break at the end doesn't start another line."""  #68 (line in Coconut source)
    return text.split("\n")[:None if text and not text.endswith("\n") else -1]  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lines)  #67 (line in Coconut source)


def _wrap_line(settings: WrapSettings, width: int, line: str) -> T.List[str]:  #72 (line in Coconut source)
    words = line.lstrip()  #73 (line in Coconut source)
    indent = (  #74 (line in Coconut source)
        line[:len(line) - len(words)][:max(0, width - 1)]  #75 (line in Coconut source)
        if settings.preserveIndentation  #76 (line in Coconut source)
        else "")  #77 (line in Coconut source)
    fill = _fill(settings.fillStrategy)  #79 (line in Coconut source)
    first_fill = fill if settings.fillScope == FillAll() else ""  #80 (line in Coconut source)
    limits = [width - len(indent) - len(f) for f in (first_fill, fill)]  #81 (line in Coconut source)
    tokens = [  #82 (line in Coconut source)
        "".join(run)  #83 (line in Coconut source)
        for _,  #84 (line in Coconut source)
        run in groupby(words if settings.preserveIndentation else line, str.isspace)]  #85 (line in Coconut source)
    wrapped = _wrap(settings.breakLongWords, limits[0], limits[1], tokens, [])  #87 (line in Coconut source)
    return [  #88 (line in Coconut source)
        indent + (fill if n else first_fill) + text for n, text in enumerate(wrapped)]  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wrap_line)  #72 (line in Coconut source)


@_coconut_tco  #93 (line in Coconut source)
def _wrap(  #93 (line in Coconut source)
    break_words: bool,  #94 (line in Coconut source)
    limit: int,  #95 (line in Coconut source)
    rest_limit: int,  #96 (line in Coconut source)
    tokens: T.List[str],  #97 (line in Coconut source)
    done: T.List[str]  #98 (line in Coconut source)
    ) -> T.List[str]:  #99 (line in Coconut source)
    while True:  #93 (line in Coconut source)
        if not tokens or len(tokens) == 1 and tokens[0].isspace():  #100 (line in Coconut source)
            return done + ["",]  #101 (line in Coconut source)
        line, rest = _break(break_words, limit, tokens)  #102 (line in Coconut source)
        text = "".join(line).rstrip()  #103 (line in Coconut source)
        if rest:  #106 (line in Coconut source)
            try:  #105 (line in Coconut source)
                _coconut_tre_check_0 = _wrap is _coconut_recursive_func_0  #105 (line in Coconut source)
            except _coconut.NameError:  #105 (line in Coconut source)
                _coconut_tre_check_0 = False  #105 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #105 (line in Coconut source)
                (break_words, limit, rest_limit, tokens, done,) = (break_words, rest_limit, rest_limit, rest, done + [text,],)  #105 (line in Coconut source)
                continue  #105 (line in Coconut source)
            else:  #105 (line in Coconut source)
                return _coconut_tail_call_of(_wrap)(break_words, rest_limit, rest_limit, rest, done + [text,])  #105 (line in Coconut source)
        return done + [text,]  #106 (line in Coconut source)
        return None  #93 (line in Coconut source)


_coconut_recursive_func_0 = _wrap  #93 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wrap)  #93 (line in Coconut source)


def _break(  #111 (line in Coconut source)
    break_words: bool,  #112 (line in Coconut source)
    limit: int,  #113 (line in Coconut source)
    tokens: T.List[str]) -> (  #114 (line in Coconut source)
    _coconut.typing.Tuple[T.List[str], T.List[str]]):  #115 (line in Coconut source)
    """The tokens that fit on a line, and what goes on the next."""  #116 (line in Coconut source)
    widths = (  #117 (line in Coconut source)
        (list)(  #120 (line in Coconut source)
        (scan)(  #119 (line in Coconut source)
        _coconut.operator.add, [len(token) for token in tokens])))  #118 (line in Coconut source)
    fits = next((n for n, w in enumerate(widths) if w > limit), len(tokens))  #122 (line in Coconut source)
    line, rest = tokens[:fits], tokens[fits:]  #123 (line in Coconut source)
    used = widths[fits - 1] if fits else 0  #124 (line in Coconut source)
    if not rest or rest[0].isspace():  #125 (line in Coconut source)
        return line, rest[1:]  #126 (line in Coconut source)
    if used:  #127 (line in Coconut source)
        return line, rest  #128 (line in Coconut source)
    # (a word that's too long by itself)
    first, after = rest[0], rest[1:]  #130 (line in Coconut source)
    line_, rest_ = (  #131 (line in Coconut source)
        ([first[:limit],], [first[limit:], *after])  #132 (line in Coconut source)
        if break_words and limit > 0  #133 (line in Coconut source)
        else ([first,], after))  #134 (line in Coconut source)
    return line + line_, rest_[1:] if rest_ and rest_[0].isspace() else rest_  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_break)  #111 (line in Coconut source)


__all__ = [  #139 (line in Coconut source)
    "FillStrategy",  #140 (line in Coconut source)
    "FillScope",  #141 (line in Coconut source)
    "WrapSettings",  #142 (line in Coconut source)
    "defaultWrapSettings",  #143 (line in Coconut source)
    "wrapText",  #144 (line in Coconut source)
    "wrapTextToLines",  #145 (line in Coconut source)
    "NoFill",  #146 (line in Coconut source)
    "FillIndent",  #147 (line in Coconut source)
    "FillPrefix",  #148 (line in Coconut source)
    "FillAfterFirst",  #149 (line in Coconut source)
    "FillAll"]  #150 (line in Coconut source)
