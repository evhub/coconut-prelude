#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x39ed3c18

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Data/Aeson/Patch.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Aeson.Patch: JSON patches (RFC 6902), which Data.Aeson.Diff makes and applies (part of
the aeson-diff package). They're JSON themselves:

    remove = Patch([Rem(Pointer([OKey("a")]))])
    encode(remove) == b'[{"op":"remove","path":"/a"}]'
    decode(Patch, encode(remove)) == Just(remove)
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



if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #10 (line in Coconut source)

from prelude.base.deriving import deriving  #12 (line in Coconut source)
from prelude.base.deriving import Read  #12 (line in Coconut source)
from prelude.base.types import Either  #13 (line in Coconut source)
from prelude.base.types import Left  #13 (line in Coconut source)
from prelude.Control.Monad import mapM  #14 (line in Coconut source)
from prelude.Data.Aeson import Array  #15 (line in Coconut source)
from prelude.Data.Aeson import encode  #15 (line in Coconut source)
from prelude.Data.Aeson import field  #15 (line in Coconut source)
from prelude.Data.Aeson import modifyFailure  #15 (line in Coconut source)
from prelude.Data.Aeson import object  #15 (line in Coconut source)
from prelude.Data.Aeson import Object  #15 (line in Coconut source)
from prelude.Data.Aeson import parseJSON  #15 (line in Coconut source)
from prelude.Data.Aeson import String  #15 (line in Coconut source)
from prelude.Data.Aeson import toJSON  #15 (line in Coconut source)
from prelude.Data.Aeson import typeMismatch  #15 (line in Coconut source)
from prelude.Data.Aeson import Value  #15 (line in Coconut source)
from prelude.Data.Aeson.Pointer import Pointer  #28 (line in Coconut source)


@deriving(Read)  #31 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('Operation'))  #32 (line in Coconut source)
class _coconut_union_Operation(_coconut.union_base):  #32 (line in Coconut source)
    """
    data Operation
      = Add {changePointer :: Pointer, changeValue :: Value}
      | Cpy {changePointer :: Pointer, fromPointer :: Pointer}
      | Mov {changePointer :: Pointer, fromPointer :: Pointer}
      | Rem {changePointer :: Pointer}
      | Rep {changePointer :: Pointer, changeValue :: Value}
      | Tst {changePointer :: Pointer, changeValue :: Value}
    -- adding, copying, moving, removing, replacing, and testing for a value
    """  #42 (line in Coconut source)
    __slots__ = ()  #32 (line in Coconut source)
    if TYPE_CHECKING:  #32 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Add], _coconut.typing.Type[Cpy], _coconut.typing.Type[Mov], _coconut.typing.Type[Rem], _coconut.typing.Type[Rep], _coconut.typing.Type[Tst]], ...]]'  #32 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Operation]]'  #32 (line in Coconut source)
    else:  #32 (line in Coconut source)
        _coconut_union_variants = ('Add', 'Cpy', 'Mov', 'Rem', 'Rep', 'Tst')  #32 (line in Coconut source)

    @_coconut_tco  #51 (line in Coconut source)
    def __toJSON__(self: Operation) -> Value:  # pyright: ignore[reportGeneralTypeIssues]  #51 (line in Coconut source)
        return _coconut_tail_call_of(object)([  #52 (line in Coconut source)
            ("op", _NAMES[type(self)]), *(  #53 (line in Coconut source)
                (_FIELDS[name], x)  #55 (line in Coconut source)
                for name, x in zip(self._fields, tuple.__iter__(self)))])  #56 (line in Coconut source)


    @staticmethod  #60 (line in Coconut source)
    @_coconut_tco  #61 (line in Coconut source)
    def __parseJSON__(v: Value) -> Either[str, Operation]:  #61 (line in Coconut source)
        if not (isinstance)(v, Object):  #62 (line in Coconut source)
            return _coconut_tail_call_of(typeMismatch)("Operation", v)  #63 (line in Coconut source)
        found = [  #64 (line in Coconut source)
            tp for tp, name in _NAMES.items() if v.items.get("op") == String(name)]  #65 (line in Coconut source)
        if not found:  #67 (line in Coconut source)
            text = encode(v).decode("utf-8")  #68 (line in Coconut source)
            return _coconut_tail_call_of(Left)(f"Expected a JSON patch operation, encountered: {text}")  #69 (line in Coconut source)
        parsed = mapM(  #70 (line in Coconut source)
            lambda name: (  #71 (line in Coconut source)
                field(  #72 (line in Coconut source)
                    v.items,  #73 (line in Coconut source)
                    _FIELDS[name],  #74 (line in Coconut source)
                    Value if name == "changeValue" else Pointer)),  #75 (line in Coconut source)
            found[0]._fields)  #78 (line in Coconut source)
        return _coconut_tail_call_of(parsed.__fmap__)(lambda fields: T.cast(T.Any, found[0])(*fields))  #80 (line in Coconut source)


    #: -- what each operation is in JSON, and each of its fields

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #32 (line in Coconut source)
class Add(_coconut_union_Operation, _coconut.NamedTuple("Add", [("changePointer", 'Pointer'), ("changeValue", 'Value')]), _coconut.union_variant):  #43 (line in Coconut source)
    __slots__ = ()  #43 (line in Coconut source)
    _coconut_is_data = True  #43 (line in Coconut source)
    __match_args__ = ('changePointer', 'changeValue')  #43 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #43 (line in Coconut source)
    def __eq__(self, other):  #43 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #43 (line in Coconut source)
    def __hash__(self):  #43 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #43 (line in Coconut source)
    if not TYPE_CHECKING:  #43 (line in Coconut source)
        changePointer: Pointer  #43 (line in Coconut source)
        changeValue: Value  #43 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #43 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #43 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #43 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #43 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #43 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (changePointer, changeValue,) = _coconut.data_field_getters(2)  #43 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #43 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('changePointer', 'changeValue'))  #43 (line in Coconut source)
