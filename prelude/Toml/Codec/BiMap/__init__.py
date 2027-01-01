#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x29efd402

# Compiled with Coconut version 3.4.0-post_dev138
# This file was compiled from ../../../../prelude-source/Toml/Codec/BiMap/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Toml.Codec.BiMap (the tomland package): conversions that go both ways, either
of which can fail. andThen (Haskell's >>>) goes on from one to another:

    _Text                            # between a str and a Value
    _EnumBoundedText(Color) `andThen` _Text
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev138', '39', True)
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



if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #9 (line in Coconut source)

from prelude.base.classes import bind  #11 (line in Coconut source)
from prelude.base.show import show  #12 (line in Coconut source)
from prelude.base.types import Either  #13 (line in Coconut source)
from prelude.base.types import Left  #13 (line in Coconut source)
from prelude.base.types import Right  #13 (line in Coconut source)
from prelude.Data.Either.Extra import mapLeft  #14 (line in Coconut source)
from prelude.Toml.Type.AnyValue import TomlMatchError  #15 (line in Coconut source)
from prelude.Toml.Type.Value import AnyValue  #16 (line in Coconut source)
from prelude.Toml.Type.Value import Value  #16 (line in Coconut source)


_coconut_typevar_E_0 = _coconut.typing.TypeVar("_coconut_typevar_E_0", infer_variance=True)  #19 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #19 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #19 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #27 (line in Coconut source)
if TYPE_CHECKING:  #19 (line in Coconut source)
    class _coconut_data_fields_BiMap(_coconut.typing.Tuple['_coconut.typing.Callable[[_coconut_typevar_A_0], Either[_coconut_typevar_E_0, _coconut_typevar_B_0]]', '_coconut.typing.Callable[[_coconut_typevar_B_0], Either[_coconut_typevar_E_0, _coconut_typevar_A_0]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_E_0, _coconut_typevar_A_0, _coconut_typevar_B_0]):  #19 (line in Coconut source)
        __match_args__ = ('forward', 'backward')  #19 (line in Coconut source)
        def __new__(cls, forward: '_coconut.typing.Callable[[_coconut_typevar_A_0], Either[_coconut_typevar_E_0, _coconut_typevar_B_0]]', backward: '_coconut.typing.Callable[[_coconut_typevar_B_0], Either[_coconut_typevar_E_0, _coconut_typevar_A_0]]'):  #19 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #19 (line in Coconut source)
        @_coconut.property  #19 (line in Coconut source)
        def forward(self) -> '_coconut.typing.Callable[[_coconut_typevar_A_0], Either[_coconut_typevar_E_0, _coconut_typevar_B_0]]':  #19 (line in Coconut source)
            raise _coconut.NotImplementedError()  #19 (line in Coconut source)
        @_coconut.property  #19 (line in Coconut source)
        def backward(self) -> '_coconut.typing.Callable[[_coconut_typevar_B_0], Either[_coconut_typevar_E_0, _coconut_typevar_A_0]]':  #19 (line in Coconut source)
            raise _coconut.NotImplementedError()  #19 (line in Coconut source)
else:  #19 (line in Coconut source)
    class _coconut_data_fields_BiMap(_coconut.NamedTuple("BiMap", [("forward", '_coconut.typing.Callable[[_coconut_typevar_A_0], Either[_coconut_typevar_E_0, _coconut_typevar_B_0]]'), ("backward", '_coconut.typing.Callable[[_coconut_typevar_B_0], Either[_coconut_typevar_E_0, _coconut_typevar_A_0]]')]), _coconut.typing.Generic[_coconut_typevar_E_0, _coconut_typevar_A_0, _coconut_typevar_B_0]):  #19 (line in Coconut source)
        __slots__ = ()  #19 (line in Coconut source)
class BiMap(_coconut_data_fields_BiMap[_coconut_typevar_E_0, _coconut_typevar_A_0, _coconut_typevar_B_0], _coconut.typing.Generic[_coconut_typevar_E_0, _coconut_typevar_A_0, _coconut_typevar_B_0]):  #19 (line in Coconut source)
    """
    data BiMap e a b = BiMap {forward :: a -> Either e b, backward :: b -> Either e a}
    -- a Category
    """  #23 (line in Coconut source)
    __slots__ = ()  #19 (line in Coconut source)
    _coconut_is_data = True  #19 (line in Coconut source)
    __match_args__ = ('forward', 'backward')  #19 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #19 (line in Coconut source)
    def __eq__(self, other):  #19 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #19 (line in Coconut source)
    def __hash__(self):  #19 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #19 (line in Coconut source)
    if not TYPE_CHECKING:  #19 (line in Coconut source)
        forward: _coconut.typing.Callable[[_coconut_typevar_A_0], Either[_coconut_typevar_E_0, _coconut_typevar_B_0]]  #19 (line in Coconut source)
        backward: _coconut.typing.Callable[[_coconut_typevar_B_0], Either[_coconut_typevar_E_0, _coconut_typevar_A_0]]  #19 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #19 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #19 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #19 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #19 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #19 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (forward, backward,) = _coconut.data_field_getters(2)  #19 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #19 (line in Coconut source)

    @staticmethod  #24 (line in Coconut source)
    def __id__() -> BiMap[T.Any, T.Any, T.Any]:  #25 (line in Coconut source)
        return BiMap(Right, Right)  #25 (line in Coconut source)


    def __andThen__(self, other: BiMap[_coconut_typevar_E_0, _coconut_typevar_B_0, _coconut_typevar_C_0]) -> BiMap[_coconut_typevar_E_0, _coconut_typevar_A_0, _coconut_typevar_C_0]:  #27 (line in Coconut source)
        return BiMap(  #28 (line in Coconut source)
            lambda x: bind(T.cast(T.Any, self.forward(x)), other.forward),  #29 (line in Coconut source)
            lambda y: bind(T.cast(T.Any, other.backward(y)), self.backward))  #30 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('forward', 'backward'))  #28 (line in Coconut source)

_coconut_typevar_E_1 = _coconut.typing.TypeVar("_coconut_typevar_E_1", infer_variance=True)  #34 (line in Coconut source)
_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #34 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #34 (line in Coconut source)

def invert(b: BiMap[_coconut_typevar_E_1, _coconut_typevar_A_1, _coconut_typevar_B_1]) -> BiMap[_coconut_typevar_E_1, _coconut_typevar_B_1, _coconut_typevar_A_1]:  #34 (line in Coconut source)
    """
    invert :: BiMap e a b -> BiMap e b a
    """  #37 (line in Coconut source)
    return BiMap(b.backward, b.forward)  #38 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(invert)  #34 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #41 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #41 (line in Coconut source)

def iso(f: _coconut.typing.Callable[[_coconut_typevar_A_2], _coconut_typevar_B_2], g: _coconut.typing.Callable[[_coconut_typevar_B_2], _coconut_typevar_A_2]) -> BiMap[T.Any, _coconut_typevar_A_2, _coconut_typevar_B_2]:  #41 (line in Coconut source)
    """
    iso :: (a -> b) -> (b -> a) -> BiMap e a b
    """  #44 (line in Coconut source)
    return BiMap(_coconut_base_compose(f, (Right, 0, False)), _coconut_base_compose(g, (Right, 0, False)))  #45 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iso)  #41 (line in Coconut source)


_coconut_typevar_E_2 = _coconut.typing.TypeVar("_coconut_typevar_E_2", infer_variance=True)  #48 (line in Coconut source)
_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #48 (line in Coconut source)
_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #48 (line in Coconut source)

def prism(review: _coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_S_0], preview: _coconut.typing.Callable[[_coconut_typevar_S_0], Either[_coconut_typevar_E_2, _coconut_typevar_A_3]]) -> BiMap[_coconut_typevar_E_2, _coconut_typevar_S_0, _coconut_typevar_A_3]:  #48 (line in Coconut source)
    """
    prism :: (field -> object) -> (object -> Either error field) -> BiMap error object field
    """  #51 (line in Coconut source)
    return BiMap(preview, _coconut_base_compose(review, (Right, 0, False)))  #52 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prism)  #48 (line in Coconut source)


class _coconut_union_TomlBiMapError(_coconut.union_base):  #55 (line in Coconut source)
    """
    data TomlBiMapError = WrongConstructor Text Text | WrongValue MatchError | ArbitraryError Text
    """  #58 (line in Coconut source)
    __slots__ = ()  #55 (line in Coconut source)
    if TYPE_CHECKING:  #55 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[WrongConstructor], _coconut.typing.Type[WrongValue], _coconut.typing.Type[ArbitraryError]], ...]]'  #55 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_TomlBiMapError]]'  #55 (line in Coconut source)
    else:  #55 (line in Coconut source)
        _coconut_union_variants = ('WrongConstructor', 'WrongValue', 'ArbitraryError')  #55 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_TomlBiMapError = _coconut.class_named(_coconut_py_str('TomlBiMapError'))(_coconut_union_TomlBiMapError)  #55 (line in Coconut source)
class WrongConstructor(_coconut_union_TomlBiMapError, _coconut.NamedTuple("WrongConstructor", [("expected", 'str'), ("actual", 'str')]), _coconut.union_variant):  #59 (line in Coconut source)
    __slots__ = ()  #59 (line in Coconut source)
    _coconut_is_data = True  #59 (line in Coconut source)
    __match_args__ = ('expected', 'actual')  #59 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #59 (line in Coconut source)
    def __eq__(self, other):  #59 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #59 (line in Coconut source)
    def __hash__(self):  #59 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #59 (line in Coconut source)
    if not TYPE_CHECKING:  #59 (line in Coconut source)
        expected: str  #59 (line in Coconut source)
        actual: str  #59 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #59 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #59 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #59 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #59 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #59 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (expected, actual,) = _coconut.data_field_getters(2)  #59 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #59 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('expected', 'actual'))  #59 (line in Coconut source)
class WrongValue(_coconut_union_TomlBiMapError, _coconut.NamedTuple("WrongValue", [("error", 'TomlMatchError')]), _coconut.union_variant):  #60 (line in Coconut source)
    __slots__ = ()  #60 (line in Coconut source)
    _coconut_is_data = True  #60 (line in Coconut source)
    __match_args__ = ('error',)  #60 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #60 (line in Coconut source)
    def __eq__(self, other):  #60 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #60 (line in Coconut source)
    def __hash__(self):  #60 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #60 (line in Coconut source)
    if not TYPE_CHECKING:  #60 (line in Coconut source)
        error: TomlMatchError  #60 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #60 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #60 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #60 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #60 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #60 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (error,) = _coconut.data_field_getters(1)  #60 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #60 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('error',))  #60 (line in Coconut source)
class ArbitraryError(_coconut_union_TomlBiMapError, _coconut.NamedTuple("ArbitraryError", [("message", 'str')]), _coconut.union_variant):  #61 (line in Coconut source)
    __slots__ = ()  #61 (line in Coconut source)
    _coconut_is_data = True  #61 (line in Coconut source)
    __match_args__ = ('message',)  #61 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #61 (line in Coconut source)
    def __eq__(self, other):  #61 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #61 (line in Coconut source)
    def __hash__(self):  #61 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #61 (line in Coconut source)
    if not TYPE_CHECKING:  #61 (line in Coconut source)
        message: str  #61 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #61 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #61 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #61 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #61 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #61 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (message,) = _coconut.data_field_getters(1)  #61 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #61 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('message',))  #61 (line in Coconut source)


#: type TomlBiMap = BiMap TomlBiMapError
if TYPE_CHECKING:  #55 (line in Coconut source)
    TomlBiMapError: _coconut.typing.TypeAlias = WrongConstructor | WrongValue | ArbitraryError  #55 (line in Coconut source)
else:  #55 (line in Coconut source)
    _coconut_union_TomlBiMapError.__union_variants__ = (WrongConstructor, WrongValue, ArbitraryError)  #55 (line in Coconut source)
    _coconut_union_TomlBiMapError.__union__ = _coconut_union_TomlBiMapError  #55 (line in Coconut source)
    TomlBiMapError = _coconut_union_TomlBiMapError  #55 (line in Coconut source)

_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #65 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #65 (line in Coconut source)
if TYPE_CHECKING:  #65 (line in Coconut source)
    TomlBiMap = _coconut.TypeAliasType("TomlBiMap", 'BiMap[TomlBiMapError, _coconut_typevar_A_4, _coconut_typevar_B_3]', type_params=(_coconut_typevar_A_4, _coconut_typevar_B_3,))  # type: _coconut.typing.TypeAlias  #65 (line in Coconut source)
else:  #65 (line in Coconut source)
    TomlBiMap = _coconut_type_alias('TomlBiMap', 'BiMap[TomlBiMapError, _coconut_typevar_A_4, _coconut_typevar_B_3]', _coconut.globals(), None, None, (_coconut_typevar_A_4, _coconut_typevar_B_3,))  #65 (line in Coconut source)



if TYPE_CHECKING:  #68 (line in Coconut source)
    @_coconut_tco  #68 (line in Coconut source)
    def prettyBiMapError(e: TomlBiMapError) -> str:  #68 (line in Coconut source)
        """
    prettyBiMapError :: TomlBiMapError -> Text
    """  #68 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #68 (line in Coconut source)
            if _coconut.isinstance(e, ArbitraryError) or _coconut.isinstance(e, WrongConstructor):  #68 (line in Coconut source)
                pass  #68 (line in Coconut source)
            elif _coconut.isinstance(e, WrongValue):  #68 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = e[0]  #68 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(TomlMatchError, 2)[0] or TomlMatchError):  #68 (line in Coconut source)
                    pass  #68 (line in Coconut source)
                else:  #68 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #68 (line in Coconut source)
            else:  #68 (line in Coconut source)
                _coconut.match_must_be_total(e)  #68 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, TomlMatchError, 'TomlMatchError', 2)  # type: _coconut_matched_fields  #74 (line in Coconut source)
        if _coconut.isinstance(e, ArbitraryError):  #73 (line in Coconut source)
            message = e.message  #73 (line in Coconut source)
            return message  #73 (line in Coconut source)
        if _coconut.isinstance(e, WrongValue) and _coconut.isinstance(e.error, TomlMatchError) and _coconut.bool():  #74 (line in Coconut source)
            _coconut_case_expected_0 = _coconut.data_fields_tuple(_coconut.fields_of(TomlMatchError)(e.error))[0]  #74 (line in Coconut source)
            _coconut_case_actual_0 = _coconut.data_fields_tuple(_coconut.fields_of(TomlMatchError)(e.error))[1]  #74 (line in Coconut source)
            return prettyBiMapError(  #74 (line in Coconut source)
                WrongConstructor(show(_coconut_case_expected_0), show(_coconut_case_actual_0)))  #75 (line in Coconut source)
        if _coconut.isinstance(e, WrongConstructor):  #77 (line in Coconut source)
            _coconut_case_expected_1 = e.expected  #77 (line in Coconut source)
            _coconut_case_actual_1 = e.actual  #77 (line in Coconut source)
            return f"Invalid constructor\n  * Expected: {_coconut_case_expected_1}\n  * Actual:   {_coconut_case_actual_1}\n"  #78 (line in Coconut source)


        raise _coconut.NotImplementedError  #68 (line in Coconut source)
else:  #68 (line in Coconut source)
    @_coconut_tco  #68 (line in Coconut source)
    @_coconut_match_params('1 e', {"e": 'TomlBiMapError', "return": 'str'})  #68 (line in Coconut source)
    def prettyBiMapError(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #68 (line in Coconut source)
        """
    prettyBiMapError :: TomlBiMapError -> Text
    """  #68 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #68 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #68 (line in Coconut source)
        while True:  #68 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #68 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #68 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #68 (line in Coconut source)
            if not _coconut_match_check_0:  #73 (line in Coconut source)
                if _coconut_match_args_len == 1:  #73 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #73 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, ArbitraryError):  #73 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is ArbitraryError and _coconut.len(_coconut_match_temp_0) == 1 else _coconut_match_data_fields(_coconut_match_temp_0, ArbitraryError, 'ArbitraryError', 1)  #73 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #73 (line in Coconut source)
                            _coconut_match_set_name_message = _coconut_match_temp_1[0]  #73 (line in Coconut source)
                            if not _coconut_match_kwargs:  #73 (line in Coconut source)
                                _coconut_match_check_0 = True  #73 (line in Coconut source)
                if _coconut_match_check_0:  #73 (line in Coconut source)
                    message = _coconut_match_set_name_message  #73 (line in Coconut source)

                    return message  #73 (line in Coconut source)

            if not _coconut_match_check_0:  #74 (line in Coconut source)
                if _coconut_match_args_len == 1:  #74 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #74 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, WrongValue):  #74 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is WrongValue and _coconut.len(_coconut_match_temp_2) == 1 else _coconut_match_data_fields(_coconut_match_temp_2, WrongValue, 'WrongValue', 1)  #74 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #74 (line in Coconut source)
                            _coconut_match_temp_4 = _coconut_match_temp_3[0]  #74 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_4, TomlMatchError if TYPE_CHECKING or _coconut_type(TomlMatchError) is _coconut_type else _coconut_checkable(TomlMatchError)):  #74 (line in Coconut source)
                                _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, TomlMatchError, 'TomlMatchError', 2)  # type: _coconut_matched_fields  #74 (line in Coconut source)
                                if _coconut_match_temp_5 is not None:  #74 (line in Coconut source)
                                    _coconut_match_set_name_expected = _coconut_match_temp_5[0]  #74 (line in Coconut source)
                                    _coconut_match_set_name_actual = _coconut_match_temp_5[1]  #74 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #74 (line in Coconut source)
                                        _coconut_match_check_0 = True  #74 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #74 (line in Coconut source)
                                    _coconut_match_check_0 = None  #74 (line in Coconut source)
                                    _coconut_match_left_out_0 = (_coconut_match_temp_4, TomlMatchError, 'TomlMatchError', 2, ())  #74 (line in Coconut source)
                if _coconut_match_check_0:  #74 (line in Coconut source)
                    expected = _coconut_match_set_name_expected  #74 (line in Coconut source)
                    actual = _coconut_match_set_name_actual  #74 (line in Coconut source)

                    try:  #74 (line in Coconut source)
                        _coconut_tre_check_0 = prettyBiMapError is _coconut_recursive_func_0  #74 (line in Coconut source)
                    except _coconut.NameError:  #74 (line in Coconut source)
                        _coconut_tre_check_0 = False  #74 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #74 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(  #74 (line in Coconut source)
                            WrongConstructor(show(expected), show(actual)))  #75 (line in Coconut source)
                        continue  #74 (line in Coconut source)
                    else:  #74 (line in Coconut source)
                        return _coconut_tail_call_of(prettyBiMapError)(  #74 (line in Coconut source)
                            WrongConstructor(show(expected), show(actual)))  #75 (line in Coconut source)


            if not _coconut_match_check_0:  #77 (line in Coconut source)
                if _coconut_match_args_len == 1:  #77 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0]  #77 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_6, WrongConstructor):  #77 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is WrongConstructor and _coconut.len(_coconut_match_temp_6) == 2 else _coconut_match_data_fields(_coconut_match_temp_6, WrongConstructor, 'WrongConstructor', 2)  #77 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #77 (line in Coconut source)
                            _coconut_match_set_name_expected = _coconut_match_temp_7[0]  #77 (line in Coconut source)
                            _coconut_match_set_name_actual = _coconut_match_temp_7[1]  #77 (line in Coconut source)
                            if not _coconut_match_kwargs:  #77 (line in Coconut source)
                                _coconut_match_check_0 = True  #77 (line in Coconut source)
                if _coconut_match_check_0:  #77 (line in Coconut source)
                    expected = _coconut_match_set_name_expected  #77 (line in Coconut source)
                    actual = _coconut_match_set_name_actual  #77 (line in Coconut source)

                    return f"Invalid constructor\n  * Expected: {expected}\n  * Actual:   {actual}\n"  #78 (line in Coconut source)



            if not _coconut_match_check_0:  #68 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def prettyBiMapError', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #68 (line in Coconut source)
            return None  #68 (line in Coconut source)

    _coconut_recursive_func_0 = prettyBiMapError  #68 (line in Coconut source)



@_coconut_tco  #81 (line in Coconut source)
def wrongConstructor(name: str, x: T.Any) -> Either[TomlBiMapError, T.Any]:  #81 (line in Coconut source)
    """
    wrongConstructor :: Show a => Text -> a -> Either TomlBiMapError b
    """  #84 (line in Coconut source)
    return _coconut_tail_call_of(Left)(WrongConstructor(name, show(x)))  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(wrongConstructor)  #81 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #88 (line in Coconut source)

def mkAnyValueBiMap(  #88 (line in Coconut source)
    matchValue: _coconut.typing.Callable[[Value], Either[TomlMatchError, _coconut_typevar_A_5]],  #89 (line in Coconut source)
    make: _coconut.typing.Callable[[_coconut_typevar_A_5], Value]  #90 (line in Coconut source)
    ) -> TomlBiMap[_coconut_typevar_A_5, AnyValue]:  #91 (line in Coconut source)
    """
    mkAnyValueBiMap :: (forall t. Value t -> Either MatchError a) -> (a -> Value tag) -> TomlBiMap a AnyValue
    """  #94 (line in Coconut source)
    return BiMap(_coconut_base_compose(make, (Right, 0, False)), lambda v: mapLeft(WrongValue, matchValue(v)))  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkAnyValueBiMap)  #88 (line in Coconut source)


__all__ = [  #98 (line in Coconut source)
    "BiMap",  #99 (line in Coconut source)
    "invert",  #100 (line in Coconut source)
    "iso",  #101 (line in Coconut source)
    "prism",  #102 (line in Coconut source)
    "TomlBiMapError",  #103 (line in Coconut source)
    "prettyBiMapError",  #104 (line in Coconut source)
    "wrongConstructor",  #105 (line in Coconut source)
    "mkAnyValueBiMap",  #106 (line in Coconut source)
    "TomlBiMap",  #107 (line in Coconut source)
    "WrongConstructor",  #108 (line in Coconut source)
    "WrongValue",  #109 (line in Coconut source)
    "ArbitraryError"]  #110 (line in Coconut source)
