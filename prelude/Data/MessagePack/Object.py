#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd9583fae

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Data/MessagePack/Object.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.MessagePack.Object (the msgpack package): what can be written in
MessagePack, and which types can be turned into that.

An Object is a plain value: None, a bool, an int, a float, a str, bytes, a list
of Objects, a dict of them (or an Assoc of pairs, if some of its keys can't be
in a dict, or are there twice), or an ObjectExt. In Haskell, it's a type with a
constructor for each of these.

Any data type, union, or dataclass can be written too, as Haskell's derived
instances do it: its fields are a list, or on their own if there's just one,
and a union's constructor is its number, in a pair with the fields if it has
any. A type of your own can be written in another way by defining
__toObject__, and __fromObject__, a static method that takes an Object (and the
type's arguments, if it's generic) and returns a Maybe:

    data Color(red: int, green: int, blue: int):
        def __toObject__(self) -> Object = bytes(self)

        @staticmethod
        def __fromObject__(obj: Object) -> Maybe[Color] =
            fromObject(bytes, obj).__fmap__(bs => Color(*bs))
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



import collections.abc as _abc  #25 (line in Coconut source)
import dataclasses as _dataclasses  #26 (line in Coconut source)
if TYPE_CHECKING:  #27 (line in Coconut source)
    import typing as T  #27 (line in Coconut source)
else:  #27 (line in Coconut source)
    try:  #27 (line in Coconut source)
        T = _coconut.typing  #27 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #27 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #27 (line in Coconut source)
from fractions import Fraction as _Fraction  #28 (line in Coconut source)

from prelude.base.instances import defines  #30 (line in Coconut source)
from prelude.base.instances import method  #30 (line in Coconut source)
from prelude.base.instances import noInstance  #30 (line in Coconut source)
from prelude.base.newtype import Wrapper  #31 (line in Coconut source)
from prelude.base.types import Just  #32 (line in Coconut source)
from prelude.base.types import Maybe  #32 (line in Coconut source)
from prelude.base.types import Nothing  #32 (line in Coconut source)
from prelude.base.types import nothing  #32 (line in Coconut source)
from prelude.Data.Binary.Get import Get  #33 (line in Coconut source)
from prelude.Data.Binary.Get import getWord8  #33 (line in Coconut source)
from prelude.Data.Binary.Get import lookAhead  #33 (line in Coconut source)
from prelude.Data.Binary.Put import Put  #34 (line in Coconut source)
from prelude.Data.List.NonEmpty import NonEmpty  #35 (line in Coconut source)
from prelude.Data.MessagePack.Assoc import Assoc  #36 (line in Coconut source)
from prelude.Data.MessagePack.Get import getArray  #37 (line in Coconut source)
from prelude.Data.MessagePack.Get import getBin  #37 (line in Coconut source)
from prelude.Data.MessagePack.Get import getBool  #37 (line in Coconut source)
from prelude.Data.MessagePack.Get import getDouble  #37 (line in Coconut source)
from prelude.Data.MessagePack.Get import getExt  #37 (line in Coconut source)
from prelude.Data.MessagePack.Get import getFloat  #37 (line in Coconut source)
from prelude.Data.MessagePack.Get import getInt  #37 (line in Coconut source)
from prelude.Data.MessagePack.Get import getMap  #37 (line in Coconut source)
from prelude.Data.MessagePack.Get import getNil  #37 (line in Coconut source)
from prelude.Data.MessagePack.Get import getStr  #37 (line in Coconut source)
from prelude.Data.MessagePack.Put import putArray  #49 (line in Coconut source)
from prelude.Data.MessagePack.Put import putBin  #49 (line in Coconut source)
from prelude.Data.MessagePack.Put import putBool  #49 (line in Coconut source)
from prelude.Data.MessagePack.Put import putDouble  #49 (line in Coconut source)
from prelude.Data.MessagePack.Put import putExt  #49 (line in Coconut source)
from prelude.Data.MessagePack.Put import putInt  #49 (line in Coconut source)
from prelude.Data.MessagePack.Put import putMap  #49 (line in Coconut source)
from prelude.Data.MessagePack.Put import putNil  #49 (line in Coconut source)
from prelude.Data.MessagePack.Put import putStr  #49 (line in Coconut source)
from prelude.typevars import TypeForm  #60 (line in Coconut source)
from prelude.util import _union_of  #61 (line in Coconut source)
from prelude.util import _union_variants  #61 (line in Coconut source)
from prelude.util import field_names  #61 (line in Coconut source)
from prelude.util import field_types  #61 (line in Coconut source)
from prelude.util import type_parts  #61 (line in Coconut source)


class ObjectExt(_coconut.NamedTuple("ObjectExt", [("kind", 'int'), ("contents", 'bytes')])):  #64 (line in Coconut source)
    """
    ObjectExt :: Word8 -> ByteString -> Object
    -- something else, whose kind is a number
    """  #68 (line in Coconut source)


    #: data Object
    __slots__ = ()  #64 (line in Coconut source)
    _coconut_is_data = True  #64 (line in Coconut source)
    __match_args__ = ('kind', 'contents')  #64 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #64 (line in Coconut source)
    def __eq__(self, other):  #64 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #64 (line in Coconut source)
    def __hash__(self):  #64 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #64 (line in Coconut source)
    if not TYPE_CHECKING:  #64 (line in Coconut source)
        kind: int  #64 (line in Coconut source)
        contents: bytes  #64 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #64 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #64 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #64 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #64 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #64 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (kind, contents,) = _coconut.data_field_getters(2)  #64 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #64 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('kind', 'contents'))  #64 (line in Coconut source)

if TYPE_CHECKING:  #72 (line in Coconut source)
    Object = _coconut.TypeAliasType("Object", 'T.Any')  # type: _coconut.typing.TypeAlias  #72 (line in Coconut source)
else:  #72 (line in Coconut source)
    Object = _coconut_type_alias('Object', 'T.Any', _coconut.globals())  #72 (line in Coconut source)



class MessagePack(T.Protocol):  #75 (line in Coconut source)
    """
    class MessagePack a where
        toObject   :: a -> Object
        fromObject :: Object -> Maybe a
    -- overridden by __toObject__ and __fromObject__
    """  #81 (line in Coconut source)
    def __toObject__(self) -> Object:  #82 (line in Coconut source)
        ...  #82 (line in Coconut source)


    @staticmethod  #84 (line in Coconut source)
    def __fromObject__(obj: Object, /) -> Maybe[T.Any]:  #85 (line in Coconut source)
        ...  #85 (line in Coconut source)


    # Bytes:



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #85 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #85 (line in Coconut source)

if TYPE_CHECKING:  #91 (line in Coconut source)
    @_coconut_tco  #91 (line in Coconut source)
    def putObject(obj: Object) -> Put:  #91 (line in Coconut source)
        """putObject :: Object -> Put"""  #91 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Assoc, 'Assoc', 1)  # type: _coconut_matched_fields  #103 (line in Coconut source)
        if obj is None:  #94 (line in Coconut source)
            return putNil  #94 (line in Coconut source)
        if _coconut.isinstance(obj, bool):  #95 (line in Coconut source)
            b = obj  #95 (line in Coconut source)
            return putBool(b)  #95 (line in Coconut source)
        if _coconut.isinstance(obj, int):  #96 (line in Coconut source)
            n = obj  #96 (line in Coconut source)
            return putInt(n)  #96 (line in Coconut source)
        if _coconut.isinstance(obj, float):  #97 (line in Coconut source)
            x = obj  #97 (line in Coconut source)
            return putDouble(x)  #97 (line in Coconut source)
        if _coconut.isinstance(obj, str):  #98 (line in Coconut source)
            s = obj  #98 (line in Coconut source)
            return putStr(s)  #98 (line in Coconut source)
        if _coconut.isinstance(obj, bytes):  #99 (line in Coconut source)
            _coconut_case_bs_0 = obj  #99 (line in Coconut source)
            return putBin(_coconut_case_bs_0)  #99 (line in Coconut source)
        if _coconut.isinstance(obj, ObjectExt):  #100 (line in Coconut source)
            kind = obj.kind  #100 (line in Coconut source)
            _coconut_case_bs_1 = obj.contents  #100 (line in Coconut source)
            return putExt(kind, _coconut_case_bs_1)  #100 (line in Coconut source)
        if _coconut.isinstance(obj, list):  #101 (line in Coconut source)
            _coconut_case_xs_0 = obj  #101 (line in Coconut source)
            return putArray(putObject, _coconut_case_xs_0)  #101 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(_abc.Mapping, _coconut.typing.cast(_abc.Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #102 (line in Coconut source)
        if _coconut.is_instance(obj, _coconut_case_instance_0):  #102 (line in Coconut source)
            _coconut_case_xs_1 = obj  #102 (line in Coconut source)
            return putMap(putObject, putObject, list(_coconut_case_xs_1.items()))  #102 (line in Coconut source)
        if _coconut.isinstance(obj, Assoc):  #103 (line in Coconut source)
            pairs = _coconut.data_fields_tuple(_coconut.fields_of(Assoc)(obj))[0]  #103 (line in Coconut source)
            return putMap(putObject, putObject, pairs)  #103 (line in Coconut source)
        raise TypeError(f"not an Object: {obj!r}")  #105 (line in Coconut source)


