#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x959f86e4

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/Clay/Stylesheet.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Clay.Stylesheet (from the clay package): styles, which are a monad, so that
they can be written in a do block, or joined with <>. Anything that takes
styles can also be given several of them:

    body(margin(px(0), px(0), px(0), px(0)), color(black))
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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

from prelude.base.classes import mconcat  #11 (line in Coconut source)
from prelude.base.classes import seqM  #11 (line in Coconut source)
from prelude.base.types import Unit  #12 (line in Coconut source)
from prelude.Clay.Common import browsers  #13 (line in Coconut source)
from prelude.Clay.Property import merge  #14 (line in Coconut source)
from prelude.Clay.Property import Number  #14 (line in Coconut source)
from prelude.Clay.Property import Prefix  #14 (line in Coconut source)
from prelude.Clay.Property import value  #14 (line in Coconut source)
from prelude.Clay.Property import Value  #14 (line in Coconut source)
from prelude.Clay.Selector import Refined  #15 (line in Coconut source)
from prelude.Clay.Selector import refinement  #15 (line in Coconut source)
from prelude.Clay.Selector import Refinement  #15 (line in Coconut source)
from prelude.Clay.Selector import Selected  #15 (line in Coconut source)
from prelude.Clay.Selector import selector  #15 (line in Coconut source)
from prelude.Clay.Selector import Selector  #15 (line in Coconut source)
from prelude.Control.Monad.Newtype import MonadNewtype  #23 (line in Coconut source)
from prelude.Control.Monad.Writer import execWriter  #24 (line in Coconut source)
from prelude.Control.Monad.Writer import tell  #24 (line in Coconut source)
from prelude.Control.Monad.Writer import Writer  #24 (line in Coconut source)


class MediaType(Value):  #27 (line in Coconut source)
    """
    newtype MediaType = MediaType Value
    """  #30 (line in Coconut source)


class _coconut_union_NotOrOnly(_coconut.union_base):  #33 (line in Coconut source)
    """
    data NotOrOnly = Not | Only
    """  #36 (line in Coconut source)
    __slots__ = ()  #33 (line in Coconut source)
    if TYPE_CHECKING:  #33 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Not], _coconut.typing.Type[Only]], ...]]'  #33 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_NotOrOnly]]'  #33 (line in Coconut source)
    else:  #33 (line in Coconut source)
        _coconut_union_variants = ('Not', 'Only')  #33 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_NotOrOnly = _coconut.class_named(_coconut_py_str('NotOrOnly'))(_coconut_union_NotOrOnly)  #33 (line in Coconut source)
class Not(_coconut_union_NotOrOnly, _coconut.collections.namedtuple("Not", ()), _coconut.union_variant):  #37 (line in Coconut source)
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

class Only(_coconut_union_NotOrOnly, _coconut.collections.namedtuple("Only", ()), _coconut.union_variant):  #38 (line in Coconut source)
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



if TYPE_CHECKING:  #33 (line in Coconut source)
    NotOrOnly: _coconut.typing.TypeAlias = Not | Only  #33 (line in Coconut source)
else:  #33 (line in Coconut source)
    _coconut_union_NotOrOnly.__union_variants__ = (Not, Only)  #33 (line in Coconut source)
    _coconut_union_NotOrOnly.__union__ = _coconut_union_NotOrOnly  #33 (line in Coconut source)
    NotOrOnly = _coconut_union_NotOrOnly  #33 (line in Coconut source)

class Feature(_coconut.NamedTuple("Feature", [("name", 'str'), ("val", '_coconut.typing.Optional[Value]')])):  #41 (line in Coconut source)
    """
    data Feature = Feature Text (Maybe Value)
    """  #44 (line in Coconut source)


    __slots__ = ()  #41 (line in Coconut source)
    _coconut_is_data = True  #41 (line in Coconut source)
    __match_args__ = ('name', 'val')  #41 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #41 (line in Coconut source)
    def __eq__(self, other):  #41 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #41 (line in Coconut source)
    def __hash__(self):  #41 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #41 (line in Coconut source)
    if not TYPE_CHECKING:  #41 (line in Coconut source)
        name: str  #41 (line in Coconut source)
        val: _coconut.typing.Optional[Value]  #41 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #41 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #41 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #41 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #41 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #41 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, val,) = _coconut.data_field_getters(2)  #41 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #41 (line in Coconut source)
    def __new__(cls, name: str, val: _coconut.typing.Optional[Value]=None):  #41 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (name, val))  #41 (line in Coconut source)
    if not TYPE_CHECKING:  #41 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #41 (line in Coconut source)
        _field_defaults = {"val": __new__.__defaults__[0]}  #41 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'val'))  #41 (line in Coconut source)