class Cpy(_coconut_union_Operation, _coconut.NamedTuple("Cpy", [("changePointer", 'Pointer'), ("fromPointer", 'Pointer')]), _coconut.union_variant):  #44 (line in Coconut source)
    __slots__ = ()  #44 (line in Coconut source)
    _coconut_is_data = True  #44 (line in Coconut source)
    __match_args__ = ('changePointer', 'fromPointer')  #44 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #44 (line in Coconut source)
    def __eq__(self, other):  #44 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #44 (line in Coconut source)
    def __hash__(self):  #44 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #44 (line in Coconut source)
    if not TYPE_CHECKING:  #44 (line in Coconut source)
        changePointer: Pointer  #44 (line in Coconut source)
        fromPointer: Pointer  #44 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #44 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #44 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #44 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #44 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #44 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (changePointer, fromPointer,) = _coconut.data_field_getters(2)  #44 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #44 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('changePointer', 'fromPointer'))  #44 (line in Coconut source)
class Mov(_coconut_union_Operation, _coconut.NamedTuple("Mov", [("changePointer", 'Pointer'), ("fromPointer", 'Pointer')]), _coconut.union_variant):  #45 (line in Coconut source)
    __slots__ = ()  #45 (line in Coconut source)
    _coconut_is_data = True  #45 (line in Coconut source)
    __match_args__ = ('changePointer', 'fromPointer')  #45 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #45 (line in Coconut source)
    def __eq__(self, other):  #45 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #45 (line in Coconut source)
    def __hash__(self):  #45 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #45 (line in Coconut source)
    if not TYPE_CHECKING:  #45 (line in Coconut source)
        changePointer: Pointer  #45 (line in Coconut source)
        fromPointer: Pointer  #45 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #45 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #45 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #45 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #45 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #45 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (changePointer, fromPointer,) = _coconut.data_field_getters(2)  #45 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #45 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('changePointer', 'fromPointer'))  #45 (line in Coconut source)
class Rem(_coconut_union_Operation, _coconut.NamedTuple("Rem", [("changePointer", 'Pointer')]), _coconut.union_variant):  #46 (line in Coconut source)
    __slots__ = ()  #46 (line in Coconut source)
    _coconut_is_data = True  #46 (line in Coconut source)
    __match_args__ = ('changePointer',)  #46 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #46 (line in Coconut source)
    def __eq__(self, other):  #46 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #46 (line in Coconut source)
    def __hash__(self):  #46 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #46 (line in Coconut source)
    if not TYPE_CHECKING:  #46 (line in Coconut source)
        changePointer: Pointer  #46 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #46 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #46 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #46 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #46 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #46 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (changePointer,) = _coconut.data_field_getters(1)  #46 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #46 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('changePointer',))  #46 (line in Coconut source)