else:  #91 (line in Coconut source)
    @_coconut_tco  #91 (line in Coconut source)
    @_coconut_match_params('0 obj', {"obj": 'Object', "return": 'Put'})  #91 (line in Coconut source)
    def putObject(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #91 (line in Coconut source)
        """putObject :: Object -> Put"""  #91 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #91 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #91 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #91 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #91 (line in Coconut source)
        if not _coconut_match_check_0:  #94 (line in Coconut source)
            if _coconut_match_args_len == 1:  #94 (line in Coconut source)
                if _coconut_match_args[0] is None:  #94 (line in Coconut source)
                    if not _coconut_match_kwargs:  #94 (line in Coconut source)
                        _coconut_match_check_0 = True  #94 (line in Coconut source)
            if _coconut_match_check_0:  #94 (line in Coconut source)

                return putNil  #94 (line in Coconut source)

        if not _coconut_match_check_0:  #95 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #95 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("b" in _coconut_match_kwargs)):  #95 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("b")  #95 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_0, bool):  #95 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_0  #95 (line in Coconut source)
                    if not _coconut_match_kwargs:  #95 (line in Coconut source)
                        _coconut_match_check_0 = True  #95 (line in Coconut source)
            if _coconut_match_check_0:  #95 (line in Coconut source)
                b = _coconut_match_set_name_b  #95 (line in Coconut source)

                return _coconut_tail_call_of(putBool)(b)  #95 (line in Coconut source)

        if not _coconut_match_check_0:  #96 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #96 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)):  #96 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #96 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_1, int):  #96 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_1  #96 (line in Coconut source)
                    if not _coconut_match_kwargs:  #96 (line in Coconut source)
                        _coconut_match_check_0 = True  #96 (line in Coconut source)
            if _coconut_match_check_0:  #96 (line in Coconut source)
                n = _coconut_match_set_name_n  #96 (line in Coconut source)

                return _coconut_tail_call_of(putInt)(n)  #96 (line in Coconut source)

        if not _coconut_match_check_0:  #97 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #97 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #97 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #97 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_2, float):  #97 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_2  #97 (line in Coconut source)
                    if not _coconut_match_kwargs:  #97 (line in Coconut source)
                        _coconut_match_check_0 = True  #97 (line in Coconut source)
            if _coconut_match_check_0:  #97 (line in Coconut source)
                x = _coconut_match_set_name_x  #97 (line in Coconut source)

                return _coconut_tail_call_of(putDouble)(x)  #97 (line in Coconut source)

        if not _coconut_match_check_0:  #98 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #98 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #98 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #98 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_3, str):  #98 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_3  #98 (line in Coconut source)
                    if not _coconut_match_kwargs:  #98 (line in Coconut source)
                        _coconut_match_check_0 = True  #98 (line in Coconut source)
            if _coconut_match_check_0:  #98 (line in Coconut source)
                s = _coconut_match_set_name_s  #98 (line in Coconut source)

                return _coconut_tail_call_of(putStr)(s)  #98 (line in Coconut source)

        if not _coconut_match_check_0:  #99 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #99 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("bs" in _coconut_match_kwargs)):  #99 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("bs")  #99 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_4, bytes):  #99 (line in Coconut source)
                    _coconut_match_set_name_bs = _coconut_match_temp_4  #99 (line in Coconut source)
                    if not _coconut_match_kwargs:  #99 (line in Coconut source)
                        _coconut_match_check_0 = True  #99 (line in Coconut source)
            if _coconut_match_check_0:  #99 (line in Coconut source)
                bs = _coconut_match_set_name_bs  #99 (line in Coconut source)

                return _coconut_tail_call_of(putBin)(bs)  #99 (line in Coconut source)

        if not _coconut_match_check_0:  #100 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #100 (line in Coconut source)
            if _coconut_match_args_len == 1:  #100 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #100 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, ObjectExt):  #100 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_temp_5 if _coconut_type(_coconut_match_temp_5) is ObjectExt and _coconut.len(_coconut_match_temp_5) == 2 else _coconut_match_data_fields(_coconut_match_temp_5, ObjectExt, 'ObjectExt', 2)  #100 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #100 (line in Coconut source)
                        _coconut_match_set_name_kind = _coconut_match_temp_6[0]  #100 (line in Coconut source)
                        _coconut_match_set_name_bs = _coconut_match_temp_6[1]  #100 (line in Coconut source)
                        if not _coconut_match_kwargs:  #100 (line in Coconut source)
                            _coconut_match_check_0 = True  #100 (line in Coconut source)
            if _coconut_match_check_0:  #100 (line in Coconut source)
                kind = _coconut_match_set_name_kind  #100 (line in Coconut source)
                bs = _coconut_match_set_name_bs  #100 (line in Coconut source)

                return _coconut_tail_call_of(putExt)(kind, bs)  #100 (line in Coconut source)

        if not _coconut_match_check_0:  #101 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #101 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)):  #101 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #101 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_7, list):  #101 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_7  #101 (line in Coconut source)
                    if not _coconut_match_kwargs:  #101 (line in Coconut source)
                        _coconut_match_check_0 = True  #101 (line in Coconut source)
            if _coconut_match_check_0:  #101 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #101 (line in Coconut source)

                return _coconut_tail_call_of(putArray)(putObject, xs)  #101 (line in Coconut source)

        if not _coconut_match_check_0:  #102 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #102 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)):  #102 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #102 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_8, _abc.Mapping):  #102 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_8  #102 (line in Coconut source)
                    if not _coconut_match_kwargs:  #102 (line in Coconut source)
                        _coconut_match_check_0 = True  #102 (line in Coconut source)
            if _coconut_match_check_0:  #102 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #102 (line in Coconut source)

                return _coconut_tail_call_of(putMap)(putObject, putObject, list(xs.items()))  #102 (line in Coconut source)

        if not _coconut_match_check_0:  #103 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #103 (line in Coconut source)
            if _coconut_match_args_len == 1:  #103 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #103 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, Assoc if TYPE_CHECKING or _coconut_type(Assoc) is _coconut_type else _coconut_checkable(Assoc)):  #103 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, Assoc, 'Assoc', 1)  # type: _coconut_matched_fields  #103 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #103 (line in Coconut source)
                        _coconut_match_set_name_pairs = _coconut_match_temp_10[0]  #103 (line in Coconut source)
                        if not _coconut_match_kwargs:  #103 (line in Coconut source)
                            _coconut_match_check_0 = True  #103 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_10 is None:  #103 (line in Coconut source)
                        _coconut_match_check_0 = None  #103 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_9, Assoc, 'Assoc', 1, ())  #103 (line in Coconut source)
            if _coconut_match_check_0:  #103 (line in Coconut source)
                pairs = _coconut_match_set_name_pairs  #103 (line in Coconut source)

                return _coconut_tail_call_of(putMap)(putObject, putObject, pairs)  #103 (line in Coconut source)

        if not _coconut_match_check_0:  #104 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #104 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("obj" in _coconut_match_kwargs)):  #104 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("obj")  #104 (line in Coconut source)
                _coconut_match_set_name_obj = _coconut_match_temp_11  #104 (line in Coconut source)
                if not _coconut_match_kwargs:  #104 (line in Coconut source)
                    _coconut_match_check_0 = True  #104 (line in Coconut source)
            if _coconut_match_check_0:  #104 (line in Coconut source)
                obj = _coconut_match_set_name_obj  #104 (line in Coconut source)

                raise TypeError(f"not an Object: {obj!r}")  #105 (line in Coconut source)



        if not _coconut_match_check_0:  #91 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def putObject', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #91 (line in Coconut source)




@_coconut_tco  #108 (line in Coconut source)
def _object_after(tag: int) -> Get[Object]:  #108 (line in Coconut source)
    """The one kind of thing that can start with that byte."""  #109 (line in Coconut source)
    if tag < 0x80 or tag >= 0xe0 or 0xcc <= tag <= 0xd3:  #110 (line in Coconut source)
        return getInt  #110 (line in Coconut source)
    if (tag <  #110 (line in Coconut source)
        0x90):  #111 (line in Coconut source)
        return _map  #110 (line in Coconut source)
    if tag < 0xa0 or 0xdc <= tag <= 0xdd:  #110 (line in Coconut source)
        return _array  #112 (line in Coconut source)
    if (tag <  #110 (line in Coconut source)
        0xc0 or 0xd9 <= tag <= 0xdb):  #113 (line in Coconut source)
        return getStr  #114 (line in Coconut source)
    if 0xde <= tag <= 0xdf:  #110 (line in Coconut source)
        return _map  #110 (line in Coconut source)
    return _coconut_tail_call_of(_others.get)(  #110 (line in Coconut source)
        tag, Get.__fail__(f"nothing starts with the byte 0x{tag:02x}"))  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_object_after)  #108 (line in Coconut source)


@_coconut_tco  #119 (line in Coconut source)
def _as_map(pairs: T.List[(_coconut.typing.Tuple[Object, Object])]) -> Object:  #119 (line in Coconut source)
    """A dict, if it can be one."""  #120 (line in Coconut source)
    found = safe_call(dict, pairs)  #121 (line in Coconut source)
    if found and len(T.cast(T.Any, found.result)) == len(pairs):  #124 (line in Coconut source)
        return found.result  #124 (line in Coconut source)
    return _coconut_tail_call_of(Assoc)(pairs)  #125 (line in Coconut source)


#: getObject :: Get Object
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_as_map)  #119 (line in Coconut source)


getObject: Get[Object] = lookAhead(getWord8).__bind__(_object_after)  #130 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #130 (line in Coconut source)

_array: Get[Object] = getArray(getObject)  #132 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #132 (line in Coconut source)

_map: Get[Object] = getMap(getObject, getObject).__fmap__(_as_map)  #134 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #134 (line in Coconut source)

_ext: Get[Object] = getExt.__fmap__(lambda ext: ObjectExt(*ext))  #136 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #136 (line in Coconut source)

_others: T.Dict[int, Get[Object]] = {  #138 (line in Coconut source)
    0xc0: getNil.__fmap__(const(None)),  #139 (line in Coconut source)
    0xc2: getBool,  #140 (line in Coconut source)
    0xc3: getBool,  #141 (line in Coconut source)
    **{tag: getBin for tag in range(0xc4, 0xc7)},  #142 (line in Coconut source)
    **{tag: _ext for tag in (*range(0xc7, 0xca), *range(0xd4, 0xd9))},  #143 (line in Coconut source)
    0xca: getFloat,  #144 (line in Coconut source)
    0xcb: getDouble}  #145 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #138 (line in Coconut source)


# Values to Objects:


if TYPE_CHECKING:  #152 (line in Coconut source)
    @_coconut_tco  #152 (line in Coconut source)
    def toObject(x: T.Any) -> Object:  #152 (line in Coconut source)
        """
    toObject :: MessagePack a => a -> Object
    """  #152 (line in Coconut source)

        _coconut_case_fields_1 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #160 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #161 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Assoc, 'Assoc', 1)  # type: _coconut_matched_fields  #162 (line in Coconut source)
        _coconut_case_x_0 = x  #157 (line in Coconut source)
        if (defines)(_coconut_case_x_0, "__toObject__"):  #157 (line in Coconut source)
            return method(_coconut_case_x_0, "__toObject__")()  #157 (line in Coconut source)
        _coconut_case_x_1 = _coconut_sentinel  #158 (line in Coconut source)
        if _coconut_case_x_1 is None or type(_coconut_case_x_1) is tuple and not _coconut_case_x_1:  #158 (line in Coconut source)
            return None  #158 (line in Coconut source)
        _coconut_case_item_0 = x  #159 (line in Coconut source)
        if _coconut.bool():  #159 (line in Coconut source)
            _coconut_case_x_2 = _coconut_sentinel  #159 (line in Coconut source)
            return _coconut_case_x_2  #159 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #160 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_1):  #160 (line in Coconut source)
            return None  #160 (line in Coconut source)
        if _coconut.isinstance(x, Just):  #161 (line in Coconut source)
            _coconut_case_x_3 = _coconut_sentinel  #161 (line in Coconut source)
            return toObject(_coconut_case_x_3)  #161 (line in Coconut source)
        if _coconut.isinstance(x, Assoc):  #162 (line in Coconut source)
            pairs = _coconut_sentinel  #162 (line in Coconut source)
            return Assoc([(toObject(k), toObject(x)) for k, x in _pairs(pairs)])  #162 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(_abc.Mapping, _coconut.typing.cast(_abc.Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #163 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_2):  #163 (line in Coconut source)
            _coconut_case_x_4 = _coconut_sentinel  #163 (line in Coconut source)
            return _as_map([(toObject(k), toObject(v)) for k, v in _coconut_case_x_4.items()])  #164 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(Wrapper, _coconut.typing.cast(Wrapper, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #165 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_3):  #165 (line in Coconut source)
            _coconut_case_x_5 = _coconut_sentinel  #165 (line in Coconut source)
            return toObject(_coconut_case_x_5.unwrap())  #165 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(_Fraction, _coconut.typing.cast(_Fraction, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #166 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_4):  #166 (line in Coconut source)
            _coconut_case_x_6 = _coconut_sentinel  #166 (line in Coconut source)
            return [_coconut_case_x_6.numerator, _coconut_case_x_6.denominator]  #166 (line in Coconut source)
        _coconut_case_instance_5 = _coconut.instance_of(NonEmpty, _coconut.typing.cast(NonEmpty, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #167 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_5):  #167 (line in Coconut source)
            _coconut_case_x_7 = _coconut_sentinel  #167 (line in Coconut source)
            return list(map(toObject, [_coconut_case_x_7.head, *_coconut_case_x_7.tail]))  #167 (line in Coconut source)
        _coconut_case_x_8 = _coconut_sentinel  #168 (line in Coconut source)
        if type(_coconut_case_x_8) is not tuple and (  #170 (line in Coconut source)
            (hasattr)(type(_coconut_case_x_8), "_fields") or _dataclasses.is_dataclass(_coconut_case_x_8)):  #171 (line in Coconut source)
            fields = _on_its_own([  #173 (line in Coconut source)
                toObject(getattr(_coconut_case_x_8, name)) for name in field_names(type(_coconut_case_x_8))])  #174 (line in Coconut source)
            cons = _constructors(type(_coconut_case_x_8))  #176 (line in Coconut source)
            which = cons.index(type(_coconut_case_x_8))  #177 (line in Coconut source)
            return (  #178 (line in Coconut source)
                fields  #179 (line in Coconut source)
                if len(cons) == 1  #180 (line in Coconut source)
                else which  #181 (line in Coconut source)
                if not field_names(type(_coconut_case_x_8))  #182 (line in Coconut source)
                else [which, fields])  #183 (line in Coconut source)
        _coconut_case_instance_6 = _coconut.instance_of(_abc.Iterable, _coconut.typing.cast(_abc.Iterable, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #185 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_6):  #185 (line in Coconut source)
            _coconut_case_x_9 = _coconut_sentinel  #185 (line in Coconut source)
            return list(map(toObject, _coconut_case_x_9))  #185 (line in Coconut source)
        _coconut_case_x_10 = _coconut_sentinel  #186 (line in Coconut source)
        return noInstance("MessagePack", _coconut_case_x_10)  #186 (line in Coconut source)


else:  #152 (line in Coconut source)
    @_coconut_tco  #152 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'Object'})  #152 (line in Coconut source)
    def toObject(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #152 (line in Coconut source)
        """
    toObject :: MessagePack a => a -> Object
    """  #152 (line in Coconut source)
        while True:  #152 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #152 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #152 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #152 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #152 (line in Coconut source)
            if not _coconut_match_check_1:  #157 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #157 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #157 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #157 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_12  #157 (line in Coconut source)
                    if not _coconut_match_kwargs:  #157 (line in Coconut source)
                        _coconut_match_check_1 = True  #157 (line in Coconut source)
                if _coconut_match_check_1:  #157 (line in Coconut source)
                    x = _coconut_match_set_name_x  #157 (line in Coconut source)
                    if (defines)(x, "__toObject__"):  #157 (line in Coconut source)

                        return _coconut_tail_call_of(method(x, "__toObject__"))()  #157 (line in Coconut source)
                    else:  #157 (line in Coconut source)
                        _coconut_match_check_1 = False  #157 (line in Coconut source)

            if not _coconut_match_check_1:  #158 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #158 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #158 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #158 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_13  #158 (line in Coconut source)
                    if not _coconut_match_kwargs:  #158 (line in Coconut source)
                        _coconut_match_check_1 = True  #158 (line in Coconut source)
                if _coconut_match_check_1:  #158 (line in Coconut source)
                    x = _coconut_match_set_name_x  #158 (line in Coconut source)
                    if x is None or type(x) is tuple and not x:  #158 (line in Coconut source)

                        return None  #158 (line in Coconut source)
                    else:  #158 (line in Coconut source)
                        _coconut_match_check_1 = False  #158 (line in Coconut source)

            if not _coconut_match_check_1:  #159 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #159 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #159 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #159 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_14, (bool, int, float, str, bytes, ObjectExt)):  #159 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_14  #159 (line in Coconut source)
                        if not _coconut_match_kwargs:  #159 (line in Coconut source)
                            _coconut_match_check_1 = True  #159 (line in Coconut source)
                if _coconut_match_check_1:  #159 (line in Coconut source)
                    x = _coconut_match_set_name_x  #159 (line in Coconut source)

                    return x  #159 (line in Coconut source)

            if not _coconut_match_check_1:  #160 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #160 (line in Coconut source)
                if _coconut_match_args_len == 1:  #160 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[0]  #160 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_15, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #160 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #160 (line in Coconut source)
                        if _coconut_match_temp_16 is not None:  #160 (line in Coconut source)
                            if not _coconut_match_kwargs:  #160 (line in Coconut source)
                                _coconut_match_check_1 = True  #160 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_16 is None:  #160 (line in Coconut source)
                            _coconut_match_check_1 = None  #160 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_15, Nothing, 'Nothing', 0, ())  #160 (line in Coconut source)
                if _coconut_match_check_1:  #160 (line in Coconut source)

                    return None  #160 (line in Coconut source)

            if not _coconut_match_check_1:  #161 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #161 (line in Coconut source)
                if _coconut_match_args_len == 1:  #161 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[0]  #161 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_17, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #161 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_17, Just, 'Just', 1)  # type: _coconut_matched_fields  #161 (line in Coconut source)
                        if _coconut_match_temp_18 is not None:  #161 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_18[0]  #161 (line in Coconut source)
                            if not _coconut_match_kwargs:  #161 (line in Coconut source)
                                _coconut_match_check_1 = True  #161 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_18 is None:  #161 (line in Coconut source)
                            _coconut_match_check_1 = None  #161 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_17, Just, 'Just', 1, ())  #161 (line in Coconut source)
                if _coconut_match_check_1:  #161 (line in Coconut source)
                    x = _coconut_match_set_name_x  #161 (line in Coconut source)

                    try:  #161 (line in Coconut source)
                        _coconut_tre_check_0 = toObject is _coconut_recursive_func_0  #161 (line in Coconut source)
                    except _coconut.NameError:  #161 (line in Coconut source)
                        _coconut_tre_check_0 = False  #161 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #161 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (x,), {}  #161 (line in Coconut source)
                        continue  #161 (line in Coconut source)
                    else:  #161 (line in Coconut source)
                        return _coconut_tail_call_of(toObject)(x)  #161 (line in Coconut source)


            if not _coconut_match_check_1:  #162 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #162 (line in Coconut source)
                if _coconut_match_args_len == 1:  #162 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[0]  #162 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_19, Assoc if TYPE_CHECKING or _coconut_type(Assoc) is _coconut_type else _coconut_checkable(Assoc)):  #162 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_19, Assoc, 'Assoc', 1)  # type: _coconut_matched_fields  #162 (line in Coconut source)
                        if _coconut_match_temp_20 is not None:  #162 (line in Coconut source)
                            _coconut_match_set_name_pairs = _coconut_match_temp_20[0]  #162 (line in Coconut source)
                            if not _coconut_match_kwargs:  #162 (line in Coconut source)
                                _coconut_match_check_1 = True  #162 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_20 is None:  #162 (line in Coconut source)
                            _coconut_match_check_1 = None  #162 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_19, Assoc, 'Assoc', 1, ())  #162 (line in Coconut source)
                if _coconut_match_check_1:  #162 (line in Coconut source)
                    pairs = _coconut_match_set_name_pairs  #162 (line in Coconut source)

                    return _coconut_tail_call_of(Assoc)([(toObject(k), toObject(x)) for k, x in _pairs(pairs)])  #162 (line in Coconut source)

            if not _coconut_match_check_1:  #163 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #163 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #163 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #163 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_21, _abc.Mapping):  #163 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_21  #163 (line in Coconut source)
                        if not _coconut_match_kwargs:  #163 (line in Coconut source)
                            _coconut_match_check_1 = True  #163 (line in Coconut source)
                if _coconut_match_check_1:  #163 (line in Coconut source)
                    x = _coconut_match_set_name_x  #163 (line in Coconut source)

                    return _coconut_tail_call_of(_as_map)([(toObject(k), toObject(v)) for k, v in x.items()])  #164 (line in Coconut source)

            if not _coconut_match_check_1:  #165 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #165 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #165 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #165 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_22, Wrapper):  #165 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_22  #165 (line in Coconut source)
                        if not _coconut_match_kwargs:  #165 (line in Coconut source)
                            _coconut_match_check_1 = True  #165 (line in Coconut source)
                if _coconut_match_check_1:  #165 (line in Coconut source)
                    x = _coconut_match_set_name_x  #165 (line in Coconut source)

                    try:  #165 (line in Coconut source)
                        _coconut_tre_check_0 = toObject is _coconut_recursive_func_0  #165 (line in Coconut source)
                    except _coconut.NameError:  #165 (line in Coconut source)
                        _coconut_tre_check_0 = False  #165 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #165 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (x.unwrap(),), {}  #165 (line in Coconut source)
                        continue  #165 (line in Coconut source)
                    else:  #165 (line in Coconut source)
                        return _coconut_tail_call_of(toObject)(x.unwrap())  #165 (line in Coconut source)


            if not _coconut_match_check_1:  #166 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #166 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #166 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #166 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_23, _Fraction):  #166 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_23  #166 (line in Coconut source)
                        if not _coconut_match_kwargs:  #166 (line in Coconut source)
                            _coconut_match_check_1 = True  #166 (line in Coconut source)
                if _coconut_match_check_1:  #166 (line in Coconut source)
                    x = _coconut_match_set_name_x  #166 (line in Coconut source)

                    return [x.numerator, x.denominator]  #166 (line in Coconut source)

            if not _coconut_match_check_1:  #167 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #167 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #167 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #167 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_24, NonEmpty):  #167 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_24  #167 (line in Coconut source)
                        if not _coconut_match_kwargs:  #167 (line in Coconut source)
                            _coconut_match_check_1 = True  #167 (line in Coconut source)
                if _coconut_match_check_1:  #167 (line in Coconut source)
                    x = _coconut_match_set_name_x  #167 (line in Coconut source)

                    return list(map(toObject, [x.head, *x.tail]))  #167 (line in Coconut source)

            if not _coconut_match_check_1:  #168 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #168 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #168 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #168 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_25  #168 (line in Coconut source)
                    if not _coconut_match_kwargs:  #168 (line in Coconut source)
                        _coconut_match_check_1 = True  #168 (line in Coconut source)
                if _coconut_match_check_1:  #168 (line in Coconut source)
                    x = _coconut_match_set_name_x  #168 (line in Coconut source)
                    if type(x) is not tuple and (  #170 (line in Coconut source)
                        (hasattr)(type(x), "_fields") or _dataclasses.is_dataclass(x)):  #171 (line in Coconut source)

                        fields = _on_its_own([  #173 (line in Coconut source)
                            toObject(getattr(x, name)) for name in field_names(type(x))])  #174 (line in Coconut source)
                        cons = _constructors(type(x))  #176 (line in Coconut source)
                        which = cons.index(type(x))  #177 (line in Coconut source)
                        return (fields  #179 (line in Coconut source)
                            if len(cons) == 1  #180 (line in Coconut source)
                            else which  #181 (line in Coconut source)
                            if not field_names(type(x))  #182 (line in Coconut source)
                            else [which, fields])  #183 (line in Coconut source)
                    else:  #170 (line in Coconut source)
                        _coconut_match_check_1 = False  #168 (line in Coconut source)

            if not _coconut_match_check_1:  #185 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #185 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #185 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #185 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_26, _abc.Iterable):  #185 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_26  #185 (line in Coconut source)
                        if not _coconut_match_kwargs:  #185 (line in Coconut source)
                            _coconut_match_check_1 = True  #185 (line in Coconut source)
                if _coconut_match_check_1:  #185 (line in Coconut source)
                    x = _coconut_match_set_name_x  #185 (line in Coconut source)

                    return list(map(toObject, x))  #185 (line in Coconut source)

            if not _coconut_match_check_1:  #186 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #186 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #186 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #186 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_27  #186 (line in Coconut source)
                    if not _coconut_match_kwargs:  #186 (line in Coconut source)
                        _coconut_match_check_1 = True  #186 (line in Coconut source)
                if _coconut_match_check_1:  #186 (line in Coconut source)
                    x = _coconut_match_set_name_x  #186 (line in Coconut source)

                    return _coconut_tail_call_of(noInstance)("MessagePack", x)  #186 (line in Coconut source)



            if not _coconut_match_check_1:  #152 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def toObject', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #152 (line in Coconut source)
            return None  #152 (line in Coconut source)

    _coconut_recursive_func_0 = toObject  #152 (line in Coconut source)



@_coconut_tco  #189 (line in Coconut source)
def _pairs(x: T.Any) -> _coconut.typing.Iterable[T.Any]:  #189 (line in Coconut source)
    if (isinstance)(x, _abc.Mapping):  #189 (line in Coconut source)
        return _coconut_tail_call_of(x.items)()  #189 (line in Coconut source)
    return x  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pairs)  #189 (line in Coconut source)


if TYPE_CHECKING:  #192 (line in Coconut source)
    def _on_its_own(fields: T.List[Object]) -> Object:  #192 (line in Coconut source)
        """How a constructor's fields are written."""  #192 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((fields,)))  #195 (line in Coconut source)
        if _coconut.isinstance(fields, _coconut.abc.Sequence) and _coconut.len(fields) == 0:  #195 (line in Coconut source)
            return None  #195 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((fields,)))  #196 (line in Coconut source)
        if _coconut.isinstance(fields, _coconut.abc.Sequence) and _coconut.len(fields) == 1:  #196 (line in Coconut source)
            x = fields[0]  # pyright: ignore[reportGeneralTypeIssues]  #196 (line in Coconut source)
            return x  #196 (line in Coconut source)
        xs = fields  #197 (line in Coconut source)
        return xs  #197 (line in Coconut source)


else:  #192 (line in Coconut source)
    @_coconut_match_params('1 fields', {"fields": 'T.List[Object]', "return": 'Object'})  #192 (line in Coconut source)
    def _on_its_own(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #192 (line in Coconut source)
        """How a constructor's fields are written."""  #192 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #192 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #192 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #192 (line in Coconut source)
        if not _coconut_match_check_2:  #195 (line in Coconut source)
            if not TYPE_CHECKING:  #195 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[0]) if (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 1 else -1  #195 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 0:  #195 (line in Coconut source)
                if _coconut_match_args_len == 1:  #195 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_args[0]  #195 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_28, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_28, _coconut.list) or _coconut.isinstance(_coconut_match_temp_28, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_28, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_28) == 0):  #195 (line in Coconut source)
                        if not _coconut_match_kwargs:  #195 (line in Coconut source)
                            _coconut_match_check_2 = True  #195 (line in Coconut source)
                if _coconut_match_check_2:  #195 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_28, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_28, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_28, _coconut.str_like_types)):  #195 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #195 (line in Coconut source)

                    return None  #195 (line in Coconut source)

        if not _coconut_match_check_2:  #196 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #196 (line in Coconut source)
                if _coconut_match_args_len == 1:  #196 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_args[0]  #196 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_29, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_29, _coconut.list) or _coconut.isinstance(_coconut_match_temp_29, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_29, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_29) == 1):  #196 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_29[0]  #196 (line in Coconut source)
                        if not _coconut_match_kwargs:  #196 (line in Coconut source)
                            _coconut_match_check_2 = True  #196 (line in Coconut source)
                if _coconut_match_check_2:  #196 (line in Coconut source)
                    x = _coconut_match_set_name_x  #196 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_29, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_29, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_29, _coconut.str_like_types)):  #196 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([x])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #196 (line in Coconut source)

                    return x  #196 (line in Coconut source)

        if not _coconut_match_check_2:  #197 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)):  #197 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #197 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_30  #197 (line in Coconut source)
                if not _coconut_match_kwargs:  #197 (line in Coconut source)
                    _coconut_match_check_2 = True  #197 (line in Coconut source)
            if _coconut_match_check_2:  #197 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #197 (line in Coconut source)

                return xs  #197 (line in Coconut source)



        if _coconut_match_check_2 is False:  #192 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _on_its_own', _coconut_match_args, _coconut_match_kwargs)  #192 (line in Coconut source)




def _constructors(cls: T.Any) -> T.Tuple[T.Any, ...]:  #200 (line in Coconut source)
    """A union's constructors, given it or one of them, or just the type itself."""  #201 (line in Coconut source)
    return _union_variants((cls if (__coconut_none_coalesce_0__ := _union_of(cls)) is None else __coconut_none_coalesce_0__)) or (cls,)  #202 (line in Coconut source)


# Objects to values:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_constructors)  #200 (line in Coconut source)


class _Mismatch(Exception):  #208 (line in Coconut source)
    """This isn't how a value of that type is written."""  #209 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #212 (line in Coconut source)

def fromObject(tp: TypeForm[_coconut_typevar_A_0], obj: Object) -> Maybe[_coconut_typevar_A_0]:  #212 (line in Coconut source)
    """
    fromObject :: MessagePack a => Object -> Maybe a
    """  #215 (line in Coconut source)
    try:  #216 (line in Coconut source)
        return Just(_read(tp, obj))  #217 (line in Coconut source)
    except _Mismatch:  #218 (line in Coconut source)
        return nothing  #219 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromObject)  #212 (line in Coconut source)


@_coconut_tco  #222 (line in Coconut source)
def _read(tp: T.Any, obj: Object) -> T.Any:  #222 (line in Coconut source)
    _coconut_where_origin_0, _coconut_where_args_0 = type_parts(tp)  #224 (line in Coconut source)


    return _coconut_tail_call_of(_from)(_coconut_where_origin_0, _coconut_where_args_0, obj)  #223 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read)  #222 (line in Coconut source)


def _need(condition: T.Any) -> None:  #227 (line in Coconut source)
    if not condition:  #228 (line in Coconut source)
        raise _Mismatch()  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_need)  #227 (line in Coconut source)


def _of_type(cls: T.Any, obj: Object) -> T.Any:  #232 (line in Coconut source)
    _need((isinstance)(obj, cls))  #233 (line in Coconut source)
    return obj  #234 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_of_type)  #232 (line in Coconut source)


def _arg(args: _coconut.typing.Sequence[T.Any], i: int) -> T.Any:  #237 (line in Coconut source)
    return args[i] if i < len(args) else T.Any  #237 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_arg)  #237 (line in Coconut source)


def _elements(args: _coconut.typing.Sequence[T.Any], obj: Object) -> T.List[T.Any]:  #240 (line in Coconut source)
    return list(_coconut.map(_coconut_partial(_read, _arg(args, 0)), _of_type(list, obj)))  #241 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_elements)  #240 (line in Coconut source)


def _each(tps: _coconut.typing.Sequence[T.Any], obj: Object) -> T.List[T.Any]:  #244 (line in Coconut source)
    """As many as there are types."""  #245 (line in Coconut source)
    _need((_coconut.isinstance)(obj, list) and len(obj) == len(tps))  #246 (line in Coconut source)
    return list(map(_read, tps, obj))  #247 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_each)  #244 (line in Coconut source)


def _entries(args: _coconut.typing.Sequence[T.Any], obj: Object) -> T.List[(_coconut.typing.Tuple[T.Any, T.Any])]:  #250 (line in Coconut source)
    return [(_read(_arg(args, 0), k), _read(_arg(args, 1), x))  #251 (line in Coconut source)
        for k, x in _pairs(  #252 (line in Coconut source)
            obj.unAssoc if (isinstance)(obj, Assoc) else _of_type(_abc.Mapping, obj))]  #253 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_entries)  #250 (line in Coconut source)


def _is_class(origin: T.Any, classes: T.Any) -> bool:  #258 (line in Coconut source)
    return (_coconut.isinstance)(origin, type) and (issubclass)(origin, classes)  #259 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_class)  #258 (line in Coconut source)


if TYPE_CHECKING:  #262 (line in Coconut source)
    @_coconut_tco  #262 (line in Coconut source)
    def _from(origin: T.Any, args: T.Tuple[T.Any, ...], obj: Object) -> T.Any:  #262 (line in Coconut source)

        _coconut_case_origin_0 = origin  #264 (line in Coconut source)
        if (defines)(_coconut_case_origin_0, "__fromObject__"):  #264 (line in Coconut source)
            _coconut_case_found_0 = method(_coconut_case_origin_0, "__fromObject__")(obj, *args)  #265 (line in Coconut source)
            _need((isinstance)(_coconut_case_found_0, Just))  #266 (line in Coconut source)
            return _coconut_case_found_0.x  #267 (line in Coconut source)
        _coconut_case_origin_1 = _coconut_sentinel  #268 (line in Coconut source)
        if _coconut_case_origin_1 in (T.Any, object):  #268 (line in Coconut source)
            return obj  #268 (line in Coconut source)
        _coconut_case_origin_2 = _coconut_sentinel  #269 (line in Coconut source)
        if _coconut_case_origin_2 in (None, type(None)):  #269 (line in Coconut source)
            return _of_type(type(None), obj)  #269 (line in Coconut source)
        _coconut_case_item_1 = origin  #270 (line in Coconut source)
        if _coconut.bool():  #270 (line in Coconut source)
            return _of_type(bool, obj)  #270 (line in Coconut source)
        _coconut_case_item_2 = origin  #271 (line in Coconut source)
        if _coconut.bool():  #271 (line in Coconut source)
            # (whole numbers can be written as integers)
            _need((_coconut.isinstance)(obj, (int, float)) and not (_coconut.isinstance)(obj, bool))  #273 (line in Coconut source)
            return float(obj)  #274 (line in Coconut source)
        _coconut_case_origin_3 = _coconut_sentinel  #275 (line in Coconut source)
        if (_is_class)(_coconut_case_origin_3, int):  #275 (line in Coconut source)
            _need((_coconut.isinstance)(obj, int) and not (_coconut.isinstance)(obj, bool))  #276 (line in Coconut source)
            _coconut_case_x_11 = _coconut_case_origin_3(obj)  #277 (line in Coconut source)
            _need(_coconut_case_x_11 == obj)  #278 (line in Coconut source)
            return _coconut_case_x_11  #279 (line in Coconut source)
        _coconut_case_origin_4 = _coconut_sentinel  #280 (line in Coconut source)
        if _coconut_case_origin_4 in (str, bytes, ObjectExt):  #280 (line in Coconut source)
            return _of_type(_coconut_case_origin_4, obj)  #280 (line in Coconut source)
        _coconut_case_item_3 = origin  #281 (line in Coconut source)
        if _coconut.bool():  #281 (line in Coconut source)
            n, d = _each((int, int), obj)  #282 (line in Coconut source)
            _need(d)  #283 (line in Coconut source)
            return _Fraction(n, d)  #284 (line in Coconut source)
        if _coconut.bool():  #285 (line in Coconut source)
            _coconut_case_found_1 = [x for x in map(_coconut_complex_partial(fromObject, {1: obj}, 2, ()), args) if (isinstance)(x, Just)]  #286 (line in Coconut source)
            _need(_coconut_case_found_1)  #287 (line in Coconut source)
            return _coconut_case_found_1[0].x  #288 (line in Coconut source)
        if obj is None:  #289 (line in Coconut source)
            _coconut_case_origin_5 = _coconut_sentinel  #289 (line in Coconut source)
            if _coconut_case_origin_5 is Maybe:  #289 (line in Coconut source)
                return nothing  #289 (line in Coconut source)
        _coconut_case_origin_6 = _coconut_case_obj_0 = _coconut_sentinel  #290 (line in Coconut source)
        if _coconut_case_origin_6 in (Maybe, Just):  #290 (line in Coconut source)
            return Just(_read(_arg(args, 0), _coconut_case_obj_0))  #290 (line in Coconut source)
        _coconut_case_item_4 = origin  #291 (line in Coconut source)
        if _coconut.bool():  #291 (line in Coconut source)
            _coconut_case_obj_1 = _coconut_sentinel  #291 (line in Coconut source)
            return _assoc(*type_parts(_arg(args, 0)), _coconut_case_obj_1)  #291 (line in Coconut source)
        _coconut_case_item_5 = origin  #292 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #292 (line in Coconut source)
        _coconut_case_item_6 = args  #292 (line in Coconut source)
        if _coconut.bool():  #292 (line in Coconut source)
            _coconut_case_obj_2 = _coconut_sentinel  #292 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_6, _coconut.abc.Sequence)  #292 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_6) == 2  #292 (line in Coconut source)
            _coconut_case_item_7 = _coconut_case_item_6[1]  # pyright: ignore[reportGeneralTypeIssues]  #292 (line in Coconut source)
            tp = _coconut_case_item_6[0]  # pyright: ignore[reportGeneralTypeIssues]  #292 (line in Coconut source)
            return tuple(_elements((tp,), _coconut_case_obj_2))  #292 (line in Coconut source)
        _coconut_case_item_8 = origin  #293 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #293 (line in Coconut source)
        _coconut_case_item_9 = args  #293 (line in Coconut source)
        if _coconut.bool():  #293 (line in Coconut source)
            _coconut_case_obj_3 = _coconut_sentinel  #293 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_9, _coconut.abc.Sequence)  #293 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_9) == 0  #293 (line in Coconut source)
            _of_type(type(None), _coconut_case_obj_3)  #294 (line in Coconut source)
            return ()  #295 (line in Coconut source)
        _coconut_case_item_10 = origin  #296 (line in Coconut source)
        if _coconut.bool():  #296 (line in Coconut source)
            _coconut_case_args_0 = _coconut_case_obj_4 = _coconut_sentinel  #296 (line in Coconut source)
            return tuple(_each(_coconut_case_args_0, _coconut_case_obj_4))  #296 (line in Coconut source)
        _coconut_case_item_11 = origin  #297 (line in Coconut source)
        if _coconut.bool():  #297 (line in Coconut source)
            _coconut_case_args_1 = _coconut_case_obj_5 = _coconut_sentinel  #297 (line in Coconut source)
            xs = _elements(_coconut_case_args_1, _coconut_case_obj_5)  #298 (line in Coconut source)
            _need(xs)  #299 (line in Coconut source)
            return NonEmpty(xs[0], xs[1:])  #300 (line in Coconut source)
        _coconut_case_origin_7 = _coconut_case_args_2 = _coconut_case_obj_6 = _coconut_sentinel  #301 (line in Coconut source)
        if (_is_class)(_coconut_case_origin_7, Wrapper):  #301 (line in Coconut source)
            return _coconut_case_origin_7(_read(next(iter(field_types(_coconut_case_origin_7, _coconut_case_args_2).values())), _coconut_case_obj_6))  #302 (line in Coconut source)
        _coconut_case_origin_8 = _coconut_case_args_3 = _coconut_case_obj_7 = _coconut_sentinel  #303 (line in Coconut source)
        if (hasattr)(_coconut_case_origin_8, "_fields") or _dataclasses.is_dataclass(_coconut_case_origin_8) or _union_variants(_coconut_case_origin_8):  #307 (line in Coconut source)
            return _data(_coconut_case_origin_8, _coconut_case_args_3, _constructors(_coconut_case_origin_8), _coconut_case_obj_7)  #310 (line in Coconut source)
        _coconut_case_origin_9 = _coconut_case_args_4 = _coconut_case_obj_8 = _coconut_sentinel  #311 (line in Coconut source)
        if (_is_class)(_coconut_case_origin_9, _abc.Mapping):  #311 (line in Coconut source)
            return frozendict(_entries(_coconut_case_args_4, _coconut_case_obj_8))  #312 (line in Coconut source)
        _coconut_case_origin_10 = _coconut_case_args_5 = _coconut_case_obj_9 = _coconut_sentinel  #313 (line in Coconut source)
        if (_is_class)(_coconut_case_origin_10, _abc.Set):  #313 (line in Coconut source)
            return frozenset(_elements(_coconut_case_args_5, _coconut_case_obj_9))  #314 (line in Coconut source)
        _coconut_case_origin_11 = _coconut_case_args_6 = _coconut_case_obj_10 = _coconut_sentinel  #315 (line in Coconut source)
        if (_is_class)(_coconut_case_origin_11, (list, _abc.Sequence)) or _coconut_case_origin_11 is _abc.Iterable:  #319 (line in Coconut source)
            return _elements(_coconut_case_args_6, _coconut_case_obj_10)  #320 (line in Coconut source)
        _coconut_case_origin_12 = _coconut_sentinel  #321 (line in Coconut source)
        return noInstance("MessagePack", _coconut_case_origin_12)  #321 (line in Coconut source)


else:  #262 (line in Coconut source)
    @_coconut_tco  #262 (line in Coconut source)
    @_coconut_match_params('0 origin, args, obj', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "obj": 'Object', "return": 'T.Any'})  #262 (line in Coconut source)
    def _from(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #262 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #262 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #262 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #262 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #262 (line in Coconut source)
        if not _coconut_match_check_3:  #264 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #264 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("obj" in _coconut_match_kwargs)):  #264 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #264 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #264 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("obj")  #264 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_31  #264 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_32  #264 (line in Coconut source)
                _coconut_match_set_name_obj = _coconut_match_temp_33  #264 (line in Coconut source)
                if not _coconut_match_kwargs:  #264 (line in Coconut source)
                    _coconut_match_check_3 = True  #264 (line in Coconut source)
            if _coconut_match_check_3:  #264 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #264 (line in Coconut source)
                args = _coconut_match_set_name_args  #264 (line in Coconut source)
                obj = _coconut_match_set_name_obj  #264 (line in Coconut source)
                if (defines)(origin, "__fromObject__"):  #264 (line in Coconut source)

                    found = method(origin, "__fromObject__")(obj, *args)  #265 (line in Coconut source)
                    _need((isinstance)(found, Just))  #266 (line in Coconut source)
                    return found.x  #267 (line in Coconut source)
                else:  #264 (line in Coconut source)
                    _coconut_match_check_3 = False  #264 (line in Coconut source)

        if not _coconut_match_check_3:  #268 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #268 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("obj" in _coconut_match_kwargs)):  #268 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #268 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("obj")  #268 (line in Coconut source)
                _coconut_match_set_name_obj = _coconut_match_temp_34  #268 (line in Coconut source)
                if not _coconut_match_kwargs:  #268 (line in Coconut source)
                    _coconut_match_check_3 = True  #268 (line in Coconut source)
            if _coconut_match_check_3:  #268 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #268 (line in Coconut source)
                obj = _coconut_match_set_name_obj  #268 (line in Coconut source)
                if origin in (T.Any, object):  #268 (line in Coconut source)

                    return obj  #268 (line in Coconut source)
                else:  #268 (line in Coconut source)
                    _coconut_match_check_3 = False  #268 (line in Coconut source)

        if not _coconut_match_check_3:  #269 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #269 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("obj" in _coconut_match_kwargs)):  #269 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #269 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("obj")  #269 (line in Coconut source)
                _coconut_match_set_name_obj = _coconut_match_temp_35  #269 (line in Coconut source)
                if not _coconut_match_kwargs:  #269 (line in Coconut source)
                    _coconut_match_check_3 = True  #269 (line in Coconut source)
            if _coconut_match_check_3:  #269 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #269 (line in Coconut source)
                obj = _coconut_match_set_name_obj  #269 (line in Coconut source)
                if origin in (None, type(None)):  #269 (line in Coconut source)

                    return _coconut_tail_call_of(_of_type)(type(None), obj)  #269 (line in Coconut source)
                else:  #269 (line in Coconut source)
                    _coconut_match_check_3 = False  #269 (line in Coconut source)

        if not _coconut_match_check_3:  #270 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #270 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("obj" in _coconut_match_kwargs)):  #270 (line in Coconut source)
                if _coconut_match_args[0] == bool:  #270 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("obj")  #270 (line in Coconut source)
                    _coconut_match_set_name_obj = _coconut_match_temp_36  #270 (line in Coconut source)
                    if not _coconut_match_kwargs:  #270 (line in Coconut source)
                        _coconut_match_check_3 = True  #270 (line in Coconut source)
            if _coconut_match_check_3:  #270 (line in Coconut source)
                obj = _coconut_match_set_name_obj  #270 (line in Coconut source)

                return _coconut_tail_call_of(_of_type)(bool, obj)  #270 (line in Coconut source)

        if not _coconut_match_check_3:  #271 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #271 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("obj" in _coconut_match_kwargs)):  #271 (line in Coconut source)
                if _coconut_match_args[0] == float:  #271 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("obj")  #271 (line in Coconut source)
                    _coconut_match_set_name_obj = _coconut_match_temp_37  #271 (line in Coconut source)
                    if not _coconut_match_kwargs:  #271 (line in Coconut source)
                        _coconut_match_check_3 = True  #271 (line in Coconut source)
            if _coconut_match_check_3:  #271 (line in Coconut source)
                obj = _coconut_match_set_name_obj  #271 (line in Coconut source)

                _need((_coconut.isinstance)(obj, (int, float)) and not (_coconut.isinstance)(obj, bool))  #273 (line in Coconut source)
                return float(obj)  #274 (line in Coconut source)

        if not _coconut_match_check_3:  #275 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #275 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("obj" in _coconut_match_kwargs)):  #275 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #275 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("obj")  #275 (line in Coconut source)
                _coconut_match_set_name_obj = _coconut_match_temp_38  #275 (line in Coconut source)
                if not _coconut_match_kwargs:  #275 (line in Coconut source)
                    _coconut_match_check_3 = True  #275 (line in Coconut source)
            if _coconut_match_check_3:  #275 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #275 (line in Coconut source)
                obj = _coconut_match_set_name_obj  #275 (line in Coconut source)
                if (_is_class)(origin, int):  #275 (line in Coconut source)

                    _need((_coconut.isinstance)(obj, int) and not (_coconut.isinstance)(obj, bool))  #276 (line in Coconut source)
                    x = origin(obj)  #277 (line in Coconut source)
                    _need(x == obj)  #278 (line in Coconut source)
                    return x  #279 (line in Coconut source)
                else:  #275 (line in Coconut source)
                    _coconut_match_check_3 = False  #275 (line in Coconut source)

        if not _coconut_match_check_3:  #280 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #280 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("obj" in _coconut_match_kwargs)):  #280 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #280 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("obj")  #280 (line in Coconut source)
                _coconut_match_set_name_obj = _coconut_match_temp_39  #280 (line in Coconut source)
                if not _coconut_match_kwargs:  #280 (line in Coconut source)
                    _coconut_match_check_3 = True  #280 (line in Coconut source)
            if _coconut_match_check_3:  #280 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #280 (line in Coconut source)
                obj = _coconut_match_set_name_obj  #280 (line in Coconut source)
                if origin in (str, bytes, ObjectExt):  #280 (line in Coconut source)

                    return _coconut_tail_call_of(_of_type)(origin, obj)  #280 (line in Coconut source)
                else:  #280 (line in Coconut source)
                    _coconut_match_check_3 = False  #280 (line in Coconut source)

        if not _coconut_match_check_3:  #281 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #281 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("obj" in _coconut_match_kwargs)):  #281 (line in Coconut source)
                if _coconut_match_args[0] == _Fraction:  #281 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("obj")  #281 (line in Coconut source)
                    _coconut_match_set_name_obj = _coconut_match_temp_40  #281 (line in Coconut source)
                    if not _coconut_match_kwargs:  #281 (line in Coconut source)
                        _coconut_match_check_3 = True  #281 (line in Coconut source)
            if _coconut_match_check_3:  #281 (line in Coconut source)
                obj = _coconut_match_set_name_obj  #281 (line in Coconut source)

                n, d = _each((int, int), obj)  #282 (line in Coconut source)
                _need(d)  #283 (line in Coconut source)
                return _coconut_tail_call_of(_Fraction)(n, d)  #284 (line in Coconut source)

        if not _coconut_match_check_3:  #285 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #285 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("obj" in _coconut_match_kwargs)):  #285 (line in Coconut source)
                if _coconut_match_args[0] == T.Union:  #285 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #285 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("obj")  #285 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_41  #285 (line in Coconut source)
                    _coconut_match_set_name_obj = _coconut_match_temp_42  #285 (line in Coconut source)
                    if not _coconut_match_kwargs:  #285 (line in Coconut source)
                        _coconut_match_check_3 = True  #285 (line in Coconut source)
            if _coconut_match_check_3:  #285 (line in Coconut source)
                args = _coconut_match_set_name_args  #285 (line in Coconut source)
                obj = _coconut_match_set_name_obj  #285 (line in Coconut source)

                found = [x for x in map(_coconut_complex_partial(fromObject, {1: obj}, 2, ()), args) if (isinstance)(x, Just)]  #286 (line in Coconut source)
                _need(found)  #287 (line in Coconut source)
                return found[0].x  #288 (line in Coconut source)

        if not _coconut_match_check_3:  #289 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #289 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #289 (line in Coconut source)
                if _coconut_match_args[2] is None:  #289 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[0]  #289 (line in Coconut source)
                    if not _coconut_match_kwargs:  #289 (line in Coconut source)
                        _coconut_match_check_3 = True  #289 (line in Coconut source)
            if _coconut_match_check_3:  #289 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #289 (line in Coconut source)
                if origin is Maybe:  #289 (line in Coconut source)

                    return nothing  #289 (line in Coconut source)
                else:  #289 (line in Coconut source)
                    _coconut_match_check_3 = False  #289 (line in Coconut source)

        if not _coconut_match_check_3:  #290 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #290 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("obj" in _coconut_match_kwargs)):  #290 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #290 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #290 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("obj")  #290 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_43  #290 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_44  #290 (line in Coconut source)
                _coconut_match_set_name_obj = _coconut_match_temp_45  #290 (line in Coconut source)
                if not _coconut_match_kwargs:  #290 (line in Coconut source)
                    _coconut_match_check_3 = True  #290 (line in Coconut source)
            if _coconut_match_check_3:  #290 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #290 (line in Coconut source)
                args = _coconut_match_set_name_args  #290 (line in Coconut source)
                obj = _coconut_match_set_name_obj  #290 (line in Coconut source)
                if origin in (Maybe, Just):  #290 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(_read(_arg(args, 0), obj))  #290 (line in Coconut source)
                else:  #290 (line in Coconut source)
                    _coconut_match_check_3 = False  #290 (line in Coconut source)

        if not _coconut_match_check_3:  #291 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #291 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("obj" in _coconut_match_kwargs)):  #291 (line in Coconut source)
                if _coconut_match_args[0] == Assoc:  #291 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #291 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("obj")  #291 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_46  #291 (line in Coconut source)
                    _coconut_match_set_name_obj = _coconut_match_temp_47  #291 (line in Coconut source)
                    if not _coconut_match_kwargs:  #291 (line in Coconut source)
                        _coconut_match_check_3 = True  #291 (line in Coconut source)
            if _coconut_match_check_3:  #291 (line in Coconut source)
                args = _coconut_match_set_name_args  #291 (line in Coconut source)
                obj = _coconut_match_set_name_obj  #291 (line in Coconut source)

                return _coconut_tail_call_of(_assoc)(*type_parts(_arg(args, 0)), obj)  #291 (line in Coconut source)

        if not _coconut_match_check_3:  #292 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #292 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("obj" in _coconut_match_kwargs)):  #292 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #292 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_args[1]  #292 (line in Coconut source)
                    _coconut_match_temp_49 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("obj")  #292 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_48, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_48, _coconut.list) or _coconut.isinstance(_coconut_match_temp_48, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_48, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_48) == 2):  #292 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut_match_temp_48[0]  #292 (line in Coconut source)
                        _coconut_match_set_name_obj = _coconut_match_temp_49  #292 (line in Coconut source)
                        if _coconut_match_temp_48[1] == (...):  #292 (line in Coconut source)
                            if not _coconut_match_kwargs:  #292 (line in Coconut source)
                                _coconut_match_check_3 = True  #292 (line in Coconut source)
            if _coconut_match_check_3:  #292 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #292 (line in Coconut source)
                obj = _coconut_match_set_name_obj  #292 (line in Coconut source)
                if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_48, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_48, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_48, _coconut.str_like_types)):  #292 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(==tuple, (tp, ==(...)), obj)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #292 (line in Coconut source)

                return tuple(_elements((tp,), obj))  #292 (line in Coconut source)

        if not _coconut_match_check_3:  #293 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #293 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("obj" in _coconut_match_kwargs)):  #293 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #293 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_match_args[1]  #293 (line in Coconut source)
                    _coconut_match_temp_51 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("obj")  #293 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_50, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_50, _coconut.list) or _coconut.isinstance(_coconut_match_temp_50, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_50, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_50) == 0):  #293 (line in Coconut source)
                        _coconut_match_set_name_obj = _coconut_match_temp_51  #293 (line in Coconut source)
                        if not _coconut_match_kwargs:  #293 (line in Coconut source)
                            _coconut_match_check_3 = True  #293 (line in Coconut source)
            if _coconut_match_check_3:  #293 (line in Coconut source)
                obj = _coconut_match_set_name_obj  #293 (line in Coconut source)
                if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_50, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_50, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_50, _coconut.str_like_types)):  #293 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(==tuple, (), obj)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #293 (line in Coconut source)

                _of_type(type(None), obj)  #294 (line in Coconut source)
                return ()  #295 (line in Coconut source)

        if not _coconut_match_check_3:  #296 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #296 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("obj" in _coconut_match_kwargs)):  #296 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #296 (line in Coconut source)
                    _coconut_match_temp_52 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #296 (line in Coconut source)
                    _coconut_match_temp_53 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("obj")  #296 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_52  #296 (line in Coconut source)
                    _coconut_match_set_name_obj = _coconut_match_temp_53  #296 (line in Coconut source)
                    if not _coconut_match_kwargs:  #296 (line in Coconut source)
                        _coconut_match_check_3 = True  #296 (line in Coconut source)
            if _coconut_match_check_3:  #296 (line in Coconut source)
                args = _coconut_match_set_name_args  #296 (line in Coconut source)
                obj = _coconut_match_set_name_obj  #296 (line in Coconut source)

                return tuple(_each(args, obj))  #296 (line in Coconut source)

        if not _coconut_match_check_3:  #297 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #297 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("obj" in _coconut_match_kwargs)):  #297 (line in Coconut source)
                if _coconut_match_args[0] == NonEmpty:  #297 (line in Coconut source)
                    _coconut_match_temp_54 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #297 (line in Coconut source)
                    _coconut_match_temp_55 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("obj")  #297 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_54  #297 (line in Coconut source)
                    _coconut_match_set_name_obj = _coconut_match_temp_55  #297 (line in Coconut source)
                    if not _coconut_match_kwargs:  #297 (line in Coconut source)
                        _coconut_match_check_3 = True  #297 (line in Coconut source)
            if _coconut_match_check_3:  #297 (line in Coconut source)
                args = _coconut_match_set_name_args  #297 (line in Coconut source)
                obj = _coconut_match_set_name_obj  #297 (line in Coconut source)

                xs = _elements(args, obj)  #298 (line in Coconut source)
                _need(xs)  #299 (line in Coconut source)
                return _coconut_tail_call_of(NonEmpty)(xs[0], xs[1:])  #300 (line in Coconut source)

        if not _coconut_match_check_3:  #301 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #301 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("obj" in _coconut_match_kwargs)):  #301 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #301 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #301 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("obj")  #301 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_56  #301 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_57  #301 (line in Coconut source)
                _coconut_match_set_name_obj = _coconut_match_temp_58  #301 (line in Coconut source)
                if not _coconut_match_kwargs:  #301 (line in Coconut source)
                    _coconut_match_check_3 = True  #301 (line in Coconut source)
            if _coconut_match_check_3:  #301 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #301 (line in Coconut source)
                args = _coconut_match_set_name_args  #301 (line in Coconut source)
                obj = _coconut_match_set_name_obj  #301 (line in Coconut source)
                if (_is_class)(origin, Wrapper):  #301 (line in Coconut source)

                    return _coconut_tail_call_of(origin)(_read(next(iter(field_types(origin, args).values())), obj))  #302 (line in Coconut source)
                else:  #301 (line in Coconut source)
                    _coconut_match_check_3 = False  #301 (line in Coconut source)

        if not _coconut_match_check_3:  #303 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #303 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("obj" in _coconut_match_kwargs)):  #303 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #303 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #303 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("obj")  #303 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_59  #303 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_60  #303 (line in Coconut source)
                _coconut_match_set_name_obj = _coconut_match_temp_61  #303 (line in Coconut source)
                if not _coconut_match_kwargs:  #303 (line in Coconut source)
                    _coconut_match_check_3 = True  #303 (line in Coconut source)
            if _coconut_match_check_3:  #303 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #303 (line in Coconut source)
                args = _coconut_match_set_name_args  #303 (line in Coconut source)
                obj = _coconut_match_set_name_obj  #303 (line in Coconut source)
                if (hasattr)(origin, "_fields") or _dataclasses.is_dataclass(origin) or _union_variants(origin):  #307 (line in Coconut source)

                    return _coconut_tail_call_of(_data)(origin, args, _constructors(origin), obj)  #310 (line in Coconut source)
                else:  #307 (line in Coconut source)
                    _coconut_match_check_3 = False  #303 (line in Coconut source)

        if not _coconut_match_check_3:  #311 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #311 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("obj" in _coconut_match_kwargs)):  #311 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #311 (line in Coconut source)
                _coconut_match_temp_63 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #311 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("obj")  #311 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_62  #311 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_63  #311 (line in Coconut source)
                _coconut_match_set_name_obj = _coconut_match_temp_64  #311 (line in Coconut source)
                if not _coconut_match_kwargs:  #311 (line in Coconut source)
                    _coconut_match_check_3 = True  #311 (line in Coconut source)
            if _coconut_match_check_3:  #311 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #311 (line in Coconut source)
                args = _coconut_match_set_name_args  #311 (line in Coconut source)
                obj = _coconut_match_set_name_obj  #311 (line in Coconut source)
                if (_is_class)(origin, _abc.Mapping):  #311 (line in Coconut source)

                    return _coconut_tail_call_of(frozendict)(_entries(args, obj))  #312 (line in Coconut source)
                else:  #311 (line in Coconut source)
                    _coconut_match_check_3 = False  #311 (line in Coconut source)

        if not _coconut_match_check_3:  #313 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #313 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("obj" in _coconut_match_kwargs)):  #313 (line in Coconut source)
                _coconut_match_temp_65 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #313 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #313 (line in Coconut source)
                _coconut_match_temp_67 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("obj")  #313 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_65  #313 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_66  #313 (line in Coconut source)
                _coconut_match_set_name_obj = _coconut_match_temp_67  #313 (line in Coconut source)
                if not _coconut_match_kwargs:  #313 (line in Coconut source)
                    _coconut_match_check_3 = True  #313 (line in Coconut source)
            if _coconut_match_check_3:  #313 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #313 (line in Coconut source)
                args = _coconut_match_set_name_args  #313 (line in Coconut source)
                obj = _coconut_match_set_name_obj  #313 (line in Coconut source)
                if (_is_class)(origin, _abc.Set):  #313 (line in Coconut source)

                    return frozenset(_elements(args, obj))  #314 (line in Coconut source)
                else:  #313 (line in Coconut source)
                    _coconut_match_check_3 = False  #313 (line in Coconut source)

        if not _coconut_match_check_3:  #315 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #315 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("obj" in _coconut_match_kwargs)):  #315 (line in Coconut source)
                _coconut_match_temp_68 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #315 (line in Coconut source)
                _coconut_match_temp_69 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #315 (line in Coconut source)
                _coconut_match_temp_70 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("obj")  #315 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_68  #315 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_69  #315 (line in Coconut source)
                _coconut_match_set_name_obj = _coconut_match_temp_70  #315 (line in Coconut source)
                if not _coconut_match_kwargs:  #315 (line in Coconut source)
                    _coconut_match_check_3 = True  #315 (line in Coconut source)
            if _coconut_match_check_3:  #315 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #315 (line in Coconut source)
                args = _coconut_match_set_name_args  #315 (line in Coconut source)
                obj = _coconut_match_set_name_obj  #315 (line in Coconut source)
                if (_is_class)(origin, (list, _abc.Sequence)) or origin is _abc.Iterable:  #319 (line in Coconut source)

                    return _coconut_tail_call_of(_elements)(args, obj)  #320 (line in Coconut source)
                else:  #319 (line in Coconut source)
                    _coconut_match_check_3 = False  #315 (line in Coconut source)

        if not _coconut_match_check_3:  #321 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #321 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #321 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #321 (line in Coconut source)
                if not _coconut_match_kwargs:  #321 (line in Coconut source)
                    _coconut_match_check_3 = True  #321 (line in Coconut source)
            if _coconut_match_check_3:  #321 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #321 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("MessagePack", origin)  #321 (line in Coconut source)



        if _coconut_match_check_3 is False:  #262 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _from', _coconut_match_args, _coconut_match_kwargs)  #262 (line in Coconut source)