class MediaQuery(_coconut.NamedTuple("MediaQuery", [("notOrOnly", '_coconut.typing.Optional[NotOrOnly]'), ("mediaType", 'MediaType'), ("features", '_coconut.typing.Sequence[Feature]')])):  #47 (line in Coconut source)
    """
    data MediaQuery = MediaQuery (Maybe NotOrOnly) MediaType [Feature]
    """  #50 (line in Coconut source)


    __slots__ = ()  #47 (line in Coconut source)
    _coconut_is_data = True  #47 (line in Coconut source)
    __match_args__ = ('notOrOnly', 'mediaType', 'features')  #47 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #47 (line in Coconut source)
    def __eq__(self, other):  #47 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #47 (line in Coconut source)
    def __hash__(self):  #47 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #47 (line in Coconut source)
    if not TYPE_CHECKING:  #47 (line in Coconut source)
        notOrOnly: _coconut.typing.Optional[NotOrOnly]  #47 (line in Coconut source)
        mediaType: MediaType  #47 (line in Coconut source)
        features: _coconut.typing.Sequence[Feature]  #47 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #47 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #47 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #47 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #47 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #47 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (notOrOnly, mediaType, features,) = _coconut.data_field_getters(3)  #47 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #47 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('notOrOnly', 'mediaType', 'features'))  #47 (line in Coconut source)

class _coconut_union_Modifier(_coconut.union_base):  #53 (line in Coconut source)
    """
    data Modifier = Important | Comment CommentText
    """  #56 (line in Coconut source)
    __slots__ = ()  #53 (line in Coconut source)
    if TYPE_CHECKING:  #53 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Important], _coconut.typing.Type[Comment]], ...]]'  #53 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Modifier]]'  #53 (line in Coconut source)
    else:  #53 (line in Coconut source)
        _coconut_union_variants = ('Important', 'Comment')  #53 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Modifier = _coconut.class_named(_coconut_py_str('Modifier'))(_coconut_union_Modifier)  #53 (line in Coconut source)
class Important(_coconut_union_Modifier, _coconut.collections.namedtuple("Important", ()), _coconut.union_variant):  #57 (line in Coconut source)
    __slots__ = ()  #57 (line in Coconut source)
    _coconut_is_data = True  #57 (line in Coconut source)
    __match_args__ = ()  #57 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #57 (line in Coconut source)
    def __eq__(self, other):  #57 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #57 (line in Coconut source)
    def __hash__(self):  #57 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #57 (line in Coconut source)
    if not TYPE_CHECKING:  #57 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #57 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #57 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #57 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #57 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #57 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #57 (line in Coconut source)

class Comment(_coconut_union_Modifier, _coconut.NamedTuple("Comment", [("text", 'str')]), _coconut.union_variant):  #58 (line in Coconut source)
    __slots__ = ()  #58 (line in Coconut source)
    _coconut_is_data = True  #58 (line in Coconut source)
    __match_args__ = ('text',)  #58 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #58 (line in Coconut source)
    def __eq__(self, other):  #58 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #58 (line in Coconut source)
    def __hash__(self):  #58 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #58 (line in Coconut source)
    if not TYPE_CHECKING:  #58 (line in Coconut source)
        text: str  #58 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #58 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #58 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #58 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #58 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #58 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #58 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #58 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #58 (line in Coconut source)


if TYPE_CHECKING:  #53 (line in Coconut source)
    Modifier: _coconut.typing.TypeAlias = Important | Comment  #53 (line in Coconut source)
else:  #53 (line in Coconut source)
    _coconut_union_Modifier.__union_variants__ = (Important, Comment)  #53 (line in Coconut source)
    _coconut_union_Modifier.__union__ = _coconut_union_Modifier  #53 (line in Coconut source)
    Modifier = _coconut_union_Modifier  #53 (line in Coconut source)

class _coconut_union_App(_coconut.union_base):  #61 (line in Coconut source)
    """
    data App
    -- how a style that's inside of others is for something else than they are
    """  #65 (line in Coconut source)
    __slots__ = ()  #61 (line in Coconut source)
    if TYPE_CHECKING:  #61 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Self], _coconut.typing.Type[Root], _coconut.typing.Type[Pop], _coconut.typing.Type[Child], _coconut.typing.Type[Sub]], ...]]'  #61 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_App]]'  #61 (line in Coconut source)
    else:  #61 (line in Coconut source)
        _coconut_union_variants = ('Self', 'Root', 'Pop', 'Child', 'Sub')  #61 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_App = _coconut.class_named(_coconut_py_str('App'))(_coconut_union_App)  #61 (line in Coconut source)
