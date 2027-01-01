#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x3ad3bfbc

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../../prelude-source/Data/Morpheus/Internal/Error.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Morpheus.Internal.Error: what a GraphQL response says about what's wrong.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

from prelude.base.types import Either  #7 (line in Coconut source)
from prelude.base.types import Just  #7 (line in Coconut source)
from prelude.base.types import Left  #7 (line in Coconut source)
from prelude.base.types import Maybe  #7 (line in Coconut source)
from prelude.base.types import Nothing  #7 (line in Coconut source)
from prelude.base.types import Right  #7 (line in Coconut source)
from prelude.base.types import maybe  #7 (line in Coconut source)
from prelude.base.types import nothing  #7 (line in Coconut source)
from prelude.Data.Aeson import Null  #8 (line in Coconut source)
from prelude.Data.Aeson import Object  #8 (line in Coconut source)
from prelude.Data.Aeson import String  #8 (line in Coconut source)
from prelude.Data.Aeson import Value  #8 (line in Coconut source)
from prelude.Data.Aeson import encode  #8 (line in Coconut source)
from prelude.Data.Aeson import fromJSON  #8 (line in Coconut source)
from prelude.Data.Aeson import toJSON  #8 (line in Coconut source)


class Position(_coconut.NamedTuple("Position", [("line", 'int'), ("column", 'int')])):  #11 (line in Coconut source)
    """
    data Position = Position {line :: Int, column :: Int}
    -- where something is in a document. All of them are equal, since two
    --  things are the same wherever they are.
    """  #16 (line in Coconut source)
    __slots__ = ()  #11 (line in Coconut source)
    _coconut_is_data = True  #11 (line in Coconut source)
    __match_args__ = ('line', 'column')  #11 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #11 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #11 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #11 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #11 (line in Coconut source)
    if not TYPE_CHECKING:  #11 (line in Coconut source)
        line: int  #11 (line in Coconut source)
        column: int  #11 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #11 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #11 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #11 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #11 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #11 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (line, column,) = _coconut.data_field_getters(2)  #11 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #11 (line in Coconut source)

    def __eq__(self, other: object) -> bool:  #17 (line in Coconut source)
        return (_coconut.isinstance)(other, Position)  #17 (line in Coconut source)


    def __hash__(self) -> int:  #19 (line in Coconut source)
        return 0  #19 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('line', 'column'))  #19 (line in Coconut source)

class Ref(_coconut.NamedTuple("Ref", [("refName", 'str'), ("refPosition", 'Position')])):  #22 (line in Coconut source)
    """
    data Ref name = Ref {refName :: name, refPosition :: Position}
    """  #25 (line in Coconut source)


    __slots__ = ()  #22 (line in Coconut source)
    _coconut_is_data = True  #22 (line in Coconut source)
    __match_args__ = ('refName', 'refPosition')  #22 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #22 (line in Coconut source)
    def __eq__(self, other):  #22 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #22 (line in Coconut source)
    def __hash__(self):  #22 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #22 (line in Coconut source)
    if not TYPE_CHECKING:  #22 (line in Coconut source)
        refName: str  #22 (line in Coconut source)
        refPosition: Position  #22 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #22 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #22 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #22 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #22 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #22 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (refName, refPosition,) = _coconut.data_field_getters(2)  #22 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #22 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('refName', 'refPosition'))  #22 (line in Coconut source)

