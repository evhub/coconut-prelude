#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xae043227

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/base/expressions.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Expression parsers from tables of operators, for any kind of parser:
Text.Parsec.Expr and Text.Trifecta.Expr are made from this.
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)


class _coconut_union_Assoc(_coconut.union_base):  #9 (line in Coconut source)
    """
    data Assoc = AssocNone | AssocLeft | AssocRight
    """  #12 (line in Coconut source)
    __slots__ = ()  #9 (line in Coconut source)
    if TYPE_CHECKING:  #9 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[AssocNone], _coconut.typing.Type[AssocLeft], _coconut.typing.Type[AssocRight]], ...]]'  #9 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Assoc]]'  #9 (line in Coconut source)
    else:  #9 (line in Coconut source)
        _coconut_union_variants = ('AssocNone', 'AssocLeft', 'AssocRight')  #9 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Assoc = _coconut.class_named(_coconut_py_str('Assoc'))(_coconut_union_Assoc)  #9 (line in Coconut source)
class AssocNone(_coconut_union_Assoc, _coconut.collections.namedtuple("AssocNone", ()), _coconut.union_variant):  #13 (line in Coconut source)
    __slots__ = ()  #13 (line in Coconut source)
    _coconut_is_data = True  #13 (line in Coconut source)
    __match_args__ = ()  #13 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #13 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #13 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #13 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #13 (line in Coconut source)
    def __eq__(self, other):  #13 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #13 (line in Coconut source)
    def __hash__(self):  #13 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #13 (line in Coconut source)
    if not TYPE_CHECKING:  #13 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #13 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #13 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #13 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #13 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #13 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #13 (line in Coconut source)

class AssocLeft(_coconut_union_Assoc, _coconut.collections.namedtuple("AssocLeft", ()), _coconut.union_variant):  #14 (line in Coconut source)
    __slots__ = ()  #14 (line in Coconut source)
    _coconut_is_data = True  #14 (line in Coconut source)
    __match_args__ = ()  #14 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #14 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #14 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #14 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #14 (line in Coconut source)
    def __eq__(self, other):  #14 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #14 (line in Coconut source)
    def __hash__(self):  #14 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #14 (line in Coconut source)
    if not TYPE_CHECKING:  #14 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #14 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #14 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #14 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #14 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #14 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #14 (line in Coconut source)

class AssocRight(_coconut_union_Assoc, _coconut.collections.namedtuple("AssocRight", ()), _coconut.union_variant):  #15 (line in Coconut source)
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
    Assoc: _coconut.typing.TypeAlias = AssocNone | AssocLeft | AssocRight  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    _coconut_union_Assoc.__union_variants__ = (AssocNone, AssocLeft, AssocRight)  #9 (line in Coconut source)
    _coconut_union_Assoc.__union__ = _coconut_union_Assoc  #9 (line in Coconut source)
    Assoc = _coconut_union_Assoc  #9 (line in Coconut source)

class _coconut_union_Operator(_coconut.union_base):  #18 (line in Coconut source)
    """
    data Operator m a = Infix (m (a -> a -> a)) Assoc | Prefix (m (a -> a)) | Postfix (m (a -> a))
    """  #21 (line in Coconut source)
    __slots__ = ()  #18 (line in Coconut source)
    if TYPE_CHECKING:  #18 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Infix], _coconut.typing.Type[Prefix], _coconut.typing.Type[Postfix]], ...]]'  #18 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Operator]]'  #18 (line in Coconut source)
    else:  #18 (line in Coconut source)
        _coconut_union_variants = ('Infix', 'Prefix', 'Postfix')  #18 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Operator = _coconut.class_named(_coconut_py_str('Operator'))(_coconut_union_Operator)  #18 (line in Coconut source)
class Infix(_coconut_union_Operator, _coconut.NamedTuple("Infix", [("op", 'T.Any'), ("assoc", 'Assoc')]), _coconut.union_variant):  #22 (line in Coconut source)
    __slots__ = ()  #22 (line in Coconut source)
    _coconut_is_data = True  #22 (line in Coconut source)
    __match_args__ = ('op', 'assoc')  #22 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #22 (line in Coconut source)
    def __eq__(self, other):  #22 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #22 (line in Coconut source)
    def __hash__(self):  #22 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #22 (line in Coconut source)
    if not TYPE_CHECKING:  #22 (line in Coconut source)
        op: T.Any  #22 (line in Coconut source)
        assoc: Assoc  #22 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #22 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #22 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #22 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #22 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #22 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (op, assoc,) = _coconut.data_field_getters(2)  #22 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #22 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('op', 'assoc'))  #22 (line in Coconut source)