class Self(_coconut_union_App, _coconut.NamedTuple("Self", [("refinement", 'Refinement')]), _coconut.union_variant):  #66 (line in Coconut source)
    __slots__ = ()  #66 (line in Coconut source)
    _coconut_is_data = True  #66 (line in Coconut source)
    __match_args__ = ('refinement',)  #66 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #66 (line in Coconut source)
    def __eq__(self, other):  #66 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #66 (line in Coconut source)
    def __hash__(self):  #66 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #66 (line in Coconut source)
    if not TYPE_CHECKING:  #66 (line in Coconut source)
        refinement: Refinement  #66 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #66 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #66 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #66 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #66 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #66 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (refinement,) = _coconut.data_field_getters(1)  #66 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #66 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('refinement',))  #66 (line in Coconut source)
class Root(_coconut_union_App, _coconut.NamedTuple("Root", [("selector", 'Selector')]), _coconut.union_variant):  #67 (line in Coconut source)
    __slots__ = ()  #67 (line in Coconut source)
    _coconut_is_data = True  #67 (line in Coconut source)
    __match_args__ = ('selector',)  #67 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #67 (line in Coconut source)
    def __eq__(self, other):  #67 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #67 (line in Coconut source)
    def __hash__(self):  #67 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #67 (line in Coconut source)
    if not TYPE_CHECKING:  #67 (line in Coconut source)
        selector: Selector  #67 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #67 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #67 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #67 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #67 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #67 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (selector,) = _coconut.data_field_getters(1)  #67 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #67 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('selector',))  #67 (line in Coconut source)
class Pop(_coconut_union_App, _coconut.NamedTuple("Pop", [("count", 'int')]), _coconut.union_variant):  #68 (line in Coconut source)
    __slots__ = ()  #68 (line in Coconut source)
    _coconut_is_data = True  #68 (line in Coconut source)
    __match_args__ = ('count',)  #68 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #68 (line in Coconut source)
    def __eq__(self, other):  #68 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #68 (line in Coconut source)
    def __hash__(self):  #68 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #68 (line in Coconut source)
    if not TYPE_CHECKING:  #68 (line in Coconut source)
        count: int  #68 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #68 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #68 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #68 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #68 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #68 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (count,) = _coconut.data_field_getters(1)  #68 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #68 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('count',))  #68 (line in Coconut source)
class Child(_coconut_union_App, _coconut.NamedTuple("Child", [("selector", 'Selector')]), _coconut.union_variant):  #69 (line in Coconut source)
    __slots__ = ()  #69 (line in Coconut source)
    _coconut_is_data = True  #69 (line in Coconut source)
    __match_args__ = ('selector',)  #69 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #69 (line in Coconut source)
    def __eq__(self, other):  #69 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #69 (line in Coconut source)
    def __hash__(self):  #69 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #69 (line in Coconut source)
    if not TYPE_CHECKING:  #69 (line in Coconut source)
        selector: Selector  #69 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #69 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #69 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #69 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #69 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #69 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (selector,) = _coconut.data_field_getters(1)  #69 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #69 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('selector',))  #69 (line in Coconut source)
class Sub(_coconut_union_App, _coconut.NamedTuple("Sub", [("selector", 'Selector')]), _coconut.union_variant):  #70 (line in Coconut source)
    __slots__ = ()  #70 (line in Coconut source)
    _coconut_is_data = True  #70 (line in Coconut source)
    __match_args__ = ('selector',)  #70 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #70 (line in Coconut source)
    def __eq__(self, other):  #70 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #70 (line in Coconut source)
    def __hash__(self):  #70 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #70 (line in Coconut source)
    if not TYPE_CHECKING:  #70 (line in Coconut source)
        selector: Selector  #70 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #70 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #70 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #70 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #70 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #70 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (selector,) = _coconut.data_field_getters(1)  #70 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #70 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('selector',))  #70 (line in Coconut source)


if TYPE_CHECKING:  #61 (line in Coconut source)
    App: _coconut.typing.TypeAlias = Self | Root | Pop | Child | Sub  #61 (line in Coconut source)
else:  #61 (line in Coconut source)
    _coconut_union_App.__union_variants__ = (Self, Root, Pop, Child, Sub)  #61 (line in Coconut source)
    _coconut_union_App.__union__ = _coconut_union_App  #61 (line in Coconut source)
    App = _coconut_union_App  #61 (line in Coconut source)

class Keyframes(_coconut.NamedTuple("Keyframes", [("name", 'str'), ("frames", 'T.Tuple[(_coconut.typing.Tuple[Number, T.Tuple[Rule, ...]]), ...]')])):  #73 (line in Coconut source)
    """
    data Keyframes = Keyframes Text [(Number, [Rule])]
    """  #76 (line in Coconut source)


    __slots__ = ()  #73 (line in Coconut source)
    _coconut_is_data = True  #73 (line in Coconut source)
    __match_args__ = ('name', 'frames')  #73 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #73 (line in Coconut source)
    def __eq__(self, other):  #73 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #73 (line in Coconut source)
    def __hash__(self):  #73 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #73 (line in Coconut source)
    if not TYPE_CHECKING:  #73 (line in Coconut source)
        name: str  #73 (line in Coconut source)
        frames: T.Tuple[(_coconut.typing.Tuple[Number, T.Tuple[Rule, ...]]), ...]  #73 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #73 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #73 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #73 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #73 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #73 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, frames,) = _coconut.data_field_getters(2)  #73 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #73 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'frames'))  #73 (line in Coconut source)