class _coconut_union_ErrorType(_coconut.union_base):  #28 (line in Coconut source)
    """
    data ErrorType = Internal | Custom Text
    """  #31 (line in Coconut source)
    __slots__ = ()  #28 (line in Coconut source)
    if TYPE_CHECKING:  #28 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Internal], _coconut.typing.Type[Custom]], ...]]'  #28 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ErrorType]]'  #28 (line in Coconut source)
    else:  #28 (line in Coconut source)
        _coconut_union_variants = ('Internal', 'Custom')  #28 (line in Coconut source)

    def __mappend__(self: ErrorType, other: ErrorType) -> ErrorType:  # pyright: ignore[reportGeneralTypeIssues]  #36 (line in Coconut source)
        _coconut_case_match_to_0 = (self, other)  #37 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #38 (line in Coconut source)
        if TYPE_CHECKING:  #38 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #38 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #38 (line in Coconut source)
            _coconut_match_set_name_y = _coconut.unmatched  #38 (line in Coconut source)
            x = _coconut.unmatched  #38 (line in Coconut source)
            y = _coconut.unmatched  #38 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #38 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_case_match_to_0[0]  #38 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_case_match_to_0[1]  #38 (line in Coconut source)
            if (_coconut.isinstance(_coconut_match_temp_0, Custom)) and (_coconut.isinstance(_coconut_match_temp_1, Custom)):  #38 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is Custom and _coconut.len(_coconut_match_temp_0) == 1 else _coconut_match_data_fields(_coconut_match_temp_0, Custom, 'Custom', 1)  #38 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_temp_1 if _coconut_type(_coconut_match_temp_1) is Custom and _coconut.len(_coconut_match_temp_1) == 1 else _coconut_match_data_fields(_coconut_match_temp_1, Custom, 'Custom', 1)  #38 (line in Coconut source)
                if (_coconut_match_temp_2 is not None) and (_coconut_match_temp_3 is not None):  #38 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_2[0]  #38 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_3[0]  #38 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #38 (line in Coconut source)
        if _coconut_case_match_check_0:  #38 (line in Coconut source)
            x = _coconut_match_set_name_x  #38 (line in Coconut source)
            y = _coconut_match_set_name_y  #38 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #38 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Custom(x), Custom(y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #38 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #38 (line in Coconut source)
            return Custom(x + ", " + y)  #38 (line in Coconut source)
        return Internal()  #39 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #28 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_ErrorType = _coconut.class_named(_coconut_py_str('ErrorType'))(_coconut_union_ErrorType)  #28 (line in Coconut source)
class Internal(_coconut_union_ErrorType, _coconut.collections.namedtuple("Internal", ()), _coconut.union_variant):  #32 (line in Coconut source)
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

class Custom(_coconut_union_ErrorType, _coconut.NamedTuple("Custom", [("customError", 'str')]), _coconut.union_variant):  #33 (line in Coconut source)
    __slots__ = ()  #33 (line in Coconut source)
    _coconut_is_data = True  #33 (line in Coconut source)
    __match_args__ = ('customError',)  #33 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #33 (line in Coconut source)
    def __eq__(self, other):  #33 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #33 (line in Coconut source)
    def __hash__(self):  #33 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #33 (line in Coconut source)
    if not TYPE_CHECKING:  #33 (line in Coconut source)
        customError: str  #33 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #33 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #33 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #33 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #33 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #33 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (customError,) = _coconut.data_field_getters(1)  #33 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #33 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('customError',))  #33 (line in Coconut source)

if TYPE_CHECKING:  #28 (line in Coconut source)
    ErrorType: _coconut.typing.TypeAlias = Internal | Custom  #28 (line in Coconut source)
else:  #28 (line in Coconut source)
    _coconut_union_ErrorType.__union_variants__ = (Internal, Custom)  #28 (line in Coconut source)
    _coconut_union_ErrorType.__union__ = _coconut_union_ErrorType  #28 (line in Coconut source)
    ErrorType = _coconut_union_ErrorType  #28 (line in Coconut source)