if TYPE_CHECKING:  #324 (line in Coconut source)
    @_coconut_tco  #324 (line in Coconut source)
    def _assoc(origin: T.Any, args: T.Tuple[T.Any, ...], obj: Object) -> Assoc[T.Any]:  #324 (line in Coconut source)
        """Pairs, or a mapping, from a map."""  #324 (line in Coconut source)

        _coconut_case_origin_13 = origin  #327 (line in Coconut source)
        if (_is_class)(_coconut_case_origin_13, _abc.Mapping):  #327 (line in Coconut source)
            return Assoc(frozendict(_entries(args, obj)))  #328 (line in Coconut source)
        return Assoc(_entries(type_parts(_arg(args, 0))[1], obj))  #330 (line in Coconut source)


else:  #324 (line in Coconut source)
    @_coconut_tco  #324 (line in Coconut source)
    @_coconut_match_params('0 origin, args, obj', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "obj": 'Object', "return": 'Assoc[T.Any]'})  #324 (line in Coconut source)
    def _assoc(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #324 (line in Coconut source)
        """Pairs, or a mapping, from a map."""  #324 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #324 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #324 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #324 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #324 (line in Coconut source)
        if not _coconut_match_check_4:  #327 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #327 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("obj" in _coconut_match_kwargs)):  #327 (line in Coconut source)
                _coconut_match_temp_71 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #327 (line in Coconut source)
                _coconut_match_temp_72 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #327 (line in Coconut source)
                _coconut_match_temp_73 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("obj")  #327 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_71  #327 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_72  #327 (line in Coconut source)
                _coconut_match_set_name_obj = _coconut_match_temp_73  #327 (line in Coconut source)
                if not _coconut_match_kwargs:  #327 (line in Coconut source)
                    _coconut_match_check_4 = True  #327 (line in Coconut source)
            if _coconut_match_check_4:  #327 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #327 (line in Coconut source)
                args = _coconut_match_set_name_args  #327 (line in Coconut source)
                obj = _coconut_match_set_name_obj  #327 (line in Coconut source)
                if (_is_class)(origin, _abc.Mapping):  #327 (line in Coconut source)

                    return _coconut_tail_call_of(Assoc)(frozendict(_entries(args, obj)))  #328 (line in Coconut source)
                else:  #327 (line in Coconut source)
                    _coconut_match_check_4 = False  #327 (line in Coconut source)

        if not _coconut_match_check_4:  #329 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #329 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("obj" in _coconut_match_kwargs)):  #329 (line in Coconut source)
                _coconut_match_temp_74 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #329 (line in Coconut source)
                _coconut_match_temp_75 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("obj")  #329 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_74  #329 (line in Coconut source)
                _coconut_match_set_name_obj = _coconut_match_temp_75  #329 (line in Coconut source)
                if not _coconut_match_kwargs:  #329 (line in Coconut source)
                    _coconut_match_check_4 = True  #329 (line in Coconut source)
            if _coconut_match_check_4:  #329 (line in Coconut source)
                args = _coconut_match_set_name_args  #329 (line in Coconut source)
                obj = _coconut_match_set_name_obj  #329 (line in Coconut source)

                return _coconut_tail_call_of(Assoc)(_entries(type_parts(_arg(args, 0))[1], obj))  #330 (line in Coconut source)



        if _coconut_match_check_4 is False:  #324 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _assoc', _coconut_match_args, _coconut_match_kwargs)  #324 (line in Coconut source)




if TYPE_CHECKING:  #333 (line in Coconut source)
    @_coconut_tco  #333 (line in Coconut source)
    def _data(origin: T.Any, args: _coconut.typing.Sequence[T.Any], cons: T.Tuple[T.Any, ...], obj: Object) -> T.Any:  #333 (line in Coconut source)
        """A value of a type with these constructors."""  #333 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((cons,)))  #341 (line in Coconut source)
        if _coconut.isinstance(cons, _coconut.abc.Sequence) and _coconut.len(cons) == 1:  #341 (line in Coconut source)
            con = cons[0]  # pyright: ignore[reportGeneralTypeIssues]  #341 (line in Coconut source)
            return _fields(origin, args, con, obj)  #341 (line in Coconut source)
        if _coconut.isinstance(obj, int):  #342 (line in Coconut source)
            _coconut_case_which_0 = obj  #342 (line in Coconut source)
            _need(0 <= _coconut_case_which_0 < len(cons) and not field_names(cons[_coconut_case_which_0]))  #343 (line in Coconut source)
            return cons[_coconut_case_which_0]()  #344 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((obj,)))  #345 (line in Coconut source)
        if _coconut.isinstance(obj, _coconut.abc.Sequence) and not _coconut.isinstance(obj, (_coconut.str, _coconut.bytes)) and _coconut.len(obj) == 2 and _coconut.bool():  #345 (line in Coconut source)
            _coconut_case_item_12 = obj[0]  # pyright: ignore[reportGeneralTypeIssues]  #345 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_12, int)  #345 (line in Coconut source)
            _coconut_case_which_1 = _coconut_case_item_12  #345 (line in Coconut source)
            fields = obj[1]  # pyright: ignore[reportGeneralTypeIssues]  #345 (line in Coconut source)
            _need(0 <= _coconut_case_which_1 < len(cons) and field_names(cons[_coconut_case_which_1]))  #346 (line in Coconut source)
            return _fields(origin, args, cons[_coconut_case_which_1], fields)  #347 (line in Coconut source)
        raise _Mismatch()  #349 (line in Coconut source)


else:  #333 (line in Coconut source)
    @_coconut_tco  #333 (line in Coconut source)
    @_coconut_match_params('0 origin, args, cons, obj', {"origin": 'T.Any', "args": '_coconut.typing.Sequence[T.Any]', "cons": 'T.Tuple[T.Any, ...]', "obj": 'Object', "return": 'T.Any'})  #333 (line in Coconut source)
    def _data(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #333 (line in Coconut source)
        """A value of a type with these constructors."""  #333 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #333 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #333 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #333 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #333 (line in Coconut source)
        if not _coconut_match_check_5:  #341 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #341 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("obj" in _coconut_match_kwargs)):  #341 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #341 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #341 (line in Coconut source)
                _coconut_match_temp_76 = _coconut_match_args[2]  #341 (line in Coconut source)
                _coconut_match_temp_77 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("obj")  #341 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_76, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_76, _coconut.list) or _coconut.isinstance(_coconut_match_temp_76, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_76, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_76) == 1):  #341 (line in Coconut source)
                    _coconut_match_set_name_con = _coconut_match_temp_76[0]  #341 (line in Coconut source)
                    _coconut_match_set_name_obj = _coconut_match_temp_77  #341 (line in Coconut source)
                    if not _coconut_match_kwargs:  #341 (line in Coconut source)
                        _coconut_match_check_5 = True  #341 (line in Coconut source)
            if _coconut_match_check_5:  #341 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #341 (line in Coconut source)
                args = _coconut_match_set_name_args  #341 (line in Coconut source)
                con = _coconut_match_set_name_con  #341 (line in Coconut source)
                obj = _coconut_match_set_name_obj  #341 (line in Coconut source)
                if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_76, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_76, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_76, _coconut.str_like_types)):  #341 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(origin, args, (con,), obj)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #341 (line in Coconut source)

                return _coconut_tail_call_of(_fields)(origin, args, con, obj)  #341 (line in Coconut source)

        if not _coconut_match_check_5:  #342 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #342 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("cons" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("which" in _coconut_match_kwargs)):  #342 (line in Coconut source)
                _coconut_match_temp_78 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #342 (line in Coconut source)
                _coconut_match_temp_79 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #342 (line in Coconut source)
                _coconut_match_temp_80 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("cons")  #342 (line in Coconut source)
                _coconut_match_temp_81 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("which")  #342 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_78  #342 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_79  #342 (line in Coconut source)
                _coconut_match_set_name_cons = _coconut_match_temp_80  #342 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_81, int):  #342 (line in Coconut source)
                    _coconut_match_set_name_which = _coconut_match_temp_81  #342 (line in Coconut source)
                    if not _coconut_match_kwargs:  #342 (line in Coconut source)
                        _coconut_match_check_5 = True  #342 (line in Coconut source)
            if _coconut_match_check_5:  #342 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #342 (line in Coconut source)
                args = _coconut_match_set_name_args  #342 (line in Coconut source)
                cons = _coconut_match_set_name_cons  #342 (line in Coconut source)
                which = _coconut_match_set_name_which  #342 (line in Coconut source)

                _need(0 <= which < len(cons) and not field_names(cons[which]))  #343 (line in Coconut source)
                return _coconut_tail_call_of(cons[which])()  #344 (line in Coconut source)

        if not _coconut_match_check_5:  #345 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #345 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs) and ("cons" not in _coconut_match_kwargs):  #345 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #345 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #345 (line in Coconut source)
                _coconut_match_set_name_cons = _coconut_match_args[2]  #345 (line in Coconut source)
                _coconut_match_temp_82 = _coconut_match_args[3]  #345 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_82, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_82, _coconut.list) or _coconut.isinstance(_coconut_match_temp_82, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_82, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_82) == 2) and ((_coconut.isinstance)(_coconut_match_temp_82[0], int)):  #345 (line in Coconut source)
                    _coconut_match_set_name_which = _coconut_match_temp_82[0]  #345 (line in Coconut source)
                    _coconut_match_set_name_fields = _coconut_match_temp_82[1]  #345 (line in Coconut source)
                    if not _coconut_match_kwargs:  #345 (line in Coconut source)
                        _coconut_match_check_5 = True  #345 (line in Coconut source)
            if _coconut_match_check_5:  #345 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #345 (line in Coconut source)
                args = _coconut_match_set_name_args  #345 (line in Coconut source)
                cons = _coconut_match_set_name_cons  #345 (line in Coconut source)
                which = _coconut_match_set_name_which  #345 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #345 (line in Coconut source)
                if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_82, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_82, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_82, _coconut.str_like_types)):  #345 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(origin, args, cons, [which `isinstance` int, fields])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #345 (line in Coconut source)

                _need(0 <= which < len(cons) and field_names(cons[which]))  #346 (line in Coconut source)
                return _coconut_tail_call_of(_fields)(origin, args, cons[which], fields)  #347 (line in Coconut source)

        if not _coconut_match_check_5:  #348 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #348 (line in Coconut source)
            if _coconut_match_args_len == 4:  #348 (line in Coconut source)
                if not _coconut_match_kwargs:  #348 (line in Coconut source)
                    _coconut_match_check_5 = True  #348 (line in Coconut source)
            if _coconut_match_check_5:  #348 (line in Coconut source)

                raise _Mismatch()  #349 (line in Coconut source)



        if _coconut_match_check_5 is False:  #333 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _data', _coconut_match_args, _coconut_match_kwargs)  #333 (line in Coconut source)




@_coconut_tco  #352 (line in Coconut source)
def _fields(origin: T.Any, args: _coconut.typing.Sequence[T.Any], con: T.Any, obj: Object) -> T.Any:  #352 (line in Coconut source)
    tps = list(field_types(con, tuple(args), origin).values())  #353 (line in Coconut source)
    _need(tps or obj is None)  #354 (line in Coconut source)
    return _coconut_tail_call_of(con)(*(_each(tps, obj) if len(tps) > 1 else [_read(tp, obj) for tp in tps]))  #355 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fields)  #352 (line in Coconut source)


__all__ = [  #358 (line in Coconut source)
    "Object",  #359 (line in Coconut source)
    "ObjectExt",  #360 (line in Coconut source)
    "MessagePack",  #361 (line in Coconut source)
    "putObject",  #362 (line in Coconut source)
    "getObject",  #363 (line in Coconut source)
    "toObject",  #364 (line in Coconut source)
    "fromObject"]  #365 (line in Coconut source)