class _coconut_union_Rule(_coconut.union_base):  #79 (line in Coconut source)
    """
    data Rule
    """  #82 (line in Coconut source)
    __slots__ = ()  #79 (line in Coconut source)
    if TYPE_CHECKING:  #79 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Property], _coconut.typing.Type[Nested], _coconut.typing.Type[Query], _coconut.typing.Type[Face], _coconut.typing.Type[Keyframe], _coconut.typing.Type[Import]], ...]]'  #79 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Rule]]'  #79 (line in Coconut source)
    else:  #79 (line in Coconut source)
        _coconut_union_variants = ('Property', 'Nested', 'Query', 'Face', 'Keyframe', 'Import')  #79 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Rule = _coconut.class_named(_coconut_py_str('Rule'))(_coconut_union_Rule)  #79 (line in Coconut source)
class Property(_coconut_union_Rule, _coconut.NamedTuple("Property", [("modifiers", 'T.Tuple[Modifier, ...]'), ("key", 'Prefix'), ("val", 'Value')]), _coconut.union_variant):  #83 (line in Coconut source)
    __slots__ = ()  #83 (line in Coconut source)
    _coconut_is_data = True  #83 (line in Coconut source)
    __match_args__ = ('modifiers', 'key', 'val')  #83 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #83 (line in Coconut source)
    def __eq__(self, other):  #83 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #83 (line in Coconut source)
    def __hash__(self):  #83 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #83 (line in Coconut source)
    if not TYPE_CHECKING:  #83 (line in Coconut source)
        modifiers: T.Tuple[Modifier, ...]  #83 (line in Coconut source)
        key: Prefix  #83 (line in Coconut source)
        val: Value  #83 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #83 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #83 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #83 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #83 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #83 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (modifiers, key, val,) = _coconut.data_field_getters(3)  #83 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #83 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('modifiers', 'key', 'val'))  #83 (line in Coconut source)
class Nested(_coconut_union_Rule, _coconut.NamedTuple("Nested", [("app", 'App'), ("rules", 'T.Tuple[Rule, ...]')]), _coconut.union_variant):  #84 (line in Coconut source)
    __slots__ = ()  #84 (line in Coconut source)
    _coconut_is_data = True  #84 (line in Coconut source)
    __match_args__ = ('app', 'rules')  #84 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #84 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #84 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #84 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #84 (line in Coconut source)
    def __eq__(self, other):  #84 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #84 (line in Coconut source)
    def __hash__(self):  #84 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #84 (line in Coconut source)
    if not TYPE_CHECKING:  #84 (line in Coconut source)
        app: App  #84 (line in Coconut source)
        rules: T.Tuple[Rule, ...]  #84 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #84 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #84 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #84 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #84 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #84 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (app, rules,) = _coconut.data_field_getters(2)  #84 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #84 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('app', 'rules'))  #84 (line in Coconut source)
class Query(_coconut_union_Rule, _coconut.NamedTuple("Query", [("query", 'MediaQuery'), ("rules", 'T.Tuple[Rule, ...]')]), _coconut.union_variant):  #85 (line in Coconut source)
    __slots__ = ()  #85 (line in Coconut source)
    _coconut_is_data = True  #85 (line in Coconut source)
    __match_args__ = ('query', 'rules')  #85 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #85 (line in Coconut source)
    def __eq__(self, other):  #85 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #85 (line in Coconut source)
    def __hash__(self):  #85 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #85 (line in Coconut source)
    if not TYPE_CHECKING:  #85 (line in Coconut source)
        query: MediaQuery  #85 (line in Coconut source)
        rules: T.Tuple[Rule, ...]  #85 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #85 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #85 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #85 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #85 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #85 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (query, rules,) = _coconut.data_field_getters(2)  #85 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #85 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('query', 'rules'))  #85 (line in Coconut source)
class Face(_coconut_union_Rule, _coconut.NamedTuple("Face", [("rules", 'T.Tuple[Rule, ...]')]), _coconut.union_variant):  #86 (line in Coconut source)
    __slots__ = ()  #86 (line in Coconut source)
    _coconut_is_data = True  #86 (line in Coconut source)
    __match_args__ = ('rules',)  #86 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #86 (line in Coconut source)
    def __eq__(self, other):  #86 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #86 (line in Coconut source)
    def __hash__(self):  #86 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #86 (line in Coconut source)
    if not TYPE_CHECKING:  #86 (line in Coconut source)
        rules: T.Tuple[Rule, ...]  #86 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #86 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #86 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #86 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #86 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #86 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rules,) = _coconut.data_field_getters(1)  #86 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #86 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('rules',))  #86 (line in Coconut source)