class GQLError(_coconut.NamedTuple("GQLError", [("message", 'str'), ("locations", 'Maybe[_coconut.typing.Sequence[Position]]'), ("path", 'Maybe[_coconut.typing.Sequence[(_coconut.Union[str, int])]]'), ("errorType", 'Maybe[ErrorType]'), ("extensions", 'Maybe[T.Mapping[str, Value]]')])):  #42 (line in Coconut source)
    """
    data GQLError = GQLError
      { message :: Text, locations :: Maybe [Position], path :: Maybe [PropName],
        errorType :: Maybe ErrorType, extensions :: Maybe (Map Text Value) }
    -- what's in a path is a field's name, or an element's index. `<>` joins
    --  two into one, and a str can be used wherever one is wanted.
    """  #55 (line in Coconut source)

    __slots__ = ()  #42 (line in Coconut source)
    _coconut_is_data = True  #42 (line in Coconut source)
    __match_args__ = ('message', 'locations', 'path', 'errorType', 'extensions')  #42 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #42 (line in Coconut source)
    def __eq__(self, other):  #42 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #42 (line in Coconut source)
    def __hash__(self):  #42 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #42 (line in Coconut source)
    if not TYPE_CHECKING:  #42 (line in Coconut source)
        message: str  #42 (line in Coconut source)
        locations: Maybe[_coconut.typing.Sequence[Position]]  #42 (line in Coconut source)
        path: Maybe[_coconut.typing.Sequence[(_coconut.Union[str, int])]]  #42 (line in Coconut source)
        errorType: Maybe[ErrorType]  #42 (line in Coconut source)
        extensions: Maybe[T.Mapping[str, Value]]  #42 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #42 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #42 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #42 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #42 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #42 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (message, locations, path, errorType, extensions,) = _coconut.data_field_getters(5)  #42 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #42 (line in Coconut source)
    def __new__(cls,  #42 (line in Coconut source)
        message: str,  #43 (line in Coconut source)
        locations: Maybe[_coconut.typing.Sequence[Position]]=nothing,  #44 (line in Coconut source)
        path: Maybe[_coconut.typing.Sequence[(_coconut.Union[str, int])]]=nothing,  #45 (line in Coconut source)
        errorType: Maybe[ErrorType]=nothing,  #46 (line in Coconut source)
        extensions: Maybe[T.Mapping[str, Value]]=nothing):  #47 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (message, locations, path, errorType, extensions))  #42 (line in Coconut source)
    if not TYPE_CHECKING:  #42 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0], 2: __new__.__defaults__[1], 3: __new__.__defaults__[2], 4: __new__.__defaults__[3]}  #42 (line in Coconut source)
        _field_defaults = {"locations": __new__.__defaults__[0], "path": __new__.__defaults__[1], "errorType": __new__.__defaults__[2], "extensions": __new__.__defaults__[3]}  #42 (line in Coconut source)

    def __mappend__(self, other: _coconut.typing.Union[GQLError, str]) -> GQLError:  #57 (line in Coconut source)
        _coconut_where_err_0 = asError(other)  #65 (line in Coconut source)

        return GQLError(  #58 (line in Coconut source)
            self.message + _coconut_where_err_0.message,  #59 (line in Coconut source)
            _both(self.locations, _coconut_where_err_0.locations, lambda x, y: [*x, *y]),  #60 (line in Coconut source)
            _both(self.path, _coconut_where_err_0.path, lambda x, y: [*x, *y]),  #61 (line in Coconut source)
            _both(self.errorType, _coconut_where_err_0.errorType, lambda x, y: x.__mappend__(y)),  #62 (line in Coconut source)
            _both(self.extensions, _coconut_where_err_0.extensions, lambda x, y: {**y, **x}))  #63 (line in Coconut source)


    def sort_key(self) -> T.Any:  #67 (line in Coconut source)
        """What errors are in the order of: their places, and then their messages."""  #68 (line in Coconut source)
        return (  #69 (line in Coconut source)
            (maybe)((), lambda at: (at,),  #71 (line in Coconut source)
            self.locations.__fmap__(lambda at: [(p.line, p.column) for p in at])),  #70 (line in Coconut source)
            self.message)  #72 (line in Coconut source)


    @_coconut_tco  #75 (line in Coconut source)
    def __toJSON__(self) -> Value:  #75 (line in Coconut source)
        return _coconut_tail_call_of(Object)({  #76 (line in Coconut source)
            "message": String(self.message),  #77 (line in Coconut source)
            **maybe({}, lambda at: {"locations": toJSON([  #78 (line in Coconut source)
                {"line": p.line, "column": p.column} for p in at])}  #79 (line in Coconut source)
            , self.locations),  #80 (line in Coconut source)
            **maybe({}, lambda path: {"path": toJSON([*path,])}, self.path),  #81 (line in Coconut source)
            **maybe({}, lambda kind: {"type": (  #82 (line in Coconut source)
                String(kind.customError) if (_coconut.isinstance)(kind, Custom) else Null())}  #83 (line in Coconut source)
            , self.errorType),  #84 (line in Coconut source)
            **maybe({}, lambda more: {"extensions": toJSON(dict(more))}, self.extensions)})  #85 (line in Coconut source)


    @staticmethod  #88 (line in Coconut source)
    @_coconut_tco  #89 (line in Coconut source)
    def __parseJSON__(v: Value) -> Either[str, GQLError]:  #89 (line in Coconut source)
        _coconut_case_match_to_1 = v  #90 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #91 (line in Coconut source)
        if TYPE_CHECKING:  #91 (line in Coconut source)
            _coconut_match_set_name_fields = _coconut.unmatched  #91 (line in Coconut source)
            fields = _coconut.unmatched  #91 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Object if TYPE_CHECKING or _coconut_type(Object) is _coconut_type else _coconut_checkable(Object)):  #91 (line in Coconut source)
            _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_1, Object, 'Object', 1)  # type: _coconut_matched_fields  #91 (line in Coconut source)
            if _coconut_match_temp_4 is not None:  #91 (line in Coconut source)
                _coconut_match_set_name_fields = _coconut_match_temp_4[0]  #91 (line in Coconut source)
                _coconut_case_match_check_1 = True  #91 (line in Coconut source)
        if _coconut_case_match_check_1:  #91 (line in Coconut source)
            fields = _coconut_match_set_name_fields  #91 (line in Coconut source)
        if _coconut_case_match_check_1 and not ("message" in fields):  #91 (line in Coconut source)
            _coconut_case_match_check_1 = False  #91 (line in Coconut source)

        if _coconut_case_match_check_1 is True:  #91 (line in Coconut source)
            if TYPE_CHECKING:  #91 (line in Coconut source)
                assert "message" in fields  #91 (line in Coconut source)
            return _coconut_tail_call_of(Right)(GQLError(  #91 (line in Coconut source)
                T.cast(T.Any, _plain)(fields["message"]),  #92 (line in Coconut source)
                _optional(fields, "locations").__fmap__(  #93 (line in Coconut source)
                    lambda at: [Position(p["line"], p["column"]) for p in at]),  #94 (line in Coconut source)
                _optional(fields, "path"),  #96 (line in Coconut source)
                _optional(fields, "type").__fmap__(Custom),  #97 (line in Coconut source)
                _optional(fields, "extensions").__fmap__(  #98 (line in Coconut source)
                    lambda more: frozendict({k: toJSON(x) for k, x in more.items()}))))  #99 (line in Coconut source)
        return _coconut_tail_call_of(Left)("a GraphQL error needs a message")  #102 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('message', 'locations', 'path', 'errorType', 'extensions'))  #102 (line in Coconut source)