class Rep(_coconut_union_Operation, _coconut.NamedTuple("Rep", [("changePointer", 'Pointer'), ("changeValue", 'Value')]), _coconut.union_variant):  #47 (line in Coconut source)
    __slots__ = ()  #47 (line in Coconut source)
    _coconut_is_data = True  #47 (line in Coconut source)
    __match_args__ = ('changePointer', 'changeValue')  #47 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #47 (line in Coconut source)
    def __eq__(self, other):  #47 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #47 (line in Coconut source)
    def __hash__(self):  #47 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #47 (line in Coconut source)
    if not TYPE_CHECKING:  #47 (line in Coconut source)
        changePointer: Pointer  #47 (line in Coconut source)
        changeValue: Value  #47 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #47 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #47 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #47 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #47 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #47 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (changePointer, changeValue,) = _coconut.data_field_getters(2)  #47 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #47 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('changePointer', 'changeValue'))  #47 (line in Coconut source)
class Tst(_coconut_union_Operation, _coconut.NamedTuple("Tst", [("changePointer", 'Pointer'), ("changeValue", 'Value')]), _coconut.union_variant):  #48 (line in Coconut source)
    __slots__ = ()  #48 (line in Coconut source)
    _coconut_is_data = True  #48 (line in Coconut source)
    __match_args__ = ('changePointer', 'changeValue')  #48 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #48 (line in Coconut source)
    def __eq__(self, other):  #48 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #48 (line in Coconut source)
    def __hash__(self):  #48 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #48 (line in Coconut source)
    if not TYPE_CHECKING:  #48 (line in Coconut source)
        changePointer: Pointer  #48 (line in Coconut source)
        changeValue: Value  #48 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #48 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #48 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #48 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #48 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #48 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (changePointer, changeValue,) = _coconut.data_field_getters(2)  #48 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #48 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('changePointer', 'changeValue'))  #48 (line in Coconut source)

if TYPE_CHECKING:  #32 (line in Coconut source)
    Operation: _coconut.typing.TypeAlias = Add | Cpy | Mov | Rem | Rep | Tst  #32 (line in Coconut source)
else:  #32 (line in Coconut source)
    _coconut_union_Operation.__union_variants__ = (Add, Cpy, Mov, Rem, Rep, Tst)  #32 (line in Coconut source)
    _coconut_union_Operation.__union__ = _coconut_union_Operation  #32 (line in Coconut source)
    Operation = _coconut_union_Operation  #32 (line in Coconut source)

_NAMES: T.Mapping[T.Any, str] = {  #84 (line in Coconut source)
    Add: "add", Cpy: "copy", Mov: "move", Rem: "remove", Rep: "replace", Tst: "test"}  #85 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #84 (line in Coconut source)
_FIELDS = {"changePointer": "path", "changeValue": "value", "fromPointer": "from"}  #87 (line in Coconut source)


