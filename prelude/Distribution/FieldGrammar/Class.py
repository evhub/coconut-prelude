#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xab425f68

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Distribution/FieldGrammar/Class.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Distribution.FieldGrammar.Class: descriptions of fields, which both reading
them and writing them go by.

    data Person(name: str, mail: Maybe[str], friends: str[])

    person: FieldGrammar[Person] = record(
        Person,
        name=uniqueField("name", Token),
        mail=optionalField("e-mail", Token),
        friends=monoidalField("friends", alaList(CommaFSep, Token)),
    )

In Haskell, a grammar is an applicative functor, whose every field has a lens
that finds it in the record. Here, record puts each part's value in the field
that it's named for, and finds it there again when it's written.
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



if TYPE_CHECKING:  #19 (line in Coconut source)
    import typing as T  #19 (line in Coconut source)
else:  #19 (line in Coconut source)
    try:  #19 (line in Coconut source)
        T = _coconut.typing  #19 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #19 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #19 (line in Coconut source)

from prelude.Distribution.CabalSpecVersion import CabalSpecVersion  #21 (line in Coconut source)
from prelude.Distribution.FieldGrammar.Newtypes import Codec  #22 (line in Coconut source)
from prelude.Distribution.FieldGrammar.Newtypes import codecOf  #22 (line in Coconut source)
from prelude.base.types import Maybe  #23 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #26 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #69 (line in Coconut source)
if TYPE_CHECKING:  #26 (line in Coconut source)
    class _coconut_type_first_FieldGrammar(_coconut.type_first['FieldGrammar']): pass  # pyright: ignore[reportMissingTypeArgument]  #26 (line in Coconut source)
