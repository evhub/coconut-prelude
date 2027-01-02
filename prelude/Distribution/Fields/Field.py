#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x33de5ed5

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Distribution/Fields/Field.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Distribution.Fields.Field: what files such as .cabal ones are made of: fields,
which hold lines of text, and sections, which hold fields.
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

from prelude.Distribution.Pretty import showTokenStr  #8 (line in Coconut source)
from prelude.base.deriving import Foldable  #9 (line in Coconut source)
from prelude.base.deriving import Functor  #9 (line in Coconut source)
from prelude.base.deriving import Traversable  #9 (line in Coconut source)
from prelude.base.deriving import deriving  #9 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #13 (line in Coconut source)
if TYPE_CHECKING:  #13 (line in Coconut source)
    class _coconut_data_fields_Name(_coconut.typing.Tuple['_coconut_typevar_A_0', 'str'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #13 (line in Coconut source)
        __match_args__ = ('ann', 'name')  #13 (line in Coconut source)
        def __new__(cls, ann: '_coconut_typevar_A_0', name: 'str'):  #13 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #13 (line in Coconut source)
        @_coconut.property  #13 (line in Coconut source)
        def ann(self) -> '_coconut_typevar_A_0':  #13 (line in Coconut source)
            raise _coconut.NotImplementedError()  #13 (line in Coconut source)
        @_coconut.property  #13 (line in Coconut source)
        def name(self) -> 'str':  #13 (line in Coconut source)
            raise _coconut.NotImplementedError()  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    class _coconut_data_fields_Name(_coconut.NamedTuple("Name", [("ann", '_coconut_typevar_A_0'), ("name", 'str')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #13 (line in Coconut source)
        __slots__ = ()  #13 (line in Coconut source)
@deriving(Functor, Foldable, Traversable)  #12 (line in Coconut source)
class Name(_coconut_data_fields_Name[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #13 (line in Coconut source)
    """
    data Name ann = Name ann FieldName
        deriving (Eq, Show, Functor, Foldable, Traversable)
    """  #17 (line in Coconut source)


    __slots__ = ()  #13 (line in Coconut source)
    _coconut_is_data = True  #13 (line in Coconut source)
    __match_args__ = ('ann', 'name')  #13 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #13 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #13 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #13 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #13 (line in Coconut source)
    def __eq__(self, other):  #13 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #13 (line in Coconut source)
    def __hash__(self):  #13 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #13 (line in Coconut source)
    if not TYPE_CHECKING:  #13 (line in Coconut source)
        ann: _coconut_typevar_A_0  #13 (line in Coconut source)
        name: str  #13 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #13 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #13 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #13 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #13 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #13 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #13 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ann, name,) = _coconut.data_field_getters(2)  #13 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #13 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ann', 'name'))  #13 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #20 (line in Coconut source)

@_coconut_tco  #24 (line in Coconut source)
def mkName(ann: _coconut_typevar_A_1, name: str) -> Name[_coconut_typevar_A_1]:  #20 (line in Coconut source)
    """
    mkName :: ann -> FieldName -> Name ann
    -- in lower case
    """  #24 (line in Coconut source)
    return _coconut_tail_call_of(Name)(ann, name.lower())  #25 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkName)  #20 (line in Coconut source)


def getName(name: Name[T.Any]) -> str:  #28 (line in Coconut source)
    """
    getName :: Name ann -> FieldName
    """  #31 (line in Coconut source)
    return name.name  #32 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getName)  #28 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #35 (line in Coconut source)

def nameAnn(name: Name[_coconut_typevar_A_2]) -> _coconut_typevar_A_2:  #35 (line in Coconut source)
    """
    nameAnn :: Name ann -> ann
    """  #38 (line in Coconut source)
    return name.ann  #39 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nameAnn)  #35 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #43 (line in Coconut source)
if TYPE_CHECKING:  #43 (line in Coconut source)
    class _coconut_data_fields_FieldLine(_coconut.typing.Tuple['_coconut_typevar_A_3', 'str'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_3]):  #43 (line in Coconut source)
        __match_args__ = ('ann', 'line')  #43 (line in Coconut source)
        def __new__(cls, ann: '_coconut_typevar_A_3', line: 'str'):  #43 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #43 (line in Coconut source)
        @_coconut.property  #43 (line in Coconut source)
        def ann(self) -> '_coconut_typevar_A_3':  #43 (line in Coconut source)
            raise _coconut.NotImplementedError()  #43 (line in Coconut source)
        @_coconut.property  #43 (line in Coconut source)
        def line(self) -> 'str':  #43 (line in Coconut source)
            raise _coconut.NotImplementedError()  #43 (line in Coconut source)
else:  #43 (line in Coconut source)
    class _coconut_data_fields_FieldLine(_coconut.NamedTuple("FieldLine", [("ann", '_coconut_typevar_A_3'), ("line", 'str')]), _coconut.typing.Generic[_coconut_typevar_A_3]):  #43 (line in Coconut source)
        __slots__ = ()  #43 (line in Coconut source)
@deriving(Functor, Foldable, Traversable)  #42 (line in Coconut source)
class FieldLine(_coconut_data_fields_FieldLine[_coconut_typevar_A_3], _coconut.typing.Generic[_coconut_typevar_A_3]):  #43 (line in Coconut source)
    """
    data FieldLine ann = FieldLine ann ByteString
        deriving (Eq, Show, Functor, Foldable, Traversable)
    """  #47 (line in Coconut source)


    __slots__ = ()  #43 (line in Coconut source)
    _coconut_is_data = True  #43 (line in Coconut source)
    __match_args__ = ('ann', 'line')  #43 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #43 (line in Coconut source)
    def __eq__(self, other):  #43 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #43 (line in Coconut source)
    def __hash__(self):  #43 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #43 (line in Coconut source)
    if not TYPE_CHECKING:  #43 (line in Coconut source)
        ann: _coconut_typevar_A_3  #43 (line in Coconut source)
        line: str  #43 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #43 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #43 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #43 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #43 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #43 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #43 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ann, line,) = _coconut.data_field_getters(2)  #43 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #43 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ann', 'line'))  #43 (line in Coconut source)

_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #50 (line in Coconut source)

def fieldLineAnn(line: FieldLine[_coconut_typevar_A_4]) -> _coconut_typevar_A_4:  #50 (line in Coconut source)
    """
    fieldLineAnn :: FieldLine ann -> ann
    """  #53 (line in Coconut source)
    return line.ann  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fieldLineAnn)  #50 (line in Coconut source)


def fieldLineBS(line: FieldLine[T.Any]) -> str:  #57 (line in Coconut source)
    """
    fieldLineBS :: FieldLine ann -> ByteString
    """  #60 (line in Coconut source)
    return line.line  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fieldLineBS)  #57 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #65 (line in Coconut source)
@deriving(Functor, Foldable, Traversable)  #64 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('SectionArg'))  #65 (line in Coconut source)
class _coconut_union_SectionArg(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_5]):  #65 (line in Coconut source)
    """
    data SectionArg ann = SecArgName ann ByteString | SecArgStr ann ByteString
        | SecArgOther ann ByteString
        deriving (Eq, Show, Functor, Foldable, Traversable)
    -- a word or a number, something in quotes, or an operator
    """  #71 (line in Coconut source)

    __slots__ = ()  #65 (line in Coconut source)
    if TYPE_CHECKING:  #65 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_SectionArg[_coconut.typing.Any]], ...]]'  #65 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_SectionArg[_coconut.typing.Any]]]'  #65 (line in Coconut source)
    else:  #65 (line in Coconut source)
        _coconut_union_variants = ('SecArgName', 'SecArgStr', 'SecArgOther')  #65 (line in Coconut source)
if TYPE_CHECKING:  #73 (line in Coconut source)
    class _coconut_data_fields_SecArgName(_coconut.typing.Tuple['_coconut_typevar_A_5', 'str'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_5]):  #73 (line in Coconut source)
        __match_args__ = ('ann', 'arg')  #73 (line in Coconut source)
        def __new__(cls, ann: '_coconut_typevar_A_5', arg: 'str'):  #73 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #73 (line in Coconut source)
        @_coconut.property  #73 (line in Coconut source)
        def ann(self) -> '_coconut_typevar_A_5':  #73 (line in Coconut source)
            raise _coconut.NotImplementedError()  #73 (line in Coconut source)
        @_coconut.property  #73 (line in Coconut source)
        def arg(self) -> 'str':  #73 (line in Coconut source)
            raise _coconut.NotImplementedError()  #73 (line in Coconut source)
else:  #73 (line in Coconut source)
    class _coconut_data_fields_SecArgName(_coconut.NamedTuple("SecArgName", [("ann", '_coconut_typevar_A_5'), ("arg", 'str')]), _coconut.typing.Generic[_coconut_typevar_A_5]):  #73 (line in Coconut source)
        __slots__ = ()  #73 (line in Coconut source)
class SecArgName(_coconut_union_SectionArg[_coconut_typevar_A_5], _coconut_data_fields_SecArgName[_coconut_typevar_A_5], _coconut.union_variant):  #73 (line in Coconut source)
    __slots__ = ()  #73 (line in Coconut source)
    _coconut_is_data = True  #73 (line in Coconut source)
    __match_args__ = ('ann', 'arg')  #73 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #73 (line in Coconut source)
    def __eq__(self, other):  #73 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #73 (line in Coconut source)
    def __hash__(self):  #73 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #73 (line in Coconut source)
    if not TYPE_CHECKING:  #73 (line in Coconut source)
        ann: _coconut_typevar_A_5  #73 (line in Coconut source)
        arg: str  #73 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #73 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #73 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #73 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #73 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #73 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #73 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ann, arg,) = _coconut.data_field_getters(2)  #73 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #73 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ann', 'arg'))  #73 (line in Coconut source)
if TYPE_CHECKING:  #74 (line in Coconut source)
    class _coconut_data_fields_SecArgStr(_coconut.typing.Tuple['_coconut_typevar_A_5', 'str'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_5]):  #74 (line in Coconut source)
        __match_args__ = ('ann', 'arg')  #74 (line in Coconut source)
        def __new__(cls, ann: '_coconut_typevar_A_5', arg: 'str'):  #74 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #74 (line in Coconut source)
        @_coconut.property  #74 (line in Coconut source)
        def ann(self) -> '_coconut_typevar_A_5':  #74 (line in Coconut source)
            raise _coconut.NotImplementedError()  #74 (line in Coconut source)
        @_coconut.property  #74 (line in Coconut source)
        def arg(self) -> 'str':  #74 (line in Coconut source)
            raise _coconut.NotImplementedError()  #74 (line in Coconut source)
else:  #74 (line in Coconut source)
    class _coconut_data_fields_SecArgStr(_coconut.NamedTuple("SecArgStr", [("ann", '_coconut_typevar_A_5'), ("arg", 'str')]), _coconut.typing.Generic[_coconut_typevar_A_5]):  #74 (line in Coconut source)
        __slots__ = ()  #74 (line in Coconut source)
class SecArgStr(_coconut_union_SectionArg[_coconut_typevar_A_5], _coconut_data_fields_SecArgStr[_coconut_typevar_A_5], _coconut.union_variant):  #74 (line in Coconut source)
    __slots__ = ()  #74 (line in Coconut source)
    _coconut_is_data = True  #74 (line in Coconut source)
    __match_args__ = ('ann', 'arg')  #74 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #74 (line in Coconut source)
    def __eq__(self, other):  #74 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #74 (line in Coconut source)
    def __hash__(self):  #74 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #74 (line in Coconut source)
    if not TYPE_CHECKING:  #74 (line in Coconut source)
        ann: _coconut_typevar_A_5  #74 (line in Coconut source)
        arg: str  #74 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #74 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #74 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #74 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #74 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #74 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #74 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ann, arg,) = _coconut.data_field_getters(2)  #74 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #74 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ann', 'arg'))  #74 (line in Coconut source)
if TYPE_CHECKING:  #75 (line in Coconut source)
    class _coconut_data_fields_SecArgOther(_coconut.typing.Tuple['_coconut_typevar_A_5', 'str'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_5]):  #75 (line in Coconut source)
        __match_args__ = ('ann', 'arg')  #75 (line in Coconut source)
        def __new__(cls, ann: '_coconut_typevar_A_5', arg: 'str'):  #75 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #75 (line in Coconut source)
        @_coconut.property  #75 (line in Coconut source)
        def ann(self) -> '_coconut_typevar_A_5':  #75 (line in Coconut source)
            raise _coconut.NotImplementedError()  #75 (line in Coconut source)
        @_coconut.property  #75 (line in Coconut source)
        def arg(self) -> 'str':  #75 (line in Coconut source)
            raise _coconut.NotImplementedError()  #75 (line in Coconut source)
else:  #75 (line in Coconut source)
    class _coconut_data_fields_SecArgOther(_coconut.NamedTuple("SecArgOther", [("ann", '_coconut_typevar_A_5'), ("arg", 'str')]), _coconut.typing.Generic[_coconut_typevar_A_5]):  #75 (line in Coconut source)
        __slots__ = ()  #75 (line in Coconut source)
class SecArgOther(_coconut_union_SectionArg[_coconut_typevar_A_5], _coconut_data_fields_SecArgOther[_coconut_typevar_A_5], _coconut.union_variant):  #75 (line in Coconut source)
    __slots__ = ()  #75 (line in Coconut source)
    _coconut_is_data = True  #75 (line in Coconut source)
    __match_args__ = ('ann', 'arg')  #75 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #75 (line in Coconut source)
    def __eq__(self, other):  #75 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #75 (line in Coconut source)
    def __hash__(self):  #75 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #75 (line in Coconut source)
    if not TYPE_CHECKING:  #75 (line in Coconut source)
        ann: _coconut_typevar_A_5  #75 (line in Coconut source)
        arg: str  #75 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #75 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #75 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #75 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #75 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #75 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #75 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ann, arg,) = _coconut.data_field_getters(2)  #75 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #75 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ann', 'arg'))  #75 (line in Coconut source)


if TYPE_CHECKING:  #65 (line in Coconut source)
    SectionArg: _coconut.typing.TypeAlias = _coconut.typing.Union[SecArgName[_coconut_typevar_A_5], SecArgStr[_coconut_typevar_A_5], SecArgOther[_coconut_typevar_A_5]]  #65 (line in Coconut source)
else:  #65 (line in Coconut source)
    _coconut_union_SectionArg.__union_variants__ = (SecArgName, SecArgStr, SecArgOther)  #65 (line in Coconut source)
    _coconut_union_SectionArg.__union__ = _coconut_union_SectionArg  #65 (line in Coconut source)
    SectionArg = _coconut_union_SectionArg  #65 (line in Coconut source)

_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #78 (line in Coconut source)

def sectionArgAnn(arg: SectionArg[_coconut_typevar_A_6]) -> _coconut_typevar_A_6:  #78 (line in Coconut source)
    """
    sectionArgAnn :: SectionArg ann -> ann
    """  #81 (line in Coconut source)
    return arg.ann  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sectionArgAnn)  #78 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #86 (line in Coconut source)
if TYPE_CHECKING:  #86 (line in Coconut source)
    class _coconut_type_first_AnyField(_coconut.type_first['AnyField']): pass  # pyright: ignore[reportMissingTypeArgument]  #86 (line in Coconut source)
@deriving(Functor, Foldable, Traversable)  #85 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('AnyField'))  #86 (line in Coconut source)
class _coconut_union_AnyField(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_7]):  #86 (line in Coconut source)
    """
    data Field ann = Field (Name ann) [FieldLine ann]
        | Section (Name ann) [SectionArg ann] [Field ann]
        deriving (Eq, Show, Functor, Foldable, Traversable)
    """  #91 (line in Coconut source)

    __slots__ = ()  #86 (line in Coconut source)
    if TYPE_CHECKING:  #86 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_AnyField[_coconut.typing.Any]], ...]]'  #86 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_AnyField[_coconut.typing.Any]]]'  #86 (line in Coconut source)
    else:  #86 (line in Coconut source)
        _coconut_union_variants = ('Field', 'Section')  #86 (line in Coconut source)
if TYPE_CHECKING:  #93 (line in Coconut source)
    class _coconut_data_tuple_Field(_coconut.typing.Tuple['Name[_coconut_typevar_A_7]', '_coconut.typing.Sequence[FieldLine[_coconut_typevar_A_7]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_7]):  #93 (line in Coconut source)
        pass  #93 (line in Coconut source)
    class _coconut_data_fields_Field(_coconut_type_first_AnyField, _coconut_data_tuple_Field[_coconut_typevar_A_7], _coconut.typing.Generic[_coconut_typevar_A_7]):  #93 (line in Coconut source)
        __match_args__ = ('name', 'lines')  #93 (line in Coconut source)
        def __new__(cls, name: 'Name[_coconut_typevar_A_7]', lines: '_coconut.typing.Sequence[FieldLine[_coconut_typevar_A_7]]'):  #93 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #93 (line in Coconut source)
        @_coconut.property  #93 (line in Coconut source)
        def name(self) -> 'Name[_coconut_typevar_A_7]':  #93 (line in Coconut source)
            raise _coconut.NotImplementedError()  #93 (line in Coconut source)
        @_coconut.property  #93 (line in Coconut source)
        def lines(self) -> '_coconut.typing.Sequence[FieldLine[_coconut_typevar_A_7]]':  #93 (line in Coconut source)
            raise _coconut.NotImplementedError()  #93 (line in Coconut source)
else:  #93 (line in Coconut source)
    class _coconut_data_fields_Field(_coconut.NamedTuple("Field", [("name", 'Name[_coconut_typevar_A_7]'), ("lines", '_coconut.typing.Sequence[FieldLine[_coconut_typevar_A_7]]')]), _coconut.typing.Generic[_coconut_typevar_A_7]):  #93 (line in Coconut source)
        __slots__ = ()  #93 (line in Coconut source)
class Field(_coconut_union_AnyField[_coconut_typevar_A_7], _coconut_data_fields_Field[_coconut_typevar_A_7], _coconut.union_variant):  #93 (line in Coconut source)
    __slots__ = ()  #93 (line in Coconut source)
    _coconut_is_data = True  #93 (line in Coconut source)
    __match_args__ = ('name', 'lines')  #93 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #93 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #93 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #93 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #93 (line in Coconut source)
    def __eq__(self, other):  #93 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #93 (line in Coconut source)
    def __hash__(self):  #93 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #93 (line in Coconut source)
    if not TYPE_CHECKING:  #93 (line in Coconut source)
        name: Name[_coconut_typevar_A_7]  #93 (line in Coconut source)
        lines: _coconut.typing.Sequence[FieldLine[_coconut_typevar_A_7]]  #93 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #93 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #93 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #93 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #93 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #93 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #93 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, lines,) = _coconut.data_field_getters(2)  #93 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #93 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'lines'))  #93 (line in Coconut source)
if TYPE_CHECKING:  #94 (line in Coconut source)
    class _coconut_data_tuple_Section(_coconut.typing.Tuple['Name[_coconut_typevar_A_7]', '_coconut.typing.Sequence[SectionArg[_coconut_typevar_A_7]]', '_coconut.typing.Sequence[AnyField[_coconut_typevar_A_7]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_7]):  #94 (line in Coconut source)
        pass  #94 (line in Coconut source)
    class _coconut_data_fields_Section(_coconut_type_first_AnyField, _coconut_data_tuple_Section[_coconut_typevar_A_7], _coconut.typing.Generic[_coconut_typevar_A_7]):  #94 (line in Coconut source)
        __match_args__ = ('name', 'args', 'fields')  #94 (line in Coconut source)
        def __new__(cls, name: 'Name[_coconut_typevar_A_7]', args: '_coconut.typing.Sequence[SectionArg[_coconut_typevar_A_7]]', fields: '_coconut.typing.Sequence[AnyField[_coconut_typevar_A_7]]'):  #94 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #94 (line in Coconut source)
        @_coconut.property  #94 (line in Coconut source)
        def name(self) -> 'Name[_coconut_typevar_A_7]':  #94 (line in Coconut source)
            raise _coconut.NotImplementedError()  #94 (line in Coconut source)
        @_coconut.property  #94 (line in Coconut source)
        def args(self) -> '_coconut.typing.Sequence[SectionArg[_coconut_typevar_A_7]]':  #94 (line in Coconut source)
            raise _coconut.NotImplementedError()  #94 (line in Coconut source)
        @_coconut.property  #94 (line in Coconut source)
        def fields(self) -> '_coconut.typing.Sequence[AnyField[_coconut_typevar_A_7]]':  #94 (line in Coconut source)
            raise _coconut.NotImplementedError()  #94 (line in Coconut source)
else:  #94 (line in Coconut source)
    class _coconut_data_fields_Section(_coconut.NamedTuple("Section", [("name", 'Name[_coconut_typevar_A_7]'), ("args", '_coconut.typing.Sequence[SectionArg[_coconut_typevar_A_7]]'), ("fields", '_coconut.typing.Sequence[AnyField[_coconut_typevar_A_7]]')]), _coconut.typing.Generic[_coconut_typevar_A_7]):  #94 (line in Coconut source)
        __slots__ = ()  #94 (line in Coconut source)
class Section(_coconut_union_AnyField[_coconut_typevar_A_7], _coconut_data_fields_Section[_coconut_typevar_A_7], _coconut.union_variant):  #94 (line in Coconut source)
    __slots__ = ()  #94 (line in Coconut source)
    _coconut_is_data = True  #94 (line in Coconut source)
    __match_args__ = ('name', 'args', 'fields')  #94 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #94 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #94 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #94 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #94 (line in Coconut source)
    def __eq__(self, other):  #94 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #94 (line in Coconut source)
    def __hash__(self):  #94 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #94 (line in Coconut source)
    if not TYPE_CHECKING:  #94 (line in Coconut source)
        name: Name[_coconut_typevar_A_7]  #94 (line in Coconut source)
        args: _coconut.typing.Sequence[SectionArg[_coconut_typevar_A_7]]  #94 (line in Coconut source)
        fields: _coconut.typing.Sequence[AnyField[_coconut_typevar_A_7]]  #94 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #94 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #94 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #94 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #94 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #94 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #94 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, args, fields,) = _coconut.data_field_getters(3)  #94 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #94 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'args', 'fields'))  #94 (line in Coconut source)


if TYPE_CHECKING:  #86 (line in Coconut source)
    _coconut_never_type_AnyField: _coconut.typing.TypeAlias = _coconut.Annotated[_coconut.typing.NoReturn, _coconut.type_first['_coconut.typing.Tuple[_coconut_data_tuple_Field[_coconut.typing.Any], _coconut_data_tuple_Section[_coconut.typing.Any]]']]  # pyright: ignore[reportMissingTypeArgument]  #86 (line in Coconut source)
    AnyField: _coconut.typing.TypeAlias = _coconut.typing.Union[_coconut_never_type_AnyField, Field[_coconut_typevar_A_7], Section[_coconut_typevar_A_7]]  #86 (line in Coconut source)
else:  #86 (line in Coconut source)
    _coconut_union_AnyField.__union_variants__ = (Field, Section)  #86 (line in Coconut source)
    _coconut_union_AnyField.__union__ = _coconut_union_AnyField  #86 (line in Coconut source)
    AnyField = _coconut_union_AnyField  #86 (line in Coconut source)

_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #97 (line in Coconut source)

def fieldName(field: AnyField[_coconut_typevar_A_8]) -> Name[_coconut_typevar_A_8]:  #97 (line in Coconut source)
    """
    fieldName :: Field ann -> Name ann
    """  #100 (line in Coconut source)
    return field.name  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fieldName)  #97 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #104 (line in Coconut source)

def fieldAnn(field: AnyField[_coconut_typevar_A_9]) -> _coconut_typevar_A_9:  #104 (line in Coconut source)
    """
    fieldAnn :: Field ann -> ann
    """  #107 (line in Coconut source)
    return field.name.ann  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fieldAnn)  #104 (line in Coconut source)


if TYPE_CHECKING:  #111 (line in Coconut source)
    _coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #111 (line in Coconut source)
    def fieldUniverse(field: AnyField[_coconut_typevar_A_10]) -> _coconut.typing.Sequence[AnyField[_coconut_typevar_A_10]]:  #111 (line in Coconut source)
        """
    fieldUniverse :: Field ann -> [Field ann]
    -- it, and everything in it
    """  #111 (line in Coconut source)


        if _coconut.isinstance(field, Section):  #120 (line in Coconut source)
            fields = field.fields  #119 (line in Coconut source)
            section = field  #120 (line in Coconut source)
            return ([section, *(found for field in fields for found in fieldUniverse(field))])  #120 (line in Coconut source)
        return [field,]  #122 (line in Coconut source)


else:  #111 (line in Coconut source)
    @_coconut_match_params('0 field')  #111 (line in Coconut source)
    def fieldUniverse(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #111 (line in Coconut source)
        """
    fieldUniverse :: Field ann -> [Field ann]
    -- it, and everything in it
    """  #111 (line in Coconut source)


        _coconut_match_check_0 = False  # type: _coconut.bool  #111 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #111 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #111 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #111 (line in Coconut source)
        if not _coconut_match_check_0:  #119 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #119 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("section" in _coconut_match_kwargs)):  #119 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("section")  #119 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Section):  #119 (line in Coconut source)
                    _coconut_match_set_name_section = _coconut_match_temp_0  #119 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_match_temp_0, Section, 'Section', 3)  #119 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #119 (line in Coconut source)
                        _coconut_match_set_name_fields = _coconut_match_temp_1[2]  #119 (line in Coconut source)
                        if not _coconut_match_kwargs:  #119 (line in Coconut source)
                            _coconut_match_check_0 = True  #119 (line in Coconut source)
            if _coconut_match_check_0:  #119 (line in Coconut source)
                section = _coconut_match_set_name_section  #119 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #119 (line in Coconut source)

                return ([section, *(found for field in fields for found in fieldUniverse(field))])  #120 (line in Coconut source)

        if not _coconut_match_check_0:  #122 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #122 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("field" in _coconut_match_kwargs)):  #122 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("field")  #122 (line in Coconut source)
                _coconut_match_set_name_field = _coconut_match_temp_2  #122 (line in Coconut source)
                if not _coconut_match_kwargs:  #122 (line in Coconut source)
                    _coconut_match_check_0 = True  #122 (line in Coconut source)
            if _coconut_match_check_0:  #122 (line in Coconut source)
                field = _coconut_match_set_name_field  #122 (line in Coconut source)

                return [field,]  #122 (line in Coconut source)



        if _coconut_match_check_0 is False:  #111 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def fieldUniverse[A]', _coconut_match_args, _coconut_match_kwargs)  #111 (line in Coconut source)




if TYPE_CHECKING:  #125 (line in Coconut source)
    @_coconut_tco  #125 (line in Coconut source)
    def _shown_arg(arg: SectionArg[T.Any]) -> str:  #125 (line in Coconut source)

        if _coconut.isinstance(arg, SecArgOther):  #127 (line in Coconut source)
            _coconut_case_arg_0 = arg.arg  #127 (line in Coconut source)
            return _coconut_case_arg_0  #127 (line in Coconut source)
        return showTokenStr(arg.arg)  #128 (line in Coconut source)


else:  #125 (line in Coconut source)
    @_coconut_tco  #125 (line in Coconut source)
    @_coconut_match_params('0 arg', {"arg": 'SectionArg[T.Any]', "return": 'str'})  #125 (line in Coconut source)
    def _shown_arg(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #125 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #125 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #125 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #125 (line in Coconut source)
        if not _coconut_match_check_1:  #127 (line in Coconut source)
            if _coconut_match_args_len == 1:  #127 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #127 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, SecArgOther):  #127 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_data_fields(_coconut_match_temp_3, SecArgOther, 'SecArgOther', 2)  #127 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #127 (line in Coconut source)
                        _coconut_match_set_name_arg = _coconut_match_temp_4[1]  #127 (line in Coconut source)
                        if not _coconut_match_kwargs:  #127 (line in Coconut source)
                            _coconut_match_check_1 = True  #127 (line in Coconut source)
            if _coconut_match_check_1:  #127 (line in Coconut source)
                arg = _coconut_match_set_name_arg  #127 (line in Coconut source)

                return arg  #127 (line in Coconut source)

        if not _coconut_match_check_1:  #128 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("arg" in _coconut_match_kwargs)):  #128 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("arg")  #128 (line in Coconut source)
                _coconut_match_set_name_arg = _coconut_match_temp_5  #128 (line in Coconut source)
                if not _coconut_match_kwargs:  #128 (line in Coconut source)
                    _coconut_match_check_1 = True  #128 (line in Coconut source)
            if _coconut_match_check_1:  #128 (line in Coconut source)
                arg = _coconut_match_set_name_arg  #128 (line in Coconut source)

                return _coconut_tail_call_of(showTokenStr)(arg.arg)  #128 (line in Coconut source)



        if _coconut_match_check_1 is False:  #125 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _shown_arg', _coconut_match_args, _coconut_match_kwargs)  #125 (line in Coconut source)




def sectionArgsToString(args: _coconut.typing.Iterable[SectionArg[T.Any]]) -> str:  #131 (line in Coconut source)
    """
    sectionArgsToString :: [SectionArg ann] -> String
    """  #134 (line in Coconut source)
    return " ".join(map(_shown_arg, args))  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sectionArgsToString)  #131 (line in Coconut source)


def fieldLinesToString(lines: _coconut.typing.Iterable[FieldLine[T.Any]]) -> str:  #138 (line in Coconut source)
    """
    fieldLinesToString :: [FieldLine ann] -> String
    """  #141 (line in Coconut source)
    return "\n".join([line.line for line in lines])  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fieldLinesToString)  #138 (line in Coconut source)


__all__ = [  #145 (line in Coconut source)
    "AnyField",  #146 (line in Coconut source)
    "Field",  #147 (line in Coconut source)
    "fieldAnn",  #148 (line in Coconut source)
    "FieldLine",  #149 (line in Coconut source)
    "fieldLineAnn",  #150 (line in Coconut source)
    "fieldLineBS",  #151 (line in Coconut source)
    "fieldLinesToString",  #152 (line in Coconut source)
    "fieldName",  #153 (line in Coconut source)
    "fieldUniverse",  #154 (line in Coconut source)
    "getName",  #155 (line in Coconut source)
    "mkName",  #156 (line in Coconut source)
    "Name",  #157 (line in Coconut source)
    "nameAnn",  #158 (line in Coconut source)
    "SecArgName",  #159 (line in Coconut source)
    "SecArgOther",  #160 (line in Coconut source)
    "SecArgStr",  #161 (line in Coconut source)
    "Section",  #162 (line in Coconut source)
    "SectionArg",  #163 (line in Coconut source)
    "sectionArgAnn",  #164 (line in Coconut source)
    "sectionArgsToString"]  #165 (line in Coconut source)