class Keyframe(_coconut_union_Rule, _coconut.NamedTuple("Keyframe", [("keyframes", 'Keyframes')]), _coconut.union_variant):  #87 (line in Coconut source)
    __slots__ = ()  #87 (line in Coconut source)
    _coconut_is_data = True  #87 (line in Coconut source)
    __match_args__ = ('keyframes',)  #87 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #87 (line in Coconut source)
    def __eq__(self, other):  #87 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #87 (line in Coconut source)
    def __hash__(self):  #87 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #87 (line in Coconut source)
    if not TYPE_CHECKING:  #87 (line in Coconut source)
        keyframes: Keyframes  #87 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #87 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #87 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #87 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #87 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #87 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (keyframes,) = _coconut.data_field_getters(1)  #87 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #87 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('keyframes',))  #87 (line in Coconut source)
class Import(_coconut_union_Rule, _coconut.NamedTuple("Import", [("url", 'str')]), _coconut.union_variant):  #88 (line in Coconut source)
    __slots__ = ()  #88 (line in Coconut source)
    _coconut_is_data = True  #88 (line in Coconut source)
    __match_args__ = ('url',)  #88 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #88 (line in Coconut source)
    def __eq__(self, other):  #88 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #88 (line in Coconut source)
    def __hash__(self):  #88 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #88 (line in Coconut source)
    if not TYPE_CHECKING:  #88 (line in Coconut source)
        url: str  #88 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #88 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #88 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #88 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #88 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #88 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (url,) = _coconut.data_field_getters(1)  #88 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #88 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('url',))  #88 (line in Coconut source)


if TYPE_CHECKING:  #79 (line in Coconut source)
    Rule: _coconut.typing.TypeAlias = Property | Nested | Query | Face | Keyframe | Import  #79 (line in Coconut source)
else:  #79 (line in Coconut source)
    _coconut_union_Rule.__union_variants__ = (Property, Nested, Query, Face, Keyframe, Import)  #79 (line in Coconut source)
    _coconut_union_Rule.__union__ = _coconut_union_Rule  #79 (line in Coconut source)
    Rule = _coconut_union_Rule  #79 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #91 (line in Coconut source)