class Prefix(_coconut_union_Operator, _coconut.NamedTuple("Prefix", [("op", 'T.Any')]), _coconut.union_variant):  #23 (line in Coconut source)
    __slots__ = ()  #23 (line in Coconut source)
    _coconut_is_data = True  #23 (line in Coconut source)
    __match_args__ = ('op',)  #23 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #23 (line in Coconut source)
    def __eq__(self, other):  #23 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #23 (line in Coconut source)
    def __hash__(self):  #23 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #23 (line in Coconut source)
    if not TYPE_CHECKING:  #23 (line in Coconut source)
        op: T.Any  #23 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #23 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #23 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #23 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #23 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #23 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (op,) = _coconut.data_field_getters(1)  #23 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #23 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('op',))  #23 (line in Coconut source)
class Postfix(_coconut_union_Operator, _coconut.NamedTuple("Postfix", [("op", 'T.Any')]), _coconut.union_variant):  #24 (line in Coconut source)
    __slots__ = ()  #24 (line in Coconut source)
    _coconut_is_data = True  #24 (line in Coconut source)
    __match_args__ = ('op',)  #24 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #24 (line in Coconut source)
    def __eq__(self, other):  #24 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #24 (line in Coconut source)
    def __hash__(self):  #24 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #24 (line in Coconut source)
    if not TYPE_CHECKING:  #24 (line in Coconut source)
        op: T.Any  #24 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #24 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #24 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #24 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #24 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #24 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (op,) = _coconut.data_field_getters(1)  #24 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #24 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('op',))  #24 (line in Coconut source)


if TYPE_CHECKING:  #18 (line in Coconut source)
    Operator: _coconut.typing.TypeAlias = Infix | Prefix | Postfix  #18 (line in Coconut source)
else:  #18 (line in Coconut source)
    _coconut_union_Operator.__union_variants__ = (Infix, Prefix, Postfix)  #18 (line in Coconut source)
    _coconut_union_Operator.__union__ = _coconut_union_Operator  #18 (line in Coconut source)
    Operator = _coconut_union_Operator  #18 (line in Coconut source)

if TYPE_CHECKING:  #27 (line in Coconut source)
    OperatorTable = _coconut.TypeAliasType("OperatorTable", 'T.List[T.List[Operator]]')  # type: _coconut.typing.TypeAlias  #27 (line in Coconut source)
else:  #27 (line in Coconut source)
    OperatorTable = _coconut_type_alias('OperatorTable', 'T.List[T.List[Operator]]', _coconut.globals())  #27 (line in Coconut source)



class Kit(_coconut.NamedTuple("Kit", [("pure", '_coconut.typing.Callable[[T.Any], T.Any]'), ("parser", '_coconut.typing.Callable[[T.Any], T.Any]'), ("choice", '_coconut.typing.Callable[[T.Any], T.Any]'), ("label", '_coconut.typing.Callable[[str, T.Any], T.Any]'), ("ambiguous", '_coconut.typing.Callable[[str, T.Any], T.Any]')])):  #30 (line in Coconut source)
    """
    What a kind of parser has to provide: parser resolves placeholders, and
    ambiguous(assoc, op) fails if it finds op, whose associativity is assoc.
    """  #40 (line in Coconut source)


    __slots__ = ()  #30 (line in Coconut source)
    _coconut_is_data = True  #30 (line in Coconut source)
    __match_args__ = ('pure', 'parser', 'choice', 'label', 'ambiguous')  #30 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #30 (line in Coconut source)
    def __eq__(self, other):  #30 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #30 (line in Coconut source)
    def __hash__(self):  #30 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #30 (line in Coconut source)
    if not TYPE_CHECKING:  #30 (line in Coconut source)
        pure: _coconut.typing.Callable[[T.Any], T.Any]  #30 (line in Coconut source)
        parser: _coconut.typing.Callable[[T.Any], T.Any]  #30 (line in Coconut source)
        choice: _coconut.typing.Callable[[T.Any], T.Any]  #30 (line in Coconut source)
        label: _coconut.typing.Callable[[str, T.Any], T.Any]  #30 (line in Coconut source)
        ambiguous: _coconut.typing.Callable[[str, T.Any], T.Any]  #30 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #30 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #30 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #30 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #30 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #30 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (pure, parser, choice, label, ambiguous,) = _coconut.data_field_getters(5)  #30 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #30 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('pure', 'parser', 'choice', 'label', 'ambiguous'))  #30 (line in Coconut source)

def expressions(kit: Kit, table: _coconut.typing.Iterable[_coconut.typing.Iterable[Operator]], term: T.Any) -> T.Any:  #43 (line in Coconut source)
    """Parses expressions of term with the operators of a table, whose first level is the tightest."""  #44 (line in Coconut source)
    return reduce(_coconut_partial(_level, kit), table, kit.parser(term))  #45 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(expressions)  #43 (line in Coconut source)