@deriving(Read)  #90 (line in Coconut source)
class Patch(_coconut.NamedTuple("Patch", [("patchOperations", 'T.List[Operation]')])):  #91 (line in Coconut source)
    """
    newtype Patch = Patch {patchOperations :: [Operation]}
    """  #94 (line in Coconut source)

    __slots__ = ()  #91 (line in Coconut source)
    _coconut_is_data = True  #91 (line in Coconut source)
    __match_args__ = ('patchOperations',)  #91 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #91 (line in Coconut source)
    def __eq__(self, other):  #91 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #91 (line in Coconut source)
    def __hash__(self):  #91 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #91 (line in Coconut source)
    if not TYPE_CHECKING:  #91 (line in Coconut source)
        patchOperations: T.List[Operation]  #91 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #91 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #91 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #91 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #91 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #91 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (patchOperations,) = _coconut.data_field_getters(1)  #91 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #91 (line in Coconut source)

    @_coconut_tco  #96 (line in Coconut source)
    def __mappend__(self, other: Patch) -> Patch:  #96 (line in Coconut source)
        return _coconut_tail_call_of(Patch)([*self.patchOperations, *other.patchOperations])  #97 (line in Coconut source)


    @staticmethod  #99 (line in Coconut source)
    @_coconut_tco  #100 (line in Coconut source)
    def __mempty__() -> Patch:  #100 (line in Coconut source)
        return _coconut_tail_call_of(Patch)([])  #100 (line in Coconut source)


    @_coconut_tco  #102 (line in Coconut source)
    def __toJSON__(self) -> Value:  #102 (line in Coconut source)
        return _coconut_tail_call_of(toJSON)(self.patchOperations)  #102 (line in Coconut source)


    @staticmethod  #104 (line in Coconut source)
    @_coconut_tco  #105 (line in Coconut source)
    def __parseJSON__(v: Value) -> Either[str, Patch]:  #105 (line in Coconut source)
        _coconut_type_expr_0 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[Operation]  #108 (line in Coconut source)
        return _coconut_tail_call_of(modifyFailure)(  #106 (line in Coconut source)
            (_coconut_left_section(_coconut.operator.add, "Could not parse patch: ")),  #107 (line in Coconut source)
            parseJSON(_coconut.Annotated['_coconut.typing.Sequence[Operation]', _coconut_type_expr_0], v).__fmap__(lambda ops: Patch(list(ops))) if (isinstance)(v, Array) else (  #108 (line in Coconut source)
                typeMismatch("Array", v)))  #109 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('patchOperations',))  #106 (line in Coconut source)

def modifyPointer(func: _coconut.typing.Callable[[Pointer], Pointer], op: Operation) -> Operation:  #114 (line in Coconut source)
    """
    modifyPointer :: (Pointer -> Pointer) -> Operation -> Operation
    """  #117 (line in Coconut source)
    return T.cast(T.Any, type(op))(  #118 (line in Coconut source)
        *(func(x) if (isinstance)(x, Pointer) else x for x in tuple.__iter__(op)))  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modifyPointer)  #114 (line in Coconut source)


@_coconut_tco  #123 (line in Coconut source)
def modifyPointers(func: _coconut.typing.Callable[[Pointer], Pointer], patch: Patch) -> Patch:  #123 (line in Coconut source)
    """
    modifyPointers :: (Pointer -> Pointer) -> Patch -> Patch
    """  #126 (line in Coconut source)
    return _coconut_tail_call_of(Patch)([modifyPointer(func, op) for op in patch.patchOperations])  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modifyPointers)  #123 (line in Coconut source)


def isAdd(op: Operation) -> bool:  #130 (line in Coconut source)
    """
    isAdd :: Operation -> Bool
    """  #133 (line in Coconut source)
    return (_coconut.isinstance)(op, Add)  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isAdd)  #130 (line in Coconut source)


def isCpy(op: Operation) -> bool:  #137 (line in Coconut source)
    """
    isCpy :: Operation -> Bool
    """  #140 (line in Coconut source)
    return (_coconut.isinstance)(op, Cpy)  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isCpy)  #137 (line in Coconut source)


def isMov(op: Operation) -> bool:  #144 (line in Coconut source)
    """
    isMov :: Operation -> Bool
    """  #147 (line in Coconut source)
    return (_coconut.isinstance)(op, Mov)  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isMov)  #144 (line in Coconut source)


def isRem(op: Operation) -> bool:  #151 (line in Coconut source)
    """
    isRem :: Operation -> Bool
    """  #154 (line in Coconut source)
    return (_coconut.isinstance)(op, Rem)  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isRem)  #151 (line in Coconut source)


def isRep(op: Operation) -> bool:  #158 (line in Coconut source)
    """
    isRep :: Operation -> Bool
    """  #161 (line in Coconut source)
    return (_coconut.isinstance)(op, Rep)  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isRep)  #158 (line in Coconut source)


def isTst(op: Operation) -> bool:  #165 (line in Coconut source)
    """
    isTst :: Operation -> Bool
    """  #168 (line in Coconut source)
    return (_coconut.isinstance)(op, Tst)  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isTst)  #165 (line in Coconut source)


__all__ = [  #172 (line in Coconut source)
    "Patch", "Operation", "Add", "Cpy", "Mov", "Rem", "Rep", "Tst", "modifyPointer",  #173 (line in Coconut source)
    "modifyPointers", "isAdd", "isRem", "isRep", "isMov", "isCpy", "isTst"]  #174 (line in Coconut source)