def _plain(v: Value) -> T.Any:  #105 (line in Coconut source)
    return T.cast(T.Any, fromJSON(T.Any, v)).x  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_plain)  #105 (line in Coconut source)


@_coconut_tco  #108 (line in Coconut source)
def _optional(fields: T.Mapping[str, Value], name: str) -> Maybe[T.Any]:  #108 (line in Coconut source)
    if (isinstance)(((Null() if (__coconut_none_coalesce_0__ := fields.get(name)) is None else __coconut_none_coalesce_0__)), Null):  #110 (line in Coconut source)
        return nothing  #109 (line in Coconut source)
    return _coconut_tail_call_of(Just)(_plain(fields[name]))  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_optional)  #108 (line in Coconut source)


if TYPE_CHECKING:  #115 (line in Coconut source)
    @_coconut_tco  #115 (line in Coconut source)
    def _both(x: Maybe[T.Any], y: Maybe[T.Any], join: _coconut.typing.Callable[[T.Any, T.Any], T.Any]) -> Maybe[T.Any]:  #115 (line in Coconut source)
        """Haskell's `<>` of two Maybes."""  #115 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #115 (line in Coconut source)
            if _coconut.isinstance(x, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #115 (line in Coconut source)
                pass  #115 (line in Coconut source)
            elif _coconut.isinstance(x, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #115 (line in Coconut source)
                _coconut.match_unhandled(x)  #115 (line in Coconut source)
                if _coconut.isinstance(y, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(y, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #115 (line in Coconut source)
                    pass  #115 (line in Coconut source)
                else:  #115 (line in Coconut source)
                    _coconut.match_must_be_total(y)  #115 (line in Coconut source)
            else:  #115 (line in Coconut source)
                _coconut.match_unhandled(x)  #115 (line in Coconut source)
                if _coconut.isinstance(y, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #115 (line in Coconut source)
                    pass  #115 (line in Coconut source)
                else:  #115 (line in Coconut source)
                    _coconut.match_must_be_total(y)  #115 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #118 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #119 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #120 (line in Coconut source)
        _coconut_case_item_0 = x  #118 (line in Coconut source)
        _coconut_case_item_1 = y  #118 (line in Coconut source)
        if _coconut.bool():  #118 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Just)  #118 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, Just)  #118 (line in Coconut source)
            _coconut_case_x_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(_coconut_case_item_0))[0]  #118 (line in Coconut source)
            _coconut_case_y_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(_coconut_case_item_1))[0]  #118 (line in Coconut source)
            return Just(join(_coconut_case_x_0, _coconut_case_y_0))  #118 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #119 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #119 (line in Coconut source)
            _coconut_case_y_1 = _coconut_sentinel  #119 (line in Coconut source)
            return _coconut_case_y_1  #119 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #120 (line in Coconut source)
        if _coconut.is_instance(y, _coconut_case_instance_1):  #120 (line in Coconut source)
            _coconut_case_x_1 = _coconut_sentinel  #120 (line in Coconut source)
            return _coconut_case_x_1  #120 (line in Coconut source)


        raise _coconut.NotImplementedError  #115 (line in Coconut source)
else:  #115 (line in Coconut source)
    @_coconut_tco  #115 (line in Coconut source)
    @_coconut_match_params('0 x, y, join', {"x": 'Maybe[T.Any]', "y": 'Maybe[T.Any]', "join": '_coconut.typing.Callable[[T.Any, T.Any], T.Any]', "return": 'Maybe[T.Any]'})  #115 (line in Coconut source)
    def _both(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #115 (line in Coconut source)
        """Haskell's `<>` of two Maybes."""  #115 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #115 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #115 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #115 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #115 (line in Coconut source)
        if not _coconut_match_check_0:  #118 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #118 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("join" in _coconut_match_kwargs)):  #118 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #118 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1]  #118 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("join")  #118 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_5, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))) and (_coconut.isinstance(_coconut_match_temp_6, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #118 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_5, Just, 'Just', 1)  # type: _coconut_matched_fields  #118 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_6, Just, 'Just', 1)  # type: _coconut_matched_fields  #118 (line in Coconut source)
                    _coconut_match_set_name_join = _coconut_match_temp_7  #118 (line in Coconut source)
                    if (_coconut_match_temp_8 is not None) and (_coconut_match_temp_9 is not None):  #118 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_8[0]  #118 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_9[0]  #118 (line in Coconut source)
                        if not _coconut_match_kwargs:  #118 (line in Coconut source)
                            _coconut_match_check_0 = True  #118 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_8 is None:  #118 (line in Coconut source)
                        _coconut_match_check_0 = None  #118 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_5, Just, 'Just', 1, ())  #118 (line in Coconut source)
            if _coconut_match_check_0:  #118 (line in Coconut source)
                x = _coconut_match_set_name_x  #118 (line in Coconut source)
                y = _coconut_match_set_name_y  #118 (line in Coconut source)
                join = _coconut_match_set_name_join  #118 (line in Coconut source)

                return _coconut_tail_call_of(Just)(join(x, y))  #118 (line in Coconut source)

        if not _coconut_match_check_0:  #119 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #119 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("y" not in _coconut_match_kwargs):  #119 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #119 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_args[1]  #119 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #119 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #119 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #119 (line in Coconut source)
                        if not _coconut_match_kwargs:  #119 (line in Coconut source)
                            _coconut_match_check_0 = True  #119 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #119 (line in Coconut source)
                        _coconut_match_check_0 = None  #119 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_10, Nothing, 'Nothing', 0, ())  #119 (line in Coconut source)
            if _coconut_match_check_0:  #119 (line in Coconut source)
                y = _coconut_match_set_name_y  #119 (line in Coconut source)

                return y  #119 (line in Coconut source)

        if not _coconut_match_check_0:  #120 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #120 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("x" not in _coconut_match_kwargs):  #120 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #120 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1]  #120 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #120 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #120 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #120 (line in Coconut source)
                        if not _coconut_match_kwargs:  #120 (line in Coconut source)
                            _coconut_match_check_0 = True  #120 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_13 is None:  #120 (line in Coconut source)
                        _coconut_match_check_0 = None  #120 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_12, Nothing, 'Nothing', 0, ())  #120 (line in Coconut source)
            if _coconut_match_check_0:  #120 (line in Coconut source)
                x = _coconut_match_set_name_x  #120 (line in Coconut source)

                return x  #120 (line in Coconut source)



        if not _coconut_match_check_0:  #115 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _both', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #115 (line in Coconut source)




def asError(err: _coconut.typing.Union[GQLError, str]) -> GQLError:  #123 (line in Coconut source)
    return err if (_coconut.isinstance)(err, GQLError) else GQLError(err)  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asError)  #123 (line in Coconut source)


@_coconut_tco  #127 (line in Coconut source)
def internal(err: _coconut.typing.Union[GQLError, str]) -> GQLError:  #127 (line in Coconut source)
    """
    internal :: GQLError -> GQLError
    -- an error that isn't the request's fault
    """  #131 (line in Coconut source)
    return _coconut_tail_call_of(asError(err)._replace)(errorType=Just(Internal()))  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(internal)  #127 (line in Coconut source)


@_coconut_tco  #135 (line in Coconut source)
def isInternal(err: GQLError) -> bool:  #135 (line in Coconut source)
    """
    isInternal :: GQLError -> Bool
    """  #138 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(False, (_coconut_complex_partial(isinstance, {1: Internal}, 2, ())), err.errorType)  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isInternal)  #135 (line in Coconut source)


@_coconut_tco  #142 (line in Coconut source)
def custom(err: _coconut.typing.Union[GQLError, str], name: str) -> GQLError:  #142 (line in Coconut source)
    """
    custom :: GQLError -> Text -> GQLError
    -- an error of a type of your own
    """  #146 (line in Coconut source)
    return _coconut_tail_call_of(asError(err)._replace)(errorType=Just(Custom(name)))  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(custom)  #142 (line in Coconut source)


@_coconut_tco  #150 (line in Coconut source)
def isCustom(err: GQLError) -> bool:  #150 (line in Coconut source)
    """
    isCustom :: GQLError -> Bool
    """  #153 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(False, (_coconut_complex_partial(isinstance, {1: Custom}, 2, ())), err.errorType)  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isCustom)  #150 (line in Coconut source)


@_coconut_tco  #157 (line in Coconut source)
def getCustomErrorType(err: GQLError) -> Maybe[str]:  #157 (line in Coconut source)
    """
    getCustomErrorType :: GQLError -> Maybe Text
    """  #160 (line in Coconut source)
    _coconut_case_match_to_2 = err.errorType  #161 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #162 (line in Coconut source)
    if TYPE_CHECKING:  #162 (line in Coconut source)
        _coconut_match_set_name_name = _coconut.unmatched  #162 (line in Coconut source)
        name = _coconut.unmatched  #162 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #162 (line in Coconut source)
        _coconut_match_temp_14 = _coconut_match_fields(_coconut_case_match_to_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #162 (line in Coconut source)
        if _coconut_match_temp_14 is not None:  #162 (line in Coconut source)
            _coconut_match_temp_15 = _coconut_match_temp_14[0]  #162 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_15, Custom):  #162 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_temp_15 if _coconut_type(_coconut_match_temp_15) is Custom and _coconut.len(_coconut_match_temp_15) == 1 else _coconut_match_data_fields(_coconut_match_temp_15, Custom, 'Custom', 1)  #162 (line in Coconut source)
                if _coconut_match_temp_16 is not None:  #162 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_16[0]  #162 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #162 (line in Coconut source)
    if _coconut_case_match_check_2:  #162 (line in Coconut source)
        name = _coconut_match_set_name_name  #162 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #162 (line in Coconut source)
        return _coconut_tail_call_of(Just)(name)  #162 (line in Coconut source)
    return nothing  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getCustomErrorType)  #157 (line in Coconut source)


@_coconut_tco  #166 (line in Coconut source)
def at(err: _coconut.typing.Union[GQLError, str], position: Position) -> GQLError:  #166 (line in Coconut source)
    """
    at :: GQLError -> Position -> GQLError
    """  #169 (line in Coconut source)
    return _coconut_tail_call_of(atPositions)(err, [position,])  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(at)  #166 (line in Coconut source)


@_coconut_tco  #173 (line in Coconut source)
def atPositions(err: _coconut.typing.Union[GQLError, str], positions: _coconut.typing.Iterable[Position]) -> GQLError:  #173 (line in Coconut source)
    """
    atPositions :: Foldable t => GQLError -> t Position -> GQLError
    """  #176 (line in Coconut source)
    _coconut_where_found_0 = asError(err)  #182 (line in Coconut source)
    _coconut_where_places_0 = list(positions)  #183 (line in Coconut source)


    if _coconut_where_places_0:  #178 (line in Coconut source)
        return _coconut_tail_call_of(_coconut_where_found_0._replace)(locations=Just([*maybe((), ident, _coconut_where_found_0.locations), *_coconut_where_places_0]))  #178 (line in Coconut source)
    return _coconut_where_found_0  #178 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(atPositions)  #173 (line in Coconut source)


@_coconut_tco  #186 (line in Coconut source)
def withPath(err: _coconut.typing.Union[GQLError, str], path: _coconut.typing.Sequence[(_coconut.typing.Union[str, int])]) -> GQLError:  #186 (line in Coconut source)
    """
    withPath :: GQLError -> [PropName] -> GQLError
    """  #189 (line in Coconut source)
    if path:  #190 (line in Coconut source)
        return _coconut_tail_call_of(asError(err)._replace)(path=Just(path))  #190 (line in Coconut source)
    return _coconut_tail_call_of(asError)(err)  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withPath)  #186 (line in Coconut source)


@_coconut_tco  #193 (line in Coconut source)
def withExtensions(err: _coconut.typing.Union[GQLError, str], extensions: T.Mapping[str, T.Any]) -> GQLError:  #193 (line in Coconut source)
    """
    withExtensions :: GQLError -> Map Text Value -> GQLError
    """  #196 (line in Coconut source)
    return _coconut_tail_call_of(asError(err)._replace)(  #197 (line in Coconut source)
        extensions=Just(frozendict({k: toJSON(x) for k, x in extensions.items()})))  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withExtensions)  #193 (line in Coconut source)


def quoted(name: str) -> str:  #202 (line in Coconut source)
    """A name in a message."""  #203 (line in Coconut source)
    return f'"{name}"'  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(quoted)  #202 (line in Coconut source)


def manyQuoted(names: _coconut.typing.Iterable[str]) -> str:  #207 (line in Coconut source)
    return ", ".join(map(quoted, names))  #207 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(manyQuoted)  #207 (line in Coconut source)


@_coconut_tco  #210 (line in Coconut source)
def renderGQLErrors(errors: _coconut.typing.Iterable[GQLError]) -> str:  #210 (line in Coconut source)
    """
    renderGQLErrors :: GQLErrors -> String
    """  #213 (line in Coconut source)
    return _coconut_tail_call_of(encode(list(errors)).decode)("utf-8")  #214 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderGQLErrors)  #210 (line in Coconut source)


__all__ = [  #217 (line in Coconut source)
    "asError",  #218 (line in Coconut source)
    "at",  #219 (line in Coconut source)
    "atPositions",  #220 (line in Coconut source)
    "custom",  #221 (line in Coconut source)
    "Custom",  #222 (line in Coconut source)
    "ErrorType",  #223 (line in Coconut source)
    "getCustomErrorType",  #224 (line in Coconut source)
    "GQLError",  #225 (line in Coconut source)
    "internal",  #226 (line in Coconut source)
    "isCustom",  #227 (line in Coconut source)
    "isInternal",  #228 (line in Coconut source)
    "manyQuoted",  #229 (line in Coconut source)
    "Position",  #230 (line in Coconut source)
    "quoted",  #231 (line in Coconut source)
    "Ref",  #232 (line in Coconut source)
    "renderGQLErrors",  #233 (line in Coconut source)
    "withExtensions",  #234 (line in Coconut source)
    "withPath"]  #235 (line in Coconut source)