@_coconut_tco  #48 (line in Coconut source)
def _level(kit: Kit, term: T.Any, level: _coconut.typing.Iterable[Operator]) -> T.Any:  #48 (line in Coconut source)
    @_coconut_tco  #49 (line in Coconut source)
    def _coconut_where__bind_0(p: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #50 (line in Coconut source)
        return _coconut_tail_call_of(kit.parser(p).__bind__)(func)  #51 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where__bind_0, None, lambda: {"T": lambda: T, "_coconut": lambda: _coconut})  #50 (line in Coconut source)


    @_coconut_tco  #53 (line in Coconut source)
    def _coconut_where__alt_0(p: T.Any, q: T.Any) -> T.Any:  #53 (line in Coconut source)
        return _coconut_tail_call_of(kit.parser(p).__alt__)(q)  #54 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where__alt_0, None, lambda: {"T": lambda: T})  #53 (line in Coconut source)


    _coconut_where_ops_0 = list(level)  #56 (line in Coconut source)
    _coconut_where_rightOp_0, _coconut_where_leftOp_0, _coconut_where_nonOp_0 = [  #57 (line in Coconut source)
        kit.choice(  #58 (line in Coconut source)
            [op.op for op in _coconut_where_ops_0 if (_coconut.isinstance)(op, Infix) and op.assoc == assoc])  #59 (line in Coconut source)
        for assoc in (AssocRight(), AssocLeft(), AssocNone())]  #61 (line in Coconut source)
    _coconut_where_prefixOp_0, _coconut_where_postfixOp_0 = [  #63 (line in Coconut source)
        kit.label("", kit.choice([op.op for op in _coconut_where_ops_0 if (isinstance)(op, kind)]))  #64 (line in Coconut source)
        for kind in (Prefix, Postfix)]  #65 (line in Coconut source)
    _coconut_where_ambiguousRight_0 = kit.ambiguous("right", _coconut_where_rightOp_0)  #67 (line in Coconut source)
    _coconut_where_ambiguousLeft_0 = kit.ambiguous("left", _coconut_where_leftOp_0)  #68 (line in Coconut source)
    _coconut_where_ambiguousNon_0 = kit.ambiguous("non", _coconut_where_nonOp_0)  #69 (line in Coconut source)
    _coconut_where_termP_0 = (_coconut_where__bind_0)(((_coconut_where__alt_0)(_coconut_where_prefixOp_0, kit.pure(ident))),  #70 (line in Coconut source)
        (lambda pre: (_coconut_where__bind_0)(term,  #71 (line in Coconut source)
            (lambda x: ((_coconut_where__alt_0)(_coconut_where_postfixOp_0, kit.pure(ident))).__fmap__(lambda post: post(pre(x)))))))  #72 (line in Coconut source)
    _coconut_where_rightP_0 = (  #75 (line in Coconut source)
        lambda x: (_coconut_where__alt_0)((_coconut_where__alt_0)(((_coconut_where__bind_0)(  #76 (line in Coconut source)
                _coconut_where_rightOp_0, (lambda f: ((_coconut_where__bind_0)(_coconut_where_termP_0, _coconut_where_rightP1_0)).__fmap__(lambda y: f(x, y))))), _coconut_where_ambiguousLeft_0), _coconut_where_ambiguousNon_0))  #78 (line in Coconut source)
    _coconut_where_rightP1_0 = (lambda x: (_coconut_where__alt_0)(_coconut_where_rightP_0(x), kit.pure(x)))  #82 (line in Coconut source)
    _coconut_where_leftP_0 = (  #83 (line in Coconut source)
        lambda x: (_coconut_where__alt_0)((_coconut_where__alt_0)(((_coconut_where__bind_0)(  #84 (line in Coconut source)
            _coconut_where_leftOp_0, (lambda f: (_coconut_where__bind_0)(_coconut_where_termP_0, (lambda y: _coconut_where_leftP1_0(f(x, y))))))), _coconut_where_ambiguousRight_0), _coconut_where_ambiguousNon_0))  #85 (line in Coconut source)
    _coconut_where_leftP1_0 = (lambda x: (_coconut_where__alt_0)(_coconut_where_leftP_0(x), kit.pure(x)))  #88 (line in Coconut source)
    _coconut_where_nonP_0 = (  #89 (line in Coconut source)
        lambda x: (_coconut_where__bind_0)(  #90 (line in Coconut source)
            _coconut_where_nonOp_0, (lambda f: (_coconut_where__bind_0)(  #91 (line in Coconut source)
                _coconut_where_termP_0, (lambda y: (_coconut_where__alt_0)((_coconut_where__alt_0)((_coconut_where__alt_0)(_coconut_where_ambiguousRight_0, _coconut_where_ambiguousLeft_0), _coconut_where_ambiguousNon_0), (  #92 (line in Coconut source)
                    kit.pure(f(x, y)))))))))  #93 (line in Coconut source)
    _coconut_where_rest_0 = (  #98 (line in Coconut source)
        lambda x: kit.label(  #99 (line in Coconut source)
            "operator", (_coconut_where__alt_0)((_coconut_where__alt_0)((_coconut_where__alt_0)(  #100 (line in Coconut source)
            _coconut_where_rightP_0(x), _coconut_where_leftP_0(x)), _coconut_where_nonP_0(x)), kit.pure(x))))  #101 (line in Coconut source)

    return _coconut_tail_call_of((_coconut_where__bind_0))(_coconut_where_termP_0, _coconut_where_rest_0)  #49 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_level)  #48 (line in Coconut source)