class _coconut_union_FieldGrammar(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_0]):  #26 (line in Coconut source)
    """
    class FieldGrammar c g | g -> c
    -- (Haskell's g s a; what it's written from is the value itself here)
    """  #30 (line in Coconut source)

    __slots__ = ()  #26 (line in Coconut source)
    if TYPE_CHECKING:  #26 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_FieldGrammar[_coconut.typing.Any]], ...]]'  #26 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_FieldGrammar[_coconut.typing.Any]]]'  #26 (line in Coconut source)
    else:  #26 (line in Coconut source)
        _coconut_union_variants = ('_Unique', '_Boolean', '_Optional', '_OptionalDef', '_FreeText', '_FreeTextDef', '_Monoidal', '_Prefixed', '_Known', '_Hidden', '_Available', '_Deprecated', '_Removed', '_Record', '_Joined', '_Mapped', '_Constant')  #26 (line in Coconut source)

    def __fmap__(self: _coconut.typing.Union[_Unique[_coconut_typevar_A_0], _Boolean[_coconut_typevar_A_0], _Optional[_coconut_typevar_A_0], _OptionalDef[_coconut_typevar_A_0], _FreeText[_coconut_typevar_A_0], _FreeTextDef[_coconut_typevar_A_0], _Monoidal[_coconut_typevar_A_0], _Prefixed[_coconut_typevar_A_0], _Known[_coconut_typevar_A_0], _Hidden[_coconut_typevar_A_0], _Available[_coconut_typevar_A_0], _Deprecated[_coconut_typevar_A_0], _Removed[_coconut_typevar_A_0], _Record[_coconut_typevar_A_0], _Joined[_coconut_typevar_A_0], _Mapped[_coconut_typevar_A_0], _Constant[_coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> FieldGrammar[_coconut_typevar_B_0]:  # pyright: ignore[reportGeneralTypeIssues]  #69 (line in Coconut source)
        """
            Changes a value that's read, which has to be written as it is.
            """  #72 (line in Coconut source)
        return _Mapped(func, self)  #73 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #26 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_FieldGrammar = _coconut.class_named(_coconut_py_str('FieldGrammar'))(_coconut_union_FieldGrammar)  #26 (line in Coconut source)
if TYPE_CHECKING:  #32 (line in Coconut source)
    class _coconut_data_tuple__Unique(_coconut.typing.Tuple['str', 'Codec[T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #32 (line in Coconut source)
        pass  #32 (line in Coconut source)
    class _coconut_data_fields__Unique(_coconut_type_first_FieldGrammar, _coconut_data_tuple__Unique[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #32 (line in Coconut source)
        __match_args__ = ('name', 'codec')  #32 (line in Coconut source)
        def __new__(cls, name: 'str', codec: 'Codec[T.Any]') -> '_Unique[_coconut.typing.Any]':  #32 (line in Coconut source)
            raise _coconut.NotImplementedError()  #32 (line in Coconut source)
        @_coconut.property  #32 (line in Coconut source)
        def name(self) -> 'str':  #32 (line in Coconut source)
            raise _coconut.NotImplementedError()  #32 (line in Coconut source)
        @_coconut.property  #32 (line in Coconut source)
        def codec(self) -> 'Codec[T.Any]':  #32 (line in Coconut source)
            raise _coconut.NotImplementedError()  #32 (line in Coconut source)
else:  #32 (line in Coconut source)
    class _coconut_data_fields__Unique(_coconut.NamedTuple("_Unique", [("name", 'str'), ("codec", 'Codec[T.Any]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #32 (line in Coconut source)
        __slots__ = ()  #32 (line in Coconut source)
class _Unique(_coconut_union_FieldGrammar[_coconut_typevar_A_0], _coconut_data_fields__Unique[_coconut_typevar_A_0], _coconut.union_variant):  #32 (line in Coconut source)
    __slots__ = ()  #32 (line in Coconut source)
    _coconut_is_data = True  #32 (line in Coconut source)
    __match_args__ = ('name', 'codec')  #32 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #32 (line in Coconut source)
    def __eq__(self, other):  #32 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #32 (line in Coconut source)
    def __hash__(self):  #32 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #32 (line in Coconut source)
    if not TYPE_CHECKING:  #32 (line in Coconut source)
        name: str  #32 (line in Coconut source)
        codec: Codec[T.Any]  #32 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #32 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #32 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #32 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #32 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #32 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #32 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, codec,) = _coconut.data_field_getters(2)  #32 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #32 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'codec'))  #32 (line in Coconut source)
if TYPE_CHECKING:  #33 (line in Coconut source)
    class _coconut_data_tuple__Boolean(_coconut.typing.Tuple['str', 'bool'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #33 (line in Coconut source)
        pass  #33 (line in Coconut source)
    class _coconut_data_fields__Boolean(_coconut_type_first_FieldGrammar, _coconut_data_tuple__Boolean[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #33 (line in Coconut source)
        __match_args__ = ('name', 'default')  #33 (line in Coconut source)
        def __new__(cls, name: 'str', default: 'bool') -> '_Boolean[_coconut.typing.Any]':  #33 (line in Coconut source)
            raise _coconut.NotImplementedError()  #33 (line in Coconut source)
        @_coconut.property  #33 (line in Coconut source)
        def name(self) -> 'str':  #33 (line in Coconut source)
            raise _coconut.NotImplementedError()  #33 (line in Coconut source)
        @_coconut.property  #33 (line in Coconut source)
        def default(self) -> 'bool':  #33 (line in Coconut source)
            raise _coconut.NotImplementedError()  #33 (line in Coconut source)
else:  #33 (line in Coconut source)
    class _coconut_data_fields__Boolean(_coconut.NamedTuple("_Boolean", [("name", 'str'), ("default", 'bool')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #33 (line in Coconut source)
        __slots__ = ()  #33 (line in Coconut source)
class _Boolean(_coconut_union_FieldGrammar[_coconut_typevar_A_0], _coconut_data_fields__Boolean[_coconut_typevar_A_0], _coconut.union_variant):  #33 (line in Coconut source)
    __slots__ = ()  #33 (line in Coconut source)
    _coconut_is_data = True  #33 (line in Coconut source)
    __match_args__ = ('name', 'default')  #33 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #33 (line in Coconut source)
    def __eq__(self, other):  #33 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #33 (line in Coconut source)
    def __hash__(self):  #33 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #33 (line in Coconut source)
    if not TYPE_CHECKING:  #33 (line in Coconut source)
        name: str  #33 (line in Coconut source)
        default: bool  #33 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #33 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #33 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #33 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #33 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #33 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #33 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, default,) = _coconut.data_field_getters(2)  #33 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #33 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'default'))  #33 (line in Coconut source)
if TYPE_CHECKING:  #34 (line in Coconut source)
    class _coconut_data_tuple__Optional(_coconut.typing.Tuple['str', 'Codec[T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #34 (line in Coconut source)
        pass  #34 (line in Coconut source)
    class _coconut_data_fields__Optional(_coconut_type_first_FieldGrammar, _coconut_data_tuple__Optional[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #34 (line in Coconut source)
        __match_args__ = ('name', 'codec')  #34 (line in Coconut source)
        def __new__(cls, name: 'str', codec: 'Codec[T.Any]') -> '_Optional[_coconut.typing.Any]':  #34 (line in Coconut source)
            raise _coconut.NotImplementedError()  #34 (line in Coconut source)
        @_coconut.property  #34 (line in Coconut source)
        def name(self) -> 'str':  #34 (line in Coconut source)
            raise _coconut.NotImplementedError()  #34 (line in Coconut source)
        @_coconut.property  #34 (line in Coconut source)
        def codec(self) -> 'Codec[T.Any]':  #34 (line in Coconut source)
            raise _coconut.NotImplementedError()  #34 (line in Coconut source)
else:  #34 (line in Coconut source)
    class _coconut_data_fields__Optional(_coconut.NamedTuple("_Optional", [("name", 'str'), ("codec", 'Codec[T.Any]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #34 (line in Coconut source)
        __slots__ = ()  #34 (line in Coconut source)
class _Optional(_coconut_union_FieldGrammar[_coconut_typevar_A_0], _coconut_data_fields__Optional[_coconut_typevar_A_0], _coconut.union_variant):  #34 (line in Coconut source)
    __slots__ = ()  #34 (line in Coconut source)
    _coconut_is_data = True  #34 (line in Coconut source)
    __match_args__ = ('name', 'codec')  #34 (line in Coconut source)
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
        codec: Codec[T.Any]  #34 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #34 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #34 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #34 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #34 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #34 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #34 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, codec,) = _coconut.data_field_getters(2)  #34 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #34 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'codec'))  #34 (line in Coconut source)
if TYPE_CHECKING:  #35 (line in Coconut source)
    class _coconut_data_tuple__OptionalDef(_coconut.typing.Tuple['str', 'Codec[T.Any]', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #35 (line in Coconut source)
        pass  #35 (line in Coconut source)
    class _coconut_data_fields__OptionalDef(_coconut_type_first_FieldGrammar, _coconut_data_tuple__OptionalDef[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #35 (line in Coconut source)
        __match_args__ = ('name', 'codec', 'default')  #35 (line in Coconut source)
        def __new__(cls, name: 'str', codec: 'Codec[T.Any]', default: 'T.Any') -> '_OptionalDef[_coconut.typing.Any]':  #35 (line in Coconut source)
            raise _coconut.NotImplementedError()  #35 (line in Coconut source)
        @_coconut.property  #35 (line in Coconut source)
        def name(self) -> 'str':  #35 (line in Coconut source)
            raise _coconut.NotImplementedError()  #35 (line in Coconut source)
        @_coconut.property  #35 (line in Coconut source)
        def codec(self) -> 'Codec[T.Any]':  #35 (line in Coconut source)
            raise _coconut.NotImplementedError()  #35 (line in Coconut source)
        @_coconut.property  #35 (line in Coconut source)
        def default(self) -> 'T.Any':  #35 (line in Coconut source)
            raise _coconut.NotImplementedError()  #35 (line in Coconut source)
else:  #35 (line in Coconut source)
    class _coconut_data_fields__OptionalDef(_coconut.NamedTuple("_OptionalDef", [("name", 'str'), ("codec", 'Codec[T.Any]'), ("default", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #35 (line in Coconut source)
        __slots__ = ()  #35 (line in Coconut source)
class _OptionalDef(_coconut_union_FieldGrammar[_coconut_typevar_A_0], _coconut_data_fields__OptionalDef[_coconut_typevar_A_0], _coconut.union_variant):  #35 (line in Coconut source)
    __slots__ = ()  #35 (line in Coconut source)
    _coconut_is_data = True  #35 (line in Coconut source)
    __match_args__ = ('name', 'codec', 'default')  #35 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #35 (line in Coconut source)
    def __eq__(self, other):  #35 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #35 (line in Coconut source)
    def __hash__(self):  #35 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #35 (line in Coconut source)
    if not TYPE_CHECKING:  #35 (line in Coconut source)
        name: str  #35 (line in Coconut source)
        codec: Codec[T.Any]  #35 (line in Coconut source)
        default: T.Any  #35 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #35 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #35 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #35 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #35 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #35 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #35 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, codec, default,) = _coconut.data_field_getters(3)  #35 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #35 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'codec', 'default'))  #35 (line in Coconut source)
if TYPE_CHECKING:  #36 (line in Coconut source)
    class _coconut_data_tuple__FreeText(_coconut.typing.Tuple['str'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #36 (line in Coconut source)
        pass  #36 (line in Coconut source)
    class _coconut_data_fields__FreeText(_coconut_type_first_FieldGrammar, _coconut_data_tuple__FreeText[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #36 (line in Coconut source)
        __match_args__ = ('name',)  #36 (line in Coconut source)
        def __new__(cls, name: 'str') -> '_FreeText[_coconut.typing.Any]':  #36 (line in Coconut source)
            raise _coconut.NotImplementedError()  #36 (line in Coconut source)
        @_coconut.property  #36 (line in Coconut source)
        def name(self) -> 'str':  #36 (line in Coconut source)
            raise _coconut.NotImplementedError()  #36 (line in Coconut source)
else:  #36 (line in Coconut source)
    class _coconut_data_fields__FreeText(_coconut.NamedTuple("_FreeText", [("name", 'str')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #36 (line in Coconut source)
        __slots__ = ()  #36 (line in Coconut source)
class _FreeText(_coconut_union_FieldGrammar[_coconut_typevar_A_0], _coconut_data_fields__FreeText[_coconut_typevar_A_0], _coconut.union_variant):  #36 (line in Coconut source)
    __slots__ = ()  #36 (line in Coconut source)
    _coconut_is_data = True  #36 (line in Coconut source)
    __match_args__ = ('name',)  #36 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #36 (line in Coconut source)
    def __eq__(self, other):  #36 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #36 (line in Coconut source)
    def __hash__(self):  #36 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        name: str  #36 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #36 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #36 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #36 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #36 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #36 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #36 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #36 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #36 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #36 (line in Coconut source)
if TYPE_CHECKING:  #37 (line in Coconut source)
    class _coconut_data_tuple__FreeTextDef(_coconut.typing.Tuple['str', 'bool'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #37 (line in Coconut source)
        pass  #37 (line in Coconut source)
    class _coconut_data_fields__FreeTextDef(_coconut_type_first_FieldGrammar, _coconut_data_tuple__FreeTextDef[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #37 (line in Coconut source)
        __match_args__ = ('name', 'whole')  #37 (line in Coconut source)
        def __new__(cls, name: 'str', whole: 'bool') -> '_FreeTextDef[_coconut.typing.Any]':  #37 (line in Coconut source)
            raise _coconut.NotImplementedError()  #37 (line in Coconut source)
        @_coconut.property  #37 (line in Coconut source)
        def name(self) -> 'str':  #37 (line in Coconut source)
            raise _coconut.NotImplementedError()  #37 (line in Coconut source)
        @_coconut.property  #37 (line in Coconut source)
        def whole(self) -> 'bool':  #37 (line in Coconut source)
            raise _coconut.NotImplementedError()  #37 (line in Coconut source)
else:  #37 (line in Coconut source)
    class _coconut_data_fields__FreeTextDef(_coconut.NamedTuple("_FreeTextDef", [("name", 'str'), ("whole", 'bool')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #37 (line in Coconut source)
        __slots__ = ()  #37 (line in Coconut source)
class _FreeTextDef(_coconut_union_FieldGrammar[_coconut_typevar_A_0], _coconut_data_fields__FreeTextDef[_coconut_typevar_A_0], _coconut.union_variant):  #37 (line in Coconut source)
    __slots__ = ()  #37 (line in Coconut source)
    _coconut_is_data = True  #37 (line in Coconut source)
    __match_args__ = ('name', 'whole')  #37 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #37 (line in Coconut source)
    def __eq__(self, other):  #37 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #37 (line in Coconut source)
    def __hash__(self):  #37 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #37 (line in Coconut source)
    if not TYPE_CHECKING:  #37 (line in Coconut source)
        name: str  #37 (line in Coconut source)
        whole: bool  #37 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #37 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #37 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #37 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #37 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #37 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #37 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, whole,) = _coconut.data_field_getters(2)  #37 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #37 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'whole'))  #37 (line in Coconut source)
if TYPE_CHECKING:  #38 (line in Coconut source)
    class _coconut_data_tuple__Monoidal(_coconut.typing.Tuple['str', 'Codec[T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #38 (line in Coconut source)
        pass  #38 (line in Coconut source)
    class _coconut_data_fields__Monoidal(_coconut_type_first_FieldGrammar, _coconut_data_tuple__Monoidal[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #38 (line in Coconut source)
        __match_args__ = ('name', 'codec')  #38 (line in Coconut source)
        def __new__(cls, name: 'str', codec: 'Codec[T.Any]') -> '_Monoidal[_coconut.typing.Any]':  #38 (line in Coconut source)
            raise _coconut.NotImplementedError()  #38 (line in Coconut source)
        @_coconut.property  #38 (line in Coconut source)
        def name(self) -> 'str':  #38 (line in Coconut source)
            raise _coconut.NotImplementedError()  #38 (line in Coconut source)
        @_coconut.property  #38 (line in Coconut source)
        def codec(self) -> 'Codec[T.Any]':  #38 (line in Coconut source)
            raise _coconut.NotImplementedError()  #38 (line in Coconut source)
else:  #38 (line in Coconut source)
    class _coconut_data_fields__Monoidal(_coconut.NamedTuple("_Monoidal", [("name", 'str'), ("codec", 'Codec[T.Any]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #38 (line in Coconut source)
        __slots__ = ()  #38 (line in Coconut source)
class _Monoidal(_coconut_union_FieldGrammar[_coconut_typevar_A_0], _coconut_data_fields__Monoidal[_coconut_typevar_A_0], _coconut.union_variant):  #38 (line in Coconut source)
    __slots__ = ()  #38 (line in Coconut source)
    _coconut_is_data = True  #38 (line in Coconut source)
    __match_args__ = ('name', 'codec')  #38 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #38 (line in Coconut source)
    def __eq__(self, other):  #38 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #38 (line in Coconut source)
    def __hash__(self):  #38 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #38 (line in Coconut source)
    if not TYPE_CHECKING:  #38 (line in Coconut source)
        name: str  #38 (line in Coconut source)
        codec: Codec[T.Any]  #38 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #38 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #38 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #38 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #38 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #38 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #38 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, codec,) = _coconut.data_field_getters(2)  #38 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #38 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'codec'))  #38 (line in Coconut source)
if TYPE_CHECKING:  #39 (line in Coconut source)
    class _coconut_data_tuple__Prefixed(_coconut.typing.Tuple['str'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #39 (line in Coconut source)
        pass  #39 (line in Coconut source)
    class _coconut_data_fields__Prefixed(_coconut_type_first_FieldGrammar, _coconut_data_tuple__Prefixed[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #39 (line in Coconut source)
        __match_args__ = ('prefix',)  #39 (line in Coconut source)
        def __new__(cls, prefix: 'str') -> '_Prefixed[_coconut.typing.Any]':  #39 (line in Coconut source)
            raise _coconut.NotImplementedError()  #39 (line in Coconut source)
        @_coconut.property  #39 (line in Coconut source)
        def prefix(self) -> 'str':  #39 (line in Coconut source)
            raise _coconut.NotImplementedError()  #39 (line in Coconut source)
else:  #39 (line in Coconut source)
    class _coconut_data_fields__Prefixed(_coconut.NamedTuple("_Prefixed", [("prefix", 'str')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #39 (line in Coconut source)
        __slots__ = ()  #39 (line in Coconut source)
class _Prefixed(_coconut_union_FieldGrammar[_coconut_typevar_A_0], _coconut_data_fields__Prefixed[_coconut_typevar_A_0], _coconut.union_variant):  #39 (line in Coconut source)
    __slots__ = ()  #39 (line in Coconut source)
    _coconut_is_data = True  #39 (line in Coconut source)
    __match_args__ = ('prefix',)  #39 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #39 (line in Coconut source)
    def __eq__(self, other):  #39 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #39 (line in Coconut source)
    def __hash__(self):  #39 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #39 (line in Coconut source)
    if not TYPE_CHECKING:  #39 (line in Coconut source)
        prefix: str  #39 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #39 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #39 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #39 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #39 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #39 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #39 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (prefix,) = _coconut.data_field_getters(1)  #39 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #39 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('prefix',))  #39 (line in Coconut source)
if TYPE_CHECKING:  #40 (line in Coconut source)
    class _coconut_data_tuple__Known(_coconut.typing.Tuple['str'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #40 (line in Coconut source)
        pass  #40 (line in Coconut source)
    class _coconut_data_fields__Known(_coconut_type_first_FieldGrammar, _coconut_data_tuple__Known[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #40 (line in Coconut source)
        __match_args__ = ('name',)  #40 (line in Coconut source)
        def __new__(cls, name: 'str') -> '_Known[_coconut.typing.Any]':  #40 (line in Coconut source)
            raise _coconut.NotImplementedError()  #40 (line in Coconut source)
        @_coconut.property  #40 (line in Coconut source)
        def name(self) -> 'str':  #40 (line in Coconut source)
            raise _coconut.NotImplementedError()  #40 (line in Coconut source)
else:  #40 (line in Coconut source)
    class _coconut_data_fields__Known(_coconut.NamedTuple("_Known", [("name", 'str')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #40 (line in Coconut source)
        __slots__ = ()  #40 (line in Coconut source)
class _Known(_coconut_union_FieldGrammar[_coconut_typevar_A_0], _coconut_data_fields__Known[_coconut_typevar_A_0], _coconut.union_variant):  #40 (line in Coconut source)
    __slots__ = ()  #40 (line in Coconut source)
    _coconut_is_data = True  #40 (line in Coconut source)
    __match_args__ = ('name',)  #40 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #40 (line in Coconut source)
    def __eq__(self, other):  #40 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #40 (line in Coconut source)
    def __hash__(self):  #40 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #40 (line in Coconut source)
    if not TYPE_CHECKING:  #40 (line in Coconut source)
        name: str  #40 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #40 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #40 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #40 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #40 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #40 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #40 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #40 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #40 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #40 (line in Coconut source)
if TYPE_CHECKING:  #41 (line in Coconut source)
    class _coconut_data_tuple__Hidden(_coconut.typing.Tuple[_coconut.typing.Union['FieldGrammar[T.Any]', '_coconut_never_type_FieldGrammar']], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #41 (line in Coconut source)
        pass  #41 (line in Coconut source)
    class _coconut_data_fields__Hidden(_coconut_type_first_FieldGrammar, _coconut_data_tuple__Hidden[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #41 (line in Coconut source)
        __match_args__ = ('grammar',)  #41 (line in Coconut source)
        def __new__(cls, grammar: 'FieldGrammar[T.Any]') -> '_Hidden[_coconut.typing.Any]':  #41 (line in Coconut source)
            raise _coconut.NotImplementedError()  #41 (line in Coconut source)
        @_coconut.property  #41 (line in Coconut source)
        def grammar(self) -> 'FieldGrammar[T.Any]':  #41 (line in Coconut source)
            raise _coconut.NotImplementedError()  #41 (line in Coconut source)
else:  #41 (line in Coconut source)
    class _coconut_data_fields__Hidden(_coconut.NamedTuple("_Hidden", [("grammar", 'FieldGrammar[T.Any]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #41 (line in Coconut source)
        __slots__ = ()  #41 (line in Coconut source)
class _Hidden(_coconut_union_FieldGrammar[_coconut_typevar_A_0], _coconut_data_fields__Hidden[_coconut_typevar_A_0], _coconut.union_variant):  #41 (line in Coconut source)
    __slots__ = ()  #41 (line in Coconut source)
    _coconut_is_data = True  #41 (line in Coconut source)
    __match_args__ = ('grammar',)  #41 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #41 (line in Coconut source)
    def __eq__(self, other):  #41 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #41 (line in Coconut source)
    def __hash__(self):  #41 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #41 (line in Coconut source)
    if not TYPE_CHECKING:  #41 (line in Coconut source)
        grammar: FieldGrammar[T.Any]  #41 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #41 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #41 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #41 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #41 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #41 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #41 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (grammar,) = _coconut.data_field_getters(1)  #41 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #41 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('grammar',))  #41 (line in Coconut source)

if TYPE_CHECKING:  #43 (line in Coconut source)
    class _coconut_data_tuple__Available(_coconut.typing.Tuple['CabalSpecVersion', 'T.Any', 'bool', 'FieldGrammar[T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #43 (line in Coconut source)
        pass  #43 (line in Coconut source)
    class _coconut_data_fields__Available(_coconut_type_first_FieldGrammar, _coconut_data_tuple__Available[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #43 (line in Coconut source)
        __match_args__ = ('version', 'default', 'ignored', 'grammar')  #43 (line in Coconut source)
        def __new__(cls,  #43 (line in Coconut source)
            version: 'CabalSpecVersion',  #44 (line in Coconut source)
            default: 'T.Any',  #45 (line in Coconut source)
            ignored: 'bool',  #46 (line in Coconut source)
            grammar: 'FieldGrammar[T.Any]') -> '_Available[_coconut.typing.Any]':  #47 (line in Coconut source)
            raise _coconut.NotImplementedError()  #43 (line in Coconut source)
        @_coconut.property  #43 (line in Coconut source)
        def version(self) -> 'CabalSpecVersion':  #43 (line in Coconut source)
            raise _coconut.NotImplementedError()  #43 (line in Coconut source)
        @_coconut.property  #43 (line in Coconut source)
        def default(self) -> 'T.Any':  #43 (line in Coconut source)
            raise _coconut.NotImplementedError()  #43 (line in Coconut source)
        @_coconut.property  #43 (line in Coconut source)
        def ignored(self) -> 'bool':  #43 (line in Coconut source)
            raise _coconut.NotImplementedError()  #43 (line in Coconut source)
        @_coconut.property  #43 (line in Coconut source)
        def grammar(self) -> 'FieldGrammar[T.Any]':  #43 (line in Coconut source)
            raise _coconut.NotImplementedError()  #43 (line in Coconut source)
else:  #43 (line in Coconut source)
    class _coconut_data_fields__Available(_coconut.NamedTuple("_Available", [("version", 'CabalSpecVersion'), ("default", 'T.Any'), ("ignored", 'bool'), ("grammar", 'FieldGrammar[T.Any]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #43 (line in Coconut source)
        __slots__ = ()  #43 (line in Coconut source)
class _Available(_coconut_union_FieldGrammar[_coconut_typevar_A_0], _coconut_data_fields__Available[_coconut_typevar_A_0], _coconut.union_variant):  #43 (line in Coconut source)
    __slots__ = ()  #43 (line in Coconut source)
    _coconut_is_data = True  #43 (line in Coconut source)
    __match_args__ = ('version', 'default', 'ignored', 'grammar')  #43 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #43 (line in Coconut source)
    def __eq__(self, other):  #43 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #43 (line in Coconut source)
    def __hash__(self):  #43 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #43 (line in Coconut source)
    if not TYPE_CHECKING:  #43 (line in Coconut source)
        version: CabalSpecVersion  #43 (line in Coconut source)
        default: T.Any  #43 (line in Coconut source)
        ignored: bool  #43 (line in Coconut source)
        grammar: FieldGrammar[T.Any]  #43 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #43 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #43 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #43 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #43 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #43 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #43 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (version, default, ignored, grammar,) = _coconut.data_field_getters(4)  #43 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #43 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('version', 'default', 'ignored', 'grammar'))  #43 (line in Coconut source)

if TYPE_CHECKING:  #50 (line in Coconut source)
    class _coconut_data_tuple__Deprecated(_coconut.typing.Tuple['CabalSpecVersion', 'str', 'FieldGrammar[T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #50 (line in Coconut source)
        pass  #50 (line in Coconut source)
    class _coconut_data_fields__Deprecated(_coconut_type_first_FieldGrammar, _coconut_data_tuple__Deprecated[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #50 (line in Coconut source)
        __match_args__ = ('version', 'message', 'grammar')  #50 (line in Coconut source)
        def __new__(cls,  #50 (line in Coconut source)
            version: 'CabalSpecVersion',  #51 (line in Coconut source)
            message: 'str',  #52 (line in Coconut source)
            grammar: 'FieldGrammar[T.Any]') -> '_Deprecated[_coconut.typing.Any]':  #53 (line in Coconut source)
            raise _coconut.NotImplementedError()  #50 (line in Coconut source)
        @_coconut.property  #50 (line in Coconut source)
        def version(self) -> 'CabalSpecVersion':  #50 (line in Coconut source)
            raise _coconut.NotImplementedError()  #50 (line in Coconut source)
        @_coconut.property  #50 (line in Coconut source)
        def message(self) -> 'str':  #50 (line in Coconut source)
            raise _coconut.NotImplementedError()  #50 (line in Coconut source)
        @_coconut.property  #50 (line in Coconut source)
        def grammar(self) -> 'FieldGrammar[T.Any]':  #50 (line in Coconut source)
            raise _coconut.NotImplementedError()  #50 (line in Coconut source)
else:  #50 (line in Coconut source)
    class _coconut_data_fields__Deprecated(_coconut.NamedTuple("_Deprecated", [("version", 'CabalSpecVersion'), ("message", 'str'), ("grammar", 'FieldGrammar[T.Any]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #50 (line in Coconut source)
        __slots__ = ()  #50 (line in Coconut source)
class _Deprecated(_coconut_union_FieldGrammar[_coconut_typevar_A_0], _coconut_data_fields__Deprecated[_coconut_typevar_A_0], _coconut.union_variant):  #50 (line in Coconut source)
    __slots__ = ()  #50 (line in Coconut source)
    _coconut_is_data = True  #50 (line in Coconut source)
    __match_args__ = ('version', 'message', 'grammar')  #50 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #50 (line in Coconut source)
    def __eq__(self, other):  #50 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #50 (line in Coconut source)
    def __hash__(self):  #50 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #50 (line in Coconut source)
    if not TYPE_CHECKING:  #50 (line in Coconut source)
        version: CabalSpecVersion  #50 (line in Coconut source)
        message: str  #50 (line in Coconut source)
        grammar: FieldGrammar[T.Any]  #50 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #50 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #50 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #50 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #50 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #50 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #50 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (version, message, grammar,) = _coconut.data_field_getters(3)  #50 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #50 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('version', 'message', 'grammar'))  #50 (line in Coconut source)

if TYPE_CHECKING:  #56 (line in Coconut source)
    class _coconut_data_tuple__Removed(_coconut.typing.Tuple['CabalSpecVersion', 'str', 'FieldGrammar[T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #56 (line in Coconut source)
        pass  #56 (line in Coconut source)
    class _coconut_data_fields__Removed(_coconut_type_first_FieldGrammar, _coconut_data_tuple__Removed[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #56 (line in Coconut source)
        __match_args__ = ('version', 'message', 'grammar')  #56 (line in Coconut source)
        def __new__(cls, version: 'CabalSpecVersion', message: 'str', grammar: 'FieldGrammar[T.Any]') -> '_Removed[_coconut.typing.Any]':  #56 (line in Coconut source)
            raise _coconut.NotImplementedError()  #56 (line in Coconut source)
        @_coconut.property  #56 (line in Coconut source)
        def version(self) -> 'CabalSpecVersion':  #56 (line in Coconut source)
            raise _coconut.NotImplementedError()  #56 (line in Coconut source)
        @_coconut.property  #56 (line in Coconut source)
        def message(self) -> 'str':  #56 (line in Coconut source)
            raise _coconut.NotImplementedError()  #56 (line in Coconut source)
        @_coconut.property  #56 (line in Coconut source)
        def grammar(self) -> 'FieldGrammar[T.Any]':  #56 (line in Coconut source)
            raise _coconut.NotImplementedError()  #56 (line in Coconut source)
else:  #56 (line in Coconut source)
    class _coconut_data_fields__Removed(_coconut.NamedTuple("_Removed", [("version", 'CabalSpecVersion'), ("message", 'str'), ("grammar", 'FieldGrammar[T.Any]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #56 (line in Coconut source)
        __slots__ = ()  #56 (line in Coconut source)
class _Removed(_coconut_union_FieldGrammar[_coconut_typevar_A_0], _coconut_data_fields__Removed[_coconut_typevar_A_0], _coconut.union_variant):  #56 (line in Coconut source)
    __slots__ = ()  #56 (line in Coconut source)
    _coconut_is_data = True  #56 (line in Coconut source)
    __match_args__ = ('version', 'message', 'grammar')  #56 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #56 (line in Coconut source)
    def __eq__(self, other):  #56 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #56 (line in Coconut source)
    def __hash__(self):  #56 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #56 (line in Coconut source)
    if not TYPE_CHECKING:  #56 (line in Coconut source)
        version: CabalSpecVersion  #56 (line in Coconut source)
        message: str  #56 (line in Coconut source)
        grammar: FieldGrammar[T.Any]  #56 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #56 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #56 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #56 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #56 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #56 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #56 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (version, message, grammar,) = _coconut.data_field_getters(3)  #56 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #56 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('version', 'message', 'grammar'))  #56 (line in Coconut source)

if TYPE_CHECKING:  #58 (line in Coconut source)
    class _coconut_data_tuple__Record(_coconut.typing.Tuple['T.Any', '_coconut.typing.Sequence[FieldGrammar[T.Any]]', '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, FieldGrammar[T.Any]])]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #58 (line in Coconut source)
        pass  #58 (line in Coconut source)
    class _coconut_data_fields__Record(_coconut_type_first_FieldGrammar, _coconut_data_tuple__Record[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #58 (line in Coconut source)
        __match_args__ = ('build', 'known', 'parts')  #58 (line in Coconut source)
        def __new__(cls,  #58 (line in Coconut source)
            build: 'T.Any',  #59 (line in Coconut source)
            known: '_coconut.typing.Sequence[FieldGrammar[T.Any]]',  #60 (line in Coconut source)
            parts: '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, FieldGrammar[T.Any]])]') -> '_Record[_coconut.typing.Any]':  #61 (line in Coconut source)
            raise _coconut.NotImplementedError()  #58 (line in Coconut source)
        @_coconut.property  #58 (line in Coconut source)
        def build(self) -> 'T.Any':  #58 (line in Coconut source)
            raise _coconut.NotImplementedError()  #58 (line in Coconut source)
        @_coconut.property  #58 (line in Coconut source)
        def known(self) -> '_coconut.typing.Sequence[FieldGrammar[T.Any]]':  #58 (line in Coconut source)
            raise _coconut.NotImplementedError()  #58 (line in Coconut source)
        @_coconut.property  #58 (line in Coconut source)
        def parts(self) -> '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, FieldGrammar[T.Any]])]':  #58 (line in Coconut source)
            raise _coconut.NotImplementedError()  #58 (line in Coconut source)
else:  #58 (line in Coconut source)
    class _coconut_data_fields__Record(_coconut.NamedTuple("_Record", [("build", 'T.Any'), ("known", '_coconut.typing.Sequence[FieldGrammar[T.Any]]'), ("parts", '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, FieldGrammar[T.Any]])]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #58 (line in Coconut source)
        __slots__ = ()  #58 (line in Coconut source)
class _Record(_coconut_union_FieldGrammar[_coconut_typevar_A_0], _coconut_data_fields__Record[_coconut_typevar_A_0], _coconut.union_variant):  #58 (line in Coconut source)
    __slots__ = ()  #58 (line in Coconut source)
    _coconut_is_data = True  #58 (line in Coconut source)
    __match_args__ = ('build', 'known', 'parts')  #58 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #58 (line in Coconut source)
    def __eq__(self, other):  #58 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #58 (line in Coconut source)
    def __hash__(self):  #58 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #58 (line in Coconut source)
    if not TYPE_CHECKING:  #58 (line in Coconut source)
        build: T.Any  #58 (line in Coconut source)
        known: _coconut.typing.Sequence[FieldGrammar[T.Any]]  #58 (line in Coconut source)
        parts: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, FieldGrammar[T.Any]])]  #58 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #58 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #58 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #58 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #58 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #58 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #58 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (build, known, parts,) = _coconut.data_field_getters(3)  #58 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #58 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('build', 'known', 'parts'))  #58 (line in Coconut source)

if TYPE_CHECKING:  #64 (line in Coconut source)
    class _coconut_data_tuple__Joined(_coconut.typing.Tuple['FieldGrammar[T.Any]', '_coconut.typing.Sequence[FieldGrammar[T.Any]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #64 (line in Coconut source)
        pass  #64 (line in Coconut source)
    class _coconut_data_fields__Joined(_coconut_type_first_FieldGrammar, _coconut_data_tuple__Joined[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #64 (line in Coconut source)
        __match_args__ = ('grammar', 'others')  #64 (line in Coconut source)
        def __new__(cls, grammar: 'FieldGrammar[T.Any]', others: '_coconut.typing.Sequence[FieldGrammar[T.Any]]') -> '_Joined[_coconut.typing.Any]':  #64 (line in Coconut source)
            raise _coconut.NotImplementedError()  #64 (line in Coconut source)
        @_coconut.property  #64 (line in Coconut source)
        def grammar(self) -> 'FieldGrammar[T.Any]':  #64 (line in Coconut source)
            raise _coconut.NotImplementedError()  #64 (line in Coconut source)
        @_coconut.property  #64 (line in Coconut source)
        def others(self) -> '_coconut.typing.Sequence[FieldGrammar[T.Any]]':  #64 (line in Coconut source)
            raise _coconut.NotImplementedError()  #64 (line in Coconut source)
else:  #64 (line in Coconut source)
    class _coconut_data_fields__Joined(_coconut.NamedTuple("_Joined", [("grammar", 'FieldGrammar[T.Any]'), ("others", '_coconut.typing.Sequence[FieldGrammar[T.Any]]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #64 (line in Coconut source)
        __slots__ = ()  #64 (line in Coconut source)
class _Joined(_coconut_union_FieldGrammar[_coconut_typevar_A_0], _coconut_data_fields__Joined[_coconut_typevar_A_0], _coconut.union_variant):  #64 (line in Coconut source)
    __slots__ = ()  #64 (line in Coconut source)
    _coconut_is_data = True  #64 (line in Coconut source)
    __match_args__ = ('grammar', 'others')  #64 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #64 (line in Coconut source)
    def __eq__(self, other):  #64 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #64 (line in Coconut source)
    def __hash__(self):  #64 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #64 (line in Coconut source)
    if not TYPE_CHECKING:  #64 (line in Coconut source)
        grammar: FieldGrammar[T.Any]  #64 (line in Coconut source)
        others: _coconut.typing.Sequence[FieldGrammar[T.Any]]  #64 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #64 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #64 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #64 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #64 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #64 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #64 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (grammar, others,) = _coconut.data_field_getters(2)  #64 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #64 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('grammar', 'others'))  #64 (line in Coconut source)
if TYPE_CHECKING:  #65 (line in Coconut source)
    class _coconut_data_tuple__Mapped(_coconut.typing.Tuple['T.Any', 'FieldGrammar[T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #65 (line in Coconut source)
        pass  #65 (line in Coconut source)
    class _coconut_data_fields__Mapped(_coconut_type_first_FieldGrammar, _coconut_data_tuple__Mapped[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #65 (line in Coconut source)
        __match_args__ = ('func', 'grammar')  #65 (line in Coconut source)
        def __new__(cls, func: 'T.Any', grammar: 'FieldGrammar[T.Any]') -> '_Mapped[_coconut.typing.Any]':  #65 (line in Coconut source)
            raise _coconut.NotImplementedError()  #65 (line in Coconut source)
        @_coconut.property  #65 (line in Coconut source)
        def func(self) -> 'T.Any':  #65 (line in Coconut source)
            raise _coconut.NotImplementedError()  #65 (line in Coconut source)
        @_coconut.property  #65 (line in Coconut source)
        def grammar(self) -> 'FieldGrammar[T.Any]':  #65 (line in Coconut source)
            raise _coconut.NotImplementedError()  #65 (line in Coconut source)
else:  #65 (line in Coconut source)
    class _coconut_data_fields__Mapped(_coconut.NamedTuple("_Mapped", [("func", 'T.Any'), ("grammar", 'FieldGrammar[T.Any]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #65 (line in Coconut source)
        __slots__ = ()  #65 (line in Coconut source)
class _Mapped(_coconut_union_FieldGrammar[_coconut_typevar_A_0], _coconut_data_fields__Mapped[_coconut_typevar_A_0], _coconut.union_variant):  #65 (line in Coconut source)
    __slots__ = ()  #65 (line in Coconut source)
    _coconut_is_data = True  #65 (line in Coconut source)
    __match_args__ = ('func', 'grammar')  #65 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #65 (line in Coconut source)
    def __eq__(self, other):  #65 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #65 (line in Coconut source)
    def __hash__(self):  #65 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #65 (line in Coconut source)
    if not TYPE_CHECKING:  #65 (line in Coconut source)
        func: T.Any  #65 (line in Coconut source)
        grammar: FieldGrammar[T.Any]  #65 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #65 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #65 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #65 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #65 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #65 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #65 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func, grammar,) = _coconut.data_field_getters(2)  #65 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #65 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func', 'grammar'))  #65 (line in Coconut source)
if TYPE_CHECKING:  #66 (line in Coconut source)
    class _coconut_data_tuple__Constant(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #66 (line in Coconut source)
        pass  #66 (line in Coconut source)
    class _coconut_data_fields__Constant(_coconut_type_first_FieldGrammar, _coconut_data_tuple__Constant[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #66 (line in Coconut source)
        __match_args__ = ('value',)  #66 (line in Coconut source)
        def __new__(cls, value: 'T.Any') -> '_Constant[_coconut.typing.Any]':  #66 (line in Coconut source)
            raise _coconut.NotImplementedError()  #66 (line in Coconut source)
        @_coconut.property  #66 (line in Coconut source)
        def value(self) -> 'T.Any':  #66 (line in Coconut source)
            raise _coconut.NotImplementedError()  #66 (line in Coconut source)
else:  #66 (line in Coconut source)
    class _coconut_data_fields__Constant(_coconut.NamedTuple("_Constant", [("value", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #66 (line in Coconut source)
        __slots__ = ()  #66 (line in Coconut source)
class _Constant(_coconut_union_FieldGrammar[_coconut_typevar_A_0], _coconut_data_fields__Constant[_coconut_typevar_A_0], _coconut.union_variant):  #66 (line in Coconut source)
    __slots__ = ()  #66 (line in Coconut source)
    _coconut_is_data = True  #66 (line in Coconut source)
    __match_args__ = ('value',)  #66 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #66 (line in Coconut source)
    def __eq__(self, other):  #66 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #66 (line in Coconut source)
    def __hash__(self):  #66 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #66 (line in Coconut source)
    if not TYPE_CHECKING:  #66 (line in Coconut source)
        value: T.Any  #66 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #66 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #66 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #66 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #66 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #66 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #66 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #66 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #66 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value',))  #66 (line in Coconut source)

if TYPE_CHECKING:  #26 (line in Coconut source)
    _coconut_never_type_FieldGrammar: _coconut.typing.TypeAlias = _coconut.Annotated[_coconut.typing.NoReturn, _coconut.type_first['_coconut.typing.Tuple[_coconut_data_tuple__Unique[_coconut.typing.Any], _coconut_data_tuple__Boolean[_coconut.typing.Any], _coconut_data_tuple__Optional[_coconut.typing.Any], _coconut_data_tuple__OptionalDef[_coconut.typing.Any], _coconut_data_tuple__FreeText[_coconut.typing.Any], _coconut_data_tuple__FreeTextDef[_coconut.typing.Any], _coconut_data_tuple__Monoidal[_coconut.typing.Any], _coconut_data_tuple__Prefixed[_coconut.typing.Any], _coconut_data_tuple__Known[_coconut.typing.Any], _coconut_data_tuple__Hidden[_coconut.typing.Any], _coconut_data_tuple__Available[_coconut.typing.Any], _coconut_data_tuple__Deprecated[_coconut.typing.Any], _coconut_data_tuple__Removed[_coconut.typing.Any], _coconut_data_tuple__Record[_coconut.typing.Any], _coconut_data_tuple__Joined[_coconut.typing.Any], _coconut_data_tuple__Mapped[_coconut.typing.Any], _coconut_data_tuple__Constant[_coconut.typing.Any]]']]  # pyright: ignore[reportMissingTypeArgument]  #26 (line in Coconut source)
    FieldGrammar: _coconut.typing.TypeAlias = _coconut.typing.Union[_coconut_never_type_FieldGrammar, _Unique[_coconut_typevar_A_0], _Boolean[_coconut_typevar_A_0], _Optional[_coconut_typevar_A_0], _OptionalDef[_coconut_typevar_A_0], _FreeText[_coconut_typevar_A_0], _FreeTextDef[_coconut_typevar_A_0], _Monoidal[_coconut_typevar_A_0], _Prefixed[_coconut_typevar_A_0], _Known[_coconut_typevar_A_0], _Hidden[_coconut_typevar_A_0], _Available[_coconut_typevar_A_0], _Deprecated[_coconut_typevar_A_0], _Removed[_coconut_typevar_A_0], _Record[_coconut_typevar_A_0], _Joined[_coconut_typevar_A_0], _Mapped[_coconut_typevar_A_0], _Constant[_coconut_typevar_A_0]]  #26 (line in Coconut source)
else:  #26 (line in Coconut source)
    _coconut_union_FieldGrammar.__union_variants__ = (_Unique, _Boolean, _Optional, _OptionalDef, _FreeText, _FreeTextDef, _Monoidal, _Prefixed, _Known, _Hidden, _Available, _Deprecated, _Removed, _Record, _Joined, _Mapped, _Constant)  #26 (line in Coconut source)
    _coconut_union_FieldGrammar.__union__ = _coconut_union_FieldGrammar  #26 (line in Coconut source)
    FieldGrammar = _coconut_union_FieldGrammar  #26 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #76 (line in Coconut source)

def record(  #76 (line in Coconut source)
    build: _coconut.typing.Callable[..., _coconut_typevar_A_1],  #77 (line in Coconut source)
    *known: FieldGrammar[T.Any],  #78 (line in Coconut source)
    **parts: FieldGrammar[T.Any]  #79 (line in Coconut source)
    ) -> FieldGrammar[_coconut_typevar_A_1]:  #80 (line in Coconut source)
    """
    (<$>), (<*>), and blurFieldGrammar :: ALens' a b -> g b d -> g a d
    -- what build returns for the values of parts by name, which are found again
    --  by the same names. The values of known aren't used for anything
    """  #85 (line in Coconut source)
    return _Record(build, known, tuple(parts.items()))  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(record)  #76 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #89 (line in Coconut source)

def constant(value: _coconut_typevar_A_2) -> FieldGrammar[_coconut_typevar_A_2]:  #89 (line in Coconut source)
    """
    pure :: a -> g s a
    -- a value that isn't in the file
    """  #93 (line in Coconut source)
    return _Constant(value)  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(constant)  #89 (line in Coconut source)


def uniqueField(name: str, codec: T.Any) -> FieldGrammar[T.Any]:  #97 (line in Coconut source)
    """
    uniqueField :: FieldName -> ALens' s a -> g s a
    uniqueFieldAla :: FieldName -> (a -> b) -> ALens' s a -> g s a
    -- which has to be there. The codec is a Codec, or just a type, as in all of
    --  these
    """  #103 (line in Coconut source)
    return _Unique(name, codecOf(codec))  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uniqueField)  #97 (line in Coconut source)


def booleanFieldDef(name: str, default: bool) -> FieldGrammar[bool]:  #107 (line in Coconut source)
    """
    booleanFieldDef :: FieldName -> ALens' s Bool -> Bool -> g s Bool
    """  #110 (line in Coconut source)
    return _Boolean(name, default)  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(booleanFieldDef)  #107 (line in Coconut source)


def optionalField(name: str, codec: T.Any) -> FieldGrammar[Maybe[T.Any]]:  #114 (line in Coconut source)
    """
    optionalField :: FieldName -> ALens' s (Maybe a) -> g s (Maybe a)
    optionalFieldAla :: FieldName -> (a -> b) -> ALens' s (Maybe a) -> g s (Maybe a)
    """  #118 (line in Coconut source)
    return _Optional(name, codecOf(codec))  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(optionalField)  #114 (line in Coconut source)


def optionalFieldDef(name: str, codec: T.Any, default: T.Any) -> FieldGrammar[T.Any]:  #122 (line in Coconut source)
    """
    optionalFieldDef :: Eq a => FieldName -> ALens' s a -> a -> g s a
    optionalFieldDefAla :: Eq a => FieldName -> (a -> b) -> ALens' s a -> a -> g s a
    -- which isn't written if it's the default
    """  #127 (line in Coconut source)
    return _OptionalDef(name, codecOf(codec), default)  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(optionalFieldDef)  #122 (line in Coconut source)


def freeTextField(name: str) -> FieldGrammar[Maybe[str]]:  #131 (line in Coconut source)
    """
    freeTextField :: FieldName -> ALens' s (Maybe String) -> g s (Maybe String)
    """  #134 (line in Coconut source)
    return _FreeText(name)  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(freeTextField)  #131 (line in Coconut source)


def freeTextFieldDef(name: str) -> FieldGrammar[str]:  #138 (line in Coconut source)
    """
    freeTextFieldDef :: FieldName -> ALens' s String -> g s String
    """  #141 (line in Coconut source)
    return _FreeTextDef(name, False)  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(freeTextFieldDef)  #138 (line in Coconut source)


def freeTextFieldDefST(name: str) -> FieldGrammar[str]:  #145 (line in Coconut source)
    """
    freeTextFieldDefST :: FieldName -> ALens' s ShortText -> g s ShortText
    -- a single line isn't looked at any further, so a dot is a dot
    """  #149 (line in Coconut source)
    return _FreeTextDef(name, True)  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(freeTextFieldDefST)  #145 (line in Coconut source)


def monoidalField(name: str, codec: T.Any) -> FieldGrammar[T.Any]:  #153 (line in Coconut source)
    """
    monoidalField :: Monoid a => FieldName -> ALens' s a -> g s a
    monoidalFieldAla :: Monoid a => FieldName -> (a -> b) -> ALens' s a -> g s a
    -- which can be there several times
    """  #158 (line in Coconut source)
    return _Monoidal(name, codecOf(codec))  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(monoidalField)  #153 (line in Coconut source)


def prefixedFields(prefix: str) -> FieldGrammar[_coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]]:  #162 (line in Coconut source)
    """
    prefixedFields :: FieldName -> ALens' s [(String, String)] -> g s [(String, String)]
    -- the names and text of all fields whose names start like this
    """  #166 (line in Coconut source)
    return _Prefixed(prefix)  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prefixedFields)  #162 (line in Coconut source)


def knownField(name: str) -> FieldGrammar[T.Any]:  #170 (line in Coconut source)
    """
    knownField :: FieldName -> g s ()
    -- one that's ignored without a warning
    """  #174 (line in Coconut source)
    return _Known(name)  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(knownField)  #170 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #178 (line in Coconut source)

def hiddenField(grammar: FieldGrammar[_coconut_typevar_A_3]) -> FieldGrammar[_coconut_typevar_A_3]:  #178 (line in Coconut source)
    """
    hiddenField :: g s a -> g s a
    -- is only read
    """  #182 (line in Coconut source)
    return _Hidden(grammar)  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hiddenField)  #178 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #186 (line in Coconut source)

def alsoFrom(  #186 (line in Coconut source)
    grammar: FieldGrammar[_coconut_typevar_A_4],  #187 (line in Coconut source)
    *others: FieldGrammar[_coconut_typevar_A_4]  #188 (line in Coconut source)
    ) -> FieldGrammar[_coconut_typevar_A_4]:  #189 (line in Coconut source)
    """
    What's in some fields together. It's written as the first of them.
    """  #192 (line in Coconut source)
    return _Joined(grammar, others)  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alsoFrom)  #186 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #196 (line in Coconut source)

def deprecatedSince(  #196 (line in Coconut source)
    version: CabalSpecVersion,  #197 (line in Coconut source)
    message: str,  #198 (line in Coconut source)
    grammar: FieldGrammar[_coconut_typevar_A_5]  #199 (line in Coconut source)
    ) -> FieldGrammar[_coconut_typevar_A_5]:  #200 (line in Coconut source)
    """
    deprecatedSince :: CabalSpecVersion -> String -> g s a -> g s a
    -- the message is what to use instead
    """  #204 (line in Coconut source)
    return _Deprecated(version, message, grammar)  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deprecatedSince)  #196 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #208 (line in Coconut source)

def removedIn(  #208 (line in Coconut source)
    version: CabalSpecVersion,  #209 (line in Coconut source)
    message: str,  #210 (line in Coconut source)
    grammar: FieldGrammar[_coconut_typevar_A_6]  #211 (line in Coconut source)
    ) -> FieldGrammar[_coconut_typevar_A_6]:  #212 (line in Coconut source)
    """
    removedIn :: CabalSpecVersion -> String -> g s a -> g s a
    """  #215 (line in Coconut source)
    return _Removed(version, message, grammar)  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(removedIn)  #208 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #219 (line in Coconut source)

def availableSince(  #219 (line in Coconut source)
    version: CabalSpecVersion,  #220 (line in Coconut source)
    default: _coconut_typevar_A_7,  #221 (line in Coconut source)
    grammar: FieldGrammar[_coconut_typevar_A_7]  #222 (line in Coconut source)
    ) -> FieldGrammar[_coconut_typevar_A_7]:  #223 (line in Coconut source)
    """
    availableSince :: CabalSpecVersion -> a -> g s a -> g s a
    -- before that, there's a warning, and it's the default
    """  #227 (line in Coconut source)
    return _Available(version, default, True, grammar)  #228 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(availableSince)  #219 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #231 (line in Coconut source)

def availableSinceWarn(  #231 (line in Coconut source)
    version: CabalSpecVersion,  #232 (line in Coconut source)
    grammar: FieldGrammar[_coconut_typevar_A_8]  #233 (line in Coconut source)
    ) -> FieldGrammar[_coconut_typevar_A_8]:  #234 (line in Coconut source)
    """
    availableSinceWarn :: CabalSpecVersion -> g s a -> g s a
    -- before that, there's only a warning
    """  #238 (line in Coconut source)
    return _Available(version, None, False, grammar)  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(availableSinceWarn)  #231 (line in Coconut source)


if TYPE_CHECKING:  #242 (line in Coconut source)
    @_coconut_tco  #242 (line in Coconut source)
    def _names(grammar: FieldGrammar[T.Any]) -> (_coconut.typing.Tuple[T.List[str], T.List[str]]):  #242 (line in Coconut source)
        """
    The names of the grammar's fields, and the prefixes of names.
    """  #242 (line in Coconut source)


        if _coconut.isinstance(grammar, _Record):  #249 (line in Coconut source)
            known = grammar.known  #249 (line in Coconut source)
            parts = grammar.parts  #249 (line in Coconut source)
            _coconut_where_found_0 = [_names(g) for g in [*known, *(part for _, part in parts)]]  #253 (line in Coconut source)
            return ([name for names, _ in _coconut_where_found_0 for name in names],  #250 (line in Coconut source)
                [prefix for _, prefixes in _coconut_where_found_0 for prefix in prefixes])  #251 (line in Coconut source)

        if _coconut.isinstance(grammar, _Joined):  #254 (line in Coconut source)
            _coconut_case_grammar_0 = grammar.grammar  #254 (line in Coconut source)
            others = grammar.others  #254 (line in Coconut source)
            return (_names(_Record(None, [_coconut_case_grammar_0, *others], ())))  #255 (line in Coconut source)
        if _coconut.isinstance(grammar, _Prefixed):  #257 (line in Coconut source)
            _coconut_case_prefix_0 = grammar.prefix  #257 (line in Coconut source)
            return ([], [_coconut_case_prefix_0,])  #257 (line in Coconut source)
        if _coconut.isinstance(grammar, _Constant):  #258 (line in Coconut source)
            return ([], [])  #258 (line in Coconut source)
        if hasattr(grammar, "grammar"):  #259 (line in Coconut source)
            return _names(T.cast(T.Any, grammar).grammar)  #259 (line in Coconut source)
        _coconut_case_grammar_1 = _coconut_sentinel  #260 (line in Coconut source)
        return ([T.cast(T.Any, _coconut_case_grammar_1).name,], [])  #260 (line in Coconut source)


else:  #242 (line in Coconut source)
    @_coconut_tco  #242 (line in Coconut source)
    @_coconut_match_params('0 grammar', {"grammar": 'FieldGrammar[T.Any]', "return": '(_coconut.typing.Tuple[T.List[str], T.List[str]])'})  #242 (line in Coconut source)
    def _names(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #242 (line in Coconut source)
        """
    The names of the grammar's fields, and the prefixes of names.
    """  #242 (line in Coconut source)


        _coconut_match_check_0 = False  # type: _coconut.bool  #242 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #242 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #242 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #242 (line in Coconut source)
        if not _coconut_match_check_0:  #249 (line in Coconut source)
            if _coconut_match_args_len == 1:  #249 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #249 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, _Record):  #249 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is _Record and _coconut.len(_coconut_match_temp_0) == 3 else _coconut_match_data_fields(_coconut_match_temp_0, _Record, '_Record', 3)  #249 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #249 (line in Coconut source)
                        _coconut_match_set_name_known = _coconut_match_temp_1[1]  #249 (line in Coconut source)
                        _coconut_match_set_name_parts = _coconut_match_temp_1[2]  #249 (line in Coconut source)
                        if not _coconut_match_kwargs:  #249 (line in Coconut source)
                            _coconut_match_check_0 = True  #249 (line in Coconut source)
            if _coconut_match_check_0:  #249 (line in Coconut source)
                known = _coconut_match_set_name_known  #249 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #249 (line in Coconut source)

                _coconut_where_found_0 = [_names(g) for g in [*known, *(part for _, part in parts)]]  #253 (line in Coconut source)
                return ([name for names, _ in _coconut_where_found_0 for name in names],  #250 (line in Coconut source)
                    [prefix for _, prefixes in _coconut_where_found_0 for prefix in prefixes])  #251 (line in Coconut source)


        if not _coconut_match_check_0:  #254 (line in Coconut source)
            if _coconut_match_args_len == 1:  #254 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #254 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, _Joined):  #254 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is _Joined and _coconut.len(_coconut_match_temp_2) == 2 else _coconut_match_data_fields(_coconut_match_temp_2, _Joined, '_Joined', 2)  #254 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #254 (line in Coconut source)
                        _coconut_match_set_name_grammar = _coconut_match_temp_3[0]  #254 (line in Coconut source)
                        _coconut_match_set_name_others = _coconut_match_temp_3[1]  #254 (line in Coconut source)
                        if not _coconut_match_kwargs:  #254 (line in Coconut source)
                            _coconut_match_check_0 = True  #254 (line in Coconut source)
            if _coconut_match_check_0:  #254 (line in Coconut source)
                grammar = _coconut_match_set_name_grammar  #254 (line in Coconut source)
                others = _coconut_match_set_name_others  #254 (line in Coconut source)

                return _coconut_tail_call_of(_names)(_Record(None, [grammar, *others], ()))  #255 (line in Coconut source)

        if not _coconut_match_check_0:  #257 (line in Coconut source)
            if _coconut_match_args_len == 1:  #257 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #257 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, _Prefixed):  #257 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is _Prefixed and _coconut.len(_coconut_match_temp_4) == 1 else _coconut_match_data_fields(_coconut_match_temp_4, _Prefixed, '_Prefixed', 1)  #257 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #257 (line in Coconut source)
                        _coconut_match_set_name_prefix = _coconut_match_temp_5[0]  #257 (line in Coconut source)
                        if not _coconut_match_kwargs:  #257 (line in Coconut source)
                            _coconut_match_check_0 = True  #257 (line in Coconut source)
            if _coconut_match_check_0:  #257 (line in Coconut source)
                prefix = _coconut_match_set_name_prefix  #257 (line in Coconut source)

                return ([], [prefix,])  #257 (line in Coconut source)

        if not _coconut_match_check_0:  #258 (line in Coconut source)
            if _coconut_match_args_len == 1:  #258 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #258 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, _Constant):  #258 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is _Constant and _coconut.len(_coconut_match_temp_6) == 1 else _coconut_match_data_fields(_coconut_match_temp_6, _Constant, '_Constant', 1)  #258 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #258 (line in Coconut source)
                        if not _coconut_match_kwargs:  #258 (line in Coconut source)
                            _coconut_match_check_0 = True  #258 (line in Coconut source)
            if _coconut_match_check_0:  #258 (line in Coconut source)

                return ([], [])  #258 (line in Coconut source)

        if not _coconut_match_check_0:  #259 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #259 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("grammar" in _coconut_match_kwargs)):  #259 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("grammar")  #259 (line in Coconut source)
                _coconut_match_set_name_grammar = _coconut_match_temp_8  #259 (line in Coconut source)
                if not _coconut_match_kwargs:  #259 (line in Coconut source)
                    _coconut_match_check_0 = True  #259 (line in Coconut source)
            if _coconut_match_check_0:  #259 (line in Coconut source)
                grammar = _coconut_match_set_name_grammar  #259 (line in Coconut source)
                if hasattr(grammar, "grammar"):  #259 (line in Coconut source)

                    return _coconut_tail_call_of(_names)(T.cast(T.Any, grammar).grammar)  #259 (line in Coconut source)
                else:  #259 (line in Coconut source)
                    _coconut_match_check_0 = False  #259 (line in Coconut source)

        if not _coconut_match_check_0:  #260 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #260 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("grammar" in _coconut_match_kwargs)):  #260 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("grammar")  #260 (line in Coconut source)
                _coconut_match_set_name_grammar = _coconut_match_temp_9  #260 (line in Coconut source)
                if not _coconut_match_kwargs:  #260 (line in Coconut source)
                    _coconut_match_check_0 = True  #260 (line in Coconut source)
            if _coconut_match_check_0:  #260 (line in Coconut source)
                grammar = _coconut_match_set_name_grammar  #260 (line in Coconut source)

                return ([T.cast(T.Any, grammar).name,], [])  #260 (line in Coconut source)



        if _coconut_match_check_0 is False:  #242 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _names', _coconut_match_args, _coconut_match_kwargs)  #242 (line in Coconut source)




def fieldGrammarKnownFieldList(grammar: FieldGrammar[T.Any]) -> _coconut.typing.Sequence[str]:  #263 (line in Coconut source)
    """
    fieldGrammarKnownFieldList :: ParsecFieldGrammar s a -> [FieldName]
    """  #266 (line in Coconut source)
    return sorted(frozenset(_names(grammar)[0]))  #267 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fieldGrammarKnownFieldList)  #263 (line in Coconut source)


__all__ = [  #270 (line in Coconut source)
    "alsoFrom",  #271 (line in Coconut source)
    "availableSince",  #272 (line in Coconut source)
    "availableSinceWarn",  #273 (line in Coconut source)
    "booleanFieldDef",  #274 (line in Coconut source)
    "constant",  #275 (line in Coconut source)
    "deprecatedSince",  #276 (line in Coconut source)
    "FieldGrammar",  #277 (line in Coconut source)
    "fieldGrammarKnownFieldList",  #278 (line in Coconut source)
    "freeTextField",  #279 (line in Coconut source)
    "freeTextFieldDef",  #280 (line in Coconut source)
    "freeTextFieldDefST",  #281 (line in Coconut source)
    "hiddenField",  #282 (line in Coconut source)
    "knownField",  #283 (line in Coconut source)
    "monoidalField",  #284 (line in Coconut source)
    "optionalField",  #285 (line in Coconut source)
    "optionalFieldDef",  #286 (line in Coconut source)
    "prefixedFields",  #287 (line in Coconut source)
    "record",  #288 (line in Coconut source)
    "removedIn",  #289 (line in Coconut source)
    "uniqueField"]  #290 (line in Coconut source)