if TYPE_CHECKING:  #91 (line in Coconut source)
    class _coconut_data_fields_StyleM(_coconut.typing.Tuple['Writer[_coconut.typing.Sequence[Rule], _coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #91 (line in Coconut source)
        __match_args__ = ('unS',)  #91 (line in Coconut source)
        def __new__(cls, unS: 'Writer[_coconut.typing.Sequence[Rule], _coconut_typevar_A_0]'):  #91 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #91 (line in Coconut source)
        @_coconut.property  #91 (line in Coconut source)
        def unS(self) -> 'Writer[_coconut.typing.Sequence[Rule], _coconut_typevar_A_0]':  #91 (line in Coconut source)
            raise _coconut.NotImplementedError()  #91 (line in Coconut source)
else:  #91 (line in Coconut source)
    class _coconut_data_fields_StyleM(_coconut.NamedTuple("StyleM", [("unS", 'Writer[_coconut.typing.Sequence[Rule], _coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #91 (line in Coconut source)
        __slots__ = ()  #91 (line in Coconut source)
class StyleM(_coconut_data_fields_StyleM[_coconut_typevar_A_0], MonadNewtype[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #91 (line in Coconut source)
    """
    newtype StyleM a = S (Writer [Rule] a)
    """  #94 (line in Coconut source)

    __slots__ = ()  #91 (line in Coconut source)
    _coconut_is_data = True  #91 (line in Coconut source)
    __match_args__ = ('unS',)  #91 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #91 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #91 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #91 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #91 (line in Coconut source)
    def __eq__(self, other):  #91 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #91 (line in Coconut source)
    def __hash__(self):  #91 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #91 (line in Coconut source)
    if not TYPE_CHECKING:  #91 (line in Coconut source)
        unS: Writer[_coconut.typing.Sequence[Rule], _coconut_typevar_A_0]  #91 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #91 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #91 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #91 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #91 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #91 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #91 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unS,) = _coconut.data_field_getters(1)  #91 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #91 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #91 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #91 (line in Coconut source)
        __iter_getitem__ = None  #91 (line in Coconut source)

    @classmethod  #96 (line in Coconut source)
    @_coconut_tco  #97 (line in Coconut source)
    def __mempty__(cls) -> T.Any:  #97 (line in Coconut source)
        return _coconut_tail_call_of(cls.__pure__)(())  #97 (line in Coconut source)


    @_coconut_tco  #99 (line in Coconut source)
    def __mappend__(self, other: Css) -> Css:  #99 (line in Coconut source)
        return _coconut_tail_call_of((seqM))(self, other)  #99 (line in Coconut source)


    #: type Css = StyleM ()

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unS',))  #99 (line in Coconut source)

if TYPE_CHECKING:  #103 (line in Coconut source)
    Css = _coconut.TypeAliasType("Css", 'StyleM[Unit]')  # type: _coconut.typing.TypeAlias  #103 (line in Coconut source)
else:  #103 (line in Coconut source)
    Css = _coconut_type_alias('Css', 'StyleM[Unit]', _coconut.globals())  #103 (line in Coconut source)



@_coconut_tco  #106 (line in Coconut source)
def runS(css: T.Any) -> T.Tuple[Rule, ...]:  #106 (line in Coconut source)
    """
    runS :: Css -> [Rule]
    """  #109 (line in Coconut source)
    return _coconut_tail_call_of(((lambda rules: tuple(rules) if rules else ())))(execWriter(StyleM.resolve(css).unS))  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runS)  #106 (line in Coconut source)


@_coconut_tco  #113 (line in Coconut source)
def rule(r: Rule) -> Css:  #113 (line in Coconut source)
    """
    rule :: Rule -> Css
    """  #116 (line in Coconut source)
    return _coconut_tail_call_of(StyleM.over)(tell([r,]))  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rule)  #113 (line in Coconut source)


def _rules(css: _coconut.typing.Iterable[T.Any]) -> T.Tuple[Rule, ...]:  #120 (line in Coconut source)
    return (*flatten(map(runS, css)),)  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rules)  #120 (line in Coconut source)


@_coconut_tco  #123 (line in Coconut source)
def nested(app: App, css: _coconut.typing.Iterable[T.Any]) -> Css:  #123 (line in Coconut source)
    """Some styles inside of others."""  #124 (line in Coconut source)
    return _coconut_tail_call_of(rule)(Nested(app, _rules(css)))  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nested)  #123 (line in Coconut source)


@_coconut_tco  #128 (line in Coconut source)
def key(name: Prefix, *values: T.Any) -> Css:  #128 (line in Coconut source)
    """
    key, prefixed :: Val a => Key a -> a -> Css
    (-:) :: Key Text -> Text -> Css
    -- a property. If it's given more than one value, there are spaces between them (Haskell's
    --  key k (a ! b)). A property that clay doesn't know is key("name", "value")
    """  #134 (line in Coconut source)
    return _coconut_tail_call_of(rule)(Property((), name, value(values[0] if len(values) == 1 else values)))  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(key)  #128 (line in Coconut source)


@_coconut_tco  #138 (line in Coconut source)
def _prefixed(name: str, *values: T.Any) -> Css:  #138 (line in Coconut source)
    return _coconut_tail_call_of(key)(merge(browsers, name), *values)  #138 (line in Coconut source)


# Styles inside of others:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_prefixed)  #138 (line in Coconut source)


@_coconut_tco  #144 (line in Coconut source)
def root(s: Selected, *css: T.Any) -> Css:  #144 (line in Coconut source)
    """
    root :: Selector -> Css -> Css
    -- css, where what's outside is inside of s: root("html.dark", color(white))
    """  #148 (line in Coconut source)
    return _coconut_tail_call_of(nested)(Root(selector(s)), css)  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(root)  #144 (line in Coconut source)


@_coconut_tco  #152 (line in Coconut source)
def pop(n: int, *css: T.Any) -> Css:  #152 (line in Coconut source)
    """
    pop :: Int -> Css -> Css
    -- css, for what's n - 1 selectors further out than here
    """  #156 (line in Coconut source)
    return _coconut_tail_call_of(nested)(Pop(n), css)  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pop)  #152 (line in Coconut source)


@_coconut_tco  #160 (line in Coconut source)
def children(s: Selected, *css: T.Any) -> Css:  #160 (line in Coconut source)
    """
    (<?) :: Selector -> Css -> Css
    -- css, for what's directly inside of what's outside
    """  #164 (line in Coconut source)
    return _coconut_tail_call_of(nested)(Child(selector(s)), css)  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(children)  #160 (line in Coconut source)


@_coconut_tco  #168 (line in Coconut source)
def itself(more: Refined, *css: T.Any) -> Css:  #168 (line in Coconut source)
    """
    (&) :: Refinement -> Css -> Css
    -- css, for what's outside if it's refined (which more(css) is too): itself(".active", color(red))
    """  #172 (line in Coconut source)
    return _coconut_tail_call_of(nested)(Self(refinement(more)), css)  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(itself)  #168 (line in Coconut source)


@_coconut_tco  #176 (line in Coconut source)
def _query(which: _coconut.typing.Optional[NotOrOnly], tp: MediaType, features: _coconut.typing.Sequence[Feature], css: _coconut.typing.Iterable[T.Any]) -> Css:  #176 (line in Coconut source)
    return _coconut_tail_call_of(rule)(Query(MediaQuery(which, tp, tuple(features)), _rules(css)))  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_query)  #176 (line in Coconut source)


@_coconut_tco  #180 (line in Coconut source)
def query(tp: MediaType, features: _coconut.typing.Sequence[Feature], *css: T.Any) -> Css:  #180 (line in Coconut source)
    """
    query :: MediaType -> [Feature] -> Css -> Css
    -- css for some media: query(Media.screen, [Media.minWidth(px(600))], css)
    """  #184 (line in Coconut source)
    return _coconut_tail_call_of(_query)(None, tp, features, css)  #185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(query)  #180 (line in Coconut source)


@_coconut_tco  #188 (line in Coconut source)
def queryNot(tp: MediaType, features: _coconut.typing.Sequence[Feature], *css: T.Any) -> Css:  #188 (line in Coconut source)
    """
    queryNot :: MediaType -> [Feature] -> Css -> Css
    """  #191 (line in Coconut source)
    return _coconut_tail_call_of(_query)(Not(), tp, features, css)  #192 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(queryNot)  #188 (line in Coconut source)


@_coconut_tco  #195 (line in Coconut source)
def queryOnly(tp: MediaType, features: _coconut.typing.Sequence[Feature], *css: T.Any) -> Css:  #195 (line in Coconut source)
    """
    queryOnly :: MediaType -> [Feature] -> Css -> Css
    """  #198 (line in Coconut source)
    return _coconut_tail_call_of(_query)(Only(), tp, features, css)  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(queryOnly)  #195 (line in Coconut source)


@_coconut_tco  #202 (line in Coconut source)
def keyframes(name: str, frames: _coconut.typing.Iterable[(_coconut.typing.Tuple[Number, T.Any])]) -> Css:  #202 (line in Coconut source)
    """
    keyframes :: Text -> [(Number, Css)] -> Css
    -- an animation, from percentages and what the style is then
    """  #206 (line in Coconut source)
    return _coconut_tail_call_of(rule)(Keyframe(Keyframes(name, tuple(((n, runS(css)) for n, css in frames)))))  #207 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(keyframes)  #202 (line in Coconut source)


@_coconut_tco  #210 (line in Coconut source)
def keyframesFromTo(name: str, start: T.Any, end: T.Any) -> Css:  #210 (line in Coconut source)
    """
    keyframesFromTo :: Text -> Css -> Css -> Css
    """  #213 (line in Coconut source)
    return _coconut_tail_call_of(keyframes)(name, [(0, start), (100, end)])  #214 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(keyframesFromTo)  #210 (line in Coconut source)


@_coconut_tco  #217 (line in Coconut source)
def fontFace(*css: T.Any) -> Css:  #217 (line in Coconut source)
    """
    fontFace :: Css -> Css
    """  #220 (line in Coconut source)
    return _coconut_tail_call_of(rule)(Face(_rules(css)))  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fontFace)  #217 (line in Coconut source)


@_coconut_tco  #224 (line in Coconut source)
def importUrl(url: str) -> Css:  #224 (line in Coconut source)
    """
    importUrl :: Text -> Css
    """  #227 (line in Coconut source)
    return _coconut_tail_call_of(rule)(Import(url))  #228 (line in Coconut source)


# Changing properties:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(importUrl)  #224 (line in Coconut source)


@_coconut_tco  #234 (line in Coconut source)
def _each_rule(func: _coconut.typing.Callable[[Rule], Rule], css: _coconut.typing.Iterable[T.Any]) -> Css:  #234 (line in Coconut source)
    return _coconut_tail_call_of(mconcat)([StyleM.__mempty__(), *map(_coconut_base_compose(func, (rule, 0, False)), _rules(css))])  #235 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_each_rule)  #234 (line in Coconut source)


@_coconut_tco  #238 (line in Coconut source)
def important(*css: T.Any) -> Css:  #238 (line in Coconut source)
    """
    important :: Css -> Css
    -- with !important after each property (but not in what's nested)
    """  #242 (line in Coconut source)
    return _coconut_tail_call_of(_each_rule)(addImportant, css)  #243 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(important)  #238 (line in Coconut source)


if TYPE_CHECKING:  #246 (line in Coconut source)
    def addImportant(r: Rule) -> Rule:  #246 (line in Coconut source)
        """
    addImportant :: Rule -> Rule
    """  #246 (line in Coconut source)

        if _coconut.isinstance(r, Property):  #253 (line in Coconut source)
            ms = r.modifiers  #253 (line in Coconut source)
            k = r.key  #253 (line in Coconut source)
            v = r.val  #253 (line in Coconut source)
            if Important() not in ms:  #253 (line in Coconut source)
                return Property((Important(), *ms), k, v)  #254 (line in Coconut source)
        return r  #255 (line in Coconut source)


else:  #246 (line in Coconut source)
    @_coconut_match_params('0 r', {"r": 'Rule', "return": 'Rule'})  #246 (line in Coconut source)
    def addImportant(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #246 (line in Coconut source)
        """
    addImportant :: Rule -> Rule
    """  #246 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #246 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #246 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #246 (line in Coconut source)
        if not _coconut_match_check_0:  #251 (line in Coconut source)
            if _coconut_match_args_len == 1:  #251 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #251 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Property):  #251 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is Property and _coconut.len(_coconut_match_temp_0) == 3 else _coconut_match_data_fields(_coconut_match_temp_0, Property, 'Property', 3)  #251 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #251 (line in Coconut source)
                        _coconut_match_set_name_ms = _coconut_match_temp_1[0]  #251 (line in Coconut source)
                        _coconut_match_set_name_k = _coconut_match_temp_1[1]  #251 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_1[2]  #251 (line in Coconut source)
                        if not _coconut_match_kwargs:  #251 (line in Coconut source)
                            _coconut_match_check_0 = True  #251 (line in Coconut source)
            if _coconut_match_check_0:  #251 (line in Coconut source)
                ms = _coconut_match_set_name_ms  #251 (line in Coconut source)
                k = _coconut_match_set_name_k  #251 (line in Coconut source)
                v = _coconut_match_set_name_v  #251 (line in Coconut source)
                if Important() not in ms:  #253 (line in Coconut source)

                    return Property((Important(), *ms), k, v)  #254 (line in Coconut source)
                else:  #253 (line in Coconut source)
                    _coconut_match_check_0 = False  #251 (line in Coconut source)

        if not _coconut_match_check_0:  #255 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("r" in _coconut_match_kwargs)):  #255 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("r")  #255 (line in Coconut source)
                _coconut_match_set_name_r = _coconut_match_temp_2  #255 (line in Coconut source)
                if not _coconut_match_kwargs:  #255 (line in Coconut source)
                    _coconut_match_check_0 = True  #255 (line in Coconut source)
            if _coconut_match_check_0:  #255 (line in Coconut source)
                r = _coconut_match_set_name_r  #255 (line in Coconut source)

                return r  #255 (line in Coconut source)



        if _coconut_match_check_0 is False:  #246 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def addImportant', _coconut_match_args, _coconut_match_kwargs)  #246 (line in Coconut source)




__all__ = [  #258 (line in Coconut source)
    "MediaType",  #259 (line in Coconut source)
    "NotOrOnly",  #260 (line in Coconut source)
    "Not",  #261 (line in Coconut source)
    "Only",  #262 (line in Coconut source)
    "Feature",  #263 (line in Coconut source)
    "MediaQuery",  #264 (line in Coconut source)
    "Modifier",  #265 (line in Coconut source)
    "Important",  #266 (line in Coconut source)
    "Comment",  #267 (line in Coconut source)
    "App",  #268 (line in Coconut source)
    "Self",  #269 (line in Coconut source)
    "Root",  #270 (line in Coconut source)
    "Pop",  #271 (line in Coconut source)
    "Child",  #272 (line in Coconut source)
    "Sub",  #273 (line in Coconut source)
    "Keyframes",  #274 (line in Coconut source)
    "Rule",  #275 (line in Coconut source)
    "Property",  #276 (line in Coconut source)
    "Nested",  #277 (line in Coconut source)
    "Query",  #278 (line in Coconut source)
    "Face",  #279 (line in Coconut source)
    "Keyframe",  #280 (line in Coconut source)
    "Import",  #281 (line in Coconut source)
    "StyleM",  #282 (line in Coconut source)
    "Css",  #283 (line in Coconut source)
    "runS",  #284 (line in Coconut source)
    "rule",  #285 (line in Coconut source)
    "nested",  #286 (line in Coconut source)
    "key",  #287 (line in Coconut source)
    "root",  #288 (line in Coconut source)
    "pop",  #289 (line in Coconut source)
    "children",  #290 (line in Coconut source)
    "itself",  #291 (line in Coconut source)
    "query",  #292 (line in Coconut source)
    "queryNot",  #293 (line in Coconut source)
    "queryOnly",  #294 (line in Coconut source)
    "keyframes",  #295 (line in Coconut source)
    "keyframesFromTo",  #296 (line in Coconut source)
    "fontFace",  #297 (line in Coconut source)
    "importUrl",  #298 (line in Coconut source)
    "important",  #299 (line in Coconut source)
    "addImportant"]  #300 (line in Coconut source)
