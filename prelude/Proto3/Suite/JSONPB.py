#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb6c0804e

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Proto3/Suite/JSONPB.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Proto3.Suite.JSONPB (the proto3-suite package): the JSON that Protocol Buffers have
for messages, which isn't Data.Aeson's for the same types: numbers of 64 bits are
strings there, bytes are in base 64, and an enum is the name of its symbol.

    encode(jsonPBOptions, person)
    eitherDecode(Person, bs)

Fields are called what they're called in other languages (`fullName` for full_name),
which Haskell's aren't, unless `optPreserveFieldNames`. Both can be read.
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



from base64 import b64decode as _b64decode  #13 (line in Coconut source)
from base64 import b64encode as _b64encode  #13 (line in Coconut source)
import binascii as _binascii  #14 (line in Coconut source)
from datetime import datetime as _datetime  #15 (line in Coconut source)
from datetime import timedelta as _timedelta  #15 (line in Coconut source)
from datetime import timezone as _timezone  #15 (line in Coconut source)
from math import isfinite as _isfinite  #20 (line in Coconut source)
from math import isnan as _isnan  #20 (line in Coconut source)
import re as _re  #21 (line in Coconut source)
from struct import pack as _pack  #22 (line in Coconut source)
from struct import unpack as _unpack  #22 (line in Coconut source)
if TYPE_CHECKING:  #23 (line in Coconut source)
    import typing as T  #23 (line in Coconut source)
else:  #23 (line in Coconut source)
    try:  #23 (line in Coconut source)
        T = _coconut.typing  #23 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #23 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #23 (line in Coconut source)

from prelude.base.foldable import toList  #25 (line in Coconut source)
from prelude.base.instances import defines  #26 (line in Coconut source)
from prelude.base.instances import method  #26 (line in Coconut source)
from prelude.base.types import Either  #27 (line in Coconut source)
from prelude.base.types import Just  #27 (line in Coconut source)
from prelude.base.types import Left  #27 (line in Coconut source)
from prelude.base.types import Nothing  #27 (line in Coconut source)
from prelude.base.types import Right  #27 (line in Coconut source)
from prelude.base.types import nothing  #27 (line in Coconut source)
import prelude.Data.Aeson as _Aeson  #28 (line in Coconut source)
from prelude.Data.Aeson import Value  #29 (line in Coconut source)
from prelude.Data.Aeson import fromJSON  #29 (line in Coconut source)
from prelude.Data.Aeson import toJSON  #29 (line in Coconut source)
from prelude.Data.Int import FixedInt  #30 (line in Coconut source)
from prelude.Data.Time.Clock import NominalDiffTime  #31 (line in Coconut source)
from prelude.Data.Time.Clock import UTCTime  #31 (line in Coconut source)
from prelude.Data.Time.Clock import posixSecondsToUTCTime  #31 (line in Coconut source)
from prelude.Data.Time.Clock import utcTimeToPOSIXSeconds  #31 (line in Coconut source)
from prelude.Proto3.Suite.Class import Alternatives  #34 (line in Coconut source)
from prelude.Proto3.Suite.Class import DurationKind  #34 (line in Coconut source)
from prelude.Proto3.Suite.Class import EnumKind  #34 (line in Coconut source)
from prelude.Proto3.Suite.Class import INTEGERS  #34 (line in Coconut source)
from prelude.Proto3.Suite.Class import Kind  #34 (line in Coconut source)
from prelude.Proto3.Suite.Class import Many  #34 (line in Coconut source)
from prelude.Proto3.Suite.Class import MessageKind  #34 (line in Coconut source)
from prelude.Proto3.Suite.Class import One  #34 (line in Coconut source)
from prelude.Proto3.Suite.Class import Perhaps  #34 (line in Coconut source)
from prelude.Proto3.Suite.Class import Scalar  #34 (line in Coconut source)
from prelude.Proto3.Suite.Class import Spec  #34 (line in Coconut source)
from prelude.Proto3.Suite.Class import Table  #34 (line in Coconut source)
from prelude.Proto3.Suite.Class import TimestampKind  #34 (line in Coconut source)
from prelude.Proto3.Suite.Class import WrapperKind  #34 (line in Coconut source)
from prelude.Proto3.Suite.Class import default_of  #34 (line in Coconut source)
from prelude.Proto3.Suite.Class import enum_from  #34 (line in Coconut source)
from prelude.Proto3.Suite.Class import enum_number  #34 (line in Coconut source)
from prelude.Proto3.Suite.Class import enumerate_  #34 (line in Coconut source)
from prelude.Proto3.Suite.Class import is_a  #34 (line in Coconut source)
from prelude.Proto3.Suite.Class import nameOf  #34 (line in Coconut source)
from prelude.Proto3.Suite.Class import omitted  #34 (line in Coconut source)
from prelude.Proto3.Suite.Class import option_of  #34 (line in Coconut source)
from prelude.Proto3.Suite.Class import specs_of  #34 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import Bool  #59 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import Bytes  #59 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import DotProtoPrimType  #59 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import Double  #59 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import Fixed64  #59 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import Float  #59 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import Int64  #59 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import SFixed64  #59 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import SInt64  #59 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import String  #59 (line in Coconut source)
from prelude.Proto3.Suite.DotProto.AST import UInt64  #59 (line in Coconut source)
from prelude.Proto3.Wire.Encode import in_range  #72 (line in Coconut source)
from prelude.typevars import TypeForm  #73 (line in Coconut source)
from prelude.util import type_parts  #74 (line in Coconut source)


class ToJSONPB(T.Protocol):  #77 (line in Coconut source)
    """
    class ToJSONPB a where
      toJSONPB :: a -> Options -> Value
    -- overridden by __toJSONPB__, which can also give what JSON is in Python
    """  #82 (line in Coconut source)
    def __toJSONPB__(self, options: Options, /) -> T.Any:  #83 (line in Coconut source)
        ...  #83 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #83 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #83 (line in Coconut source)

class FromJSONPB(T.Protocol):  #86 (line in Coconut source)
    """
    class FromJSONPB a where
      parseJSONPB :: Value -> Parser a
    -- overridden by a static __parseJSONPB__, which gets what JSON is in Python, and
    --  raises a ValueError if it's wrong
    """  #92 (line in Coconut source)
    @staticmethod  #93 (line in Coconut source)
    def __parseJSONPB__(v: T.Any, /) -> T.Any:  #94 (line in Coconut source)
        ...  #94 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #94 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #94 (line in Coconut source)

class Options(_coconut.NamedTuple("Options", [("optEmitDefaultValuedFields", 'bool'), ("optEmitNamedOneof", 'bool'), ("optPreserveFieldNames", 'bool')])):  #97 (line in Coconut source)
    """
    data Options
    -- whether fields are there although they're 0, "", False, or empty; whether a
    --  oneof is an object of its own, in a field with the oneof's name, which no other
    --  language does; and whether fields are called what a .proto file calls them
    """  #107 (line in Coconut source)


    #: defaultOptions :: Options
    #: -- with the fields' defaults, and oneofs with names
    __slots__ = ()  #97 (line in Coconut source)
    _coconut_is_data = True  #97 (line in Coconut source)
    __match_args__ = ('optEmitDefaultValuedFields', 'optEmitNamedOneof', 'optPreserveFieldNames')  #97 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #97 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #97 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #97 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #97 (line in Coconut source)
    def __eq__(self, other):  #97 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #97 (line in Coconut source)
    def __hash__(self):  #97 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #97 (line in Coconut source)
    if not TYPE_CHECKING:  #97 (line in Coconut source)
        optEmitDefaultValuedFields: bool  #97 (line in Coconut source)
        optEmitNamedOneof: bool  #97 (line in Coconut source)
        optPreserveFieldNames: bool  #97 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #97 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #97 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #97 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #97 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #97 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (optEmitDefaultValuedFields, optEmitNamedOneof, optPreserveFieldNames,) = _coconut.data_field_getters(3)  #97 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #97 (line in Coconut source)
    def __new__(cls,  #97 (line in Coconut source)
        optEmitDefaultValuedFields: bool,  #98 (line in Coconut source)
        optEmitNamedOneof: bool,  #99 (line in Coconut source)
        optPreserveFieldNames: bool=False):  #100 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (optEmitDefaultValuedFields, optEmitNamedOneof, optPreserveFieldNames))  #97 (line in Coconut source)
    if not TYPE_CHECKING:  #97 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0]}  #97 (line in Coconut source)
        _field_defaults = {"optPreserveFieldNames": __new__.__defaults__[0]}  #97 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('optEmitDefaultValuedFields', 'optEmitNamedOneof', 'optPreserveFieldNames'))  #97 (line in Coconut source)

defaultOptions: Options = Options(True, True)  #112 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #112 (line in Coconut source)

#: jsonPBOptions :: Options
#: -- as other languages do it
jsonPBOptions: Options = Options(False, False)  #116 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #116 (line in Coconut source)


@_coconut_tco  #119 (line in Coconut source)
def toJSONPB(x: T.Any, options: Options, tp: T.Any=None) -> Value:  #119 (line in Coconut source)
    """
    toJSONPB :: ToJSONPB a => a -> Options -> Value
    """  #122 (line in Coconut source)
    return _coconut_tail_call_of(toJSON)(_message_to(options, (type(x) if tp is None else tp), x))  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toJSONPB)  #119 (line in Coconut source)


@_coconut_tco  #126 (line in Coconut source)
def toAesonValue(x: T.Any) -> Value:  #126 (line in Coconut source)
    """
    toAesonValue :: ToJSONPB a => a -> Value
    """  #129 (line in Coconut source)
    return _coconut_tail_call_of(toJSONPB)(x, defaultOptions)  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toAesonValue)  #126 (line in Coconut source)


@_coconut_tco  #133 (line in Coconut source)
def encode(options: Options, x: T.Any, tp: T.Any=None) -> bytes:  #133 (line in Coconut source)
    """
    encode :: ToJSONPB a => Options -> a -> ByteString
    """  #136 (line in Coconut source)
    return _coconut_tail_call_of(_Aeson.encode)(toJSONPB(x, options, tp))  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encode)  #133 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #140 (line in Coconut source)

@_coconut_tco  #143 (line in Coconut source)
def parseJSONPB(tp: TypeForm[_coconut_typevar_A_0], v: Value) -> Either[str, _coconut_typevar_A_0]:  #140 (line in Coconut source)
    """
    parseJSONPB :: FromJSONPB a => Value -> Parser a
    """  #143 (line in Coconut source)
    try:  #144 (line in Coconut source)
        return Right(_message_from(tp, T.cast(T.Any, fromJSON(T.Any, v)).x))  #145 (line in Coconut source)
    except ValueError as problem:  #146 (line in Coconut source)
        return _coconut_tail_call_of(Left)(str(problem))  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseJSONPB)  #140 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #150 (line in Coconut source)

@_coconut_tco  #153 (line in Coconut source)
def eitherDecode(tp: TypeForm[_coconut_typevar_A_1], bs: _coconut.typing.Union[bytes, str]) -> Either[str, _coconut_typevar_A_1]:  #150 (line in Coconut source)
    """
    eitherDecode :: FromJSONPB a => ByteString -> Either String a
    """  #153 (line in Coconut source)
    return _coconut_tail_call_of(_Aeson.eitherDecode(T.Any, bs).__bind__)(lambda v: parseJSONPB(tp, toJSON(v)))  #154 (line in Coconut source)


# Names:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(eitherDecode)  #150 (line in Coconut source)


@_coconut_tco  #160 (line in Coconut source)
def jsonName(spec: Spec) -> str:  #160 (line in Coconut source)
    """What a field is called in JSON: its name without underscores, in camel case."""  #161 (line in Coconut source)
    if (__coconut_none_coalesce_0__ := spec.info.jsonName) is None:  #162 (line in Coconut source)
        return _coconut_tail_call_of(_re.sub)("_+(.?)", lambda m: m[1].upper(), spec.name)  #162 (line in Coconut source)
    return __coconut_none_coalesce_0__  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(jsonName)  #160 (line in Coconut source)


@_coconut_tco  #165 (line in Coconut source)
def _key(options: Options, spec: Spec) -> str:  #165 (line in Coconut source)
    if options.optPreserveFieldNames:  #166 (line in Coconut source)
        return spec.name  #166 (line in Coconut source)
    return _coconut_tail_call_of(jsonName)(spec)  #166 (line in Coconut source)


# Writing:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_key)  #165 (line in Coconut source)


if TYPE_CHECKING:  #172 (line in Coconut source)
    @_coconut_tco  #172 (line in Coconut source)
    def _message_to(options: Options, tp: T.Any, x: T.Any) -> T.Any:  #172 (line in Coconut source)

        _coconut_case_x_0 = x  #174 (line in Coconut source)
        if (defines)(_coconut_case_x_0, "__toJSONPB__"):  #174 (line in Coconut source)
            return (method(_coconut_case_x_0, "__toJSONPB__")(options))  #175 (line in Coconut source)
        _coconut_case_x_1 = _coconut_sentinel  #177 (line in Coconut source)
        return dict(flatten(  #177 (line in Coconut source)
            (_field_to(options, spec, getattr(_coconut_case_x_1, spec.attribute)) for spec in specs_of(tp))))  #178 (line in Coconut source)


else:  #172 (line in Coconut source)
    @_coconut_tco  #172 (line in Coconut source)
    @_coconut_match_params('0 options, tp, x', {"options": 'Options', "tp": 'T.Any', "x": 'T.Any', "return": 'T.Any'})  #172 (line in Coconut source)
    def _message_to(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #172 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #172 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #172 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #172 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #172 (line in Coconut source)
        if not _coconut_match_check_0:  #174 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #174 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("options" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #174 (line in Coconut source)
                _coconut_match_set_name_options = _coconut_match_args[0]  #174 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #174 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_0  #174 (line in Coconut source)
                if not _coconut_match_kwargs:  #174 (line in Coconut source)
                    _coconut_match_check_0 = True  #174 (line in Coconut source)
            if _coconut_match_check_0:  #174 (line in Coconut source)
                options = _coconut_match_set_name_options  #174 (line in Coconut source)
                x = _coconut_match_set_name_x  #174 (line in Coconut source)
                if (defines)(x, "__toJSONPB__"):  #174 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__toJSONPB__"))(options)  #175 (line in Coconut source)
                else:  #174 (line in Coconut source)
                    _coconut_match_check_0 = False  #174 (line in Coconut source)

        if not _coconut_match_check_0:  #177 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #177 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("options" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #177 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("options")  #177 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tp")  #177 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #177 (line in Coconut source)
                _coconut_match_set_name_options = _coconut_match_temp_1  #177 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_2  #177 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_3  #177 (line in Coconut source)
                if not _coconut_match_kwargs:  #177 (line in Coconut source)
                    _coconut_match_check_0 = True  #177 (line in Coconut source)
            if _coconut_match_check_0:  #177 (line in Coconut source)
                options = _coconut_match_set_name_options  #177 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #177 (line in Coconut source)
                x = _coconut_match_set_name_x  #177 (line in Coconut source)

                return dict(flatten(  #177 (line in Coconut source)
                    (_field_to(options, spec, getattr(x, spec.attribute)) for spec in specs_of(tp))))  #178 (line in Coconut source)



        if _coconut_match_check_0 is False:  #172 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _message_to', _coconut_match_args, _coconut_match_kwargs)  #172 (line in Coconut source)




def _field_to(options: Options, spec: Spec, x: T.Any) -> T.List[(_coconut.typing.Tuple[str, T.Any])]:  #182 (line in Coconut source)
    """A field as an object's, or nothing if it isn't there."""  #183 (line in Coconut source)
    key = _key(options, spec)  #184 (line in Coconut source)
    emits = options.optEmitDefaultValuedFields  #185 (line in Coconut source)
    _coconut_case_match_to_0 = spec.shape  #186 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #187 (line in Coconut source)
    if TYPE_CHECKING:  #187 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #187 (line in Coconut source)
        _coconut_match_set_name_kind = _coconut.unmatched  #187 (line in Coconut source)
        kind = _coconut.unmatched  #187 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, One if TYPE_CHECKING or _coconut_type(One) is _coconut_type else _coconut_checkable(One)):  #187 (line in Coconut source)
        _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_0, One, 'One', 1)  # type: _coconut_matched_fields  #187 (line in Coconut source)
        if _coconut_match_temp_4 is not None:  #187 (line in Coconut source)
            _coconut_match_set_name_kind = _coconut_match_temp_4[0]  #187 (line in Coconut source)
            _coconut_case_match_check_0 = True  #187 (line in Coconut source)
    if _coconut_case_match_check_0:  #187 (line in Coconut source)
        kind = _coconut_match_set_name_kind  #187 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #187 (line in Coconut source)
        return ([]  #188 (line in Coconut source)
            if omitted(kind, x) and not emits  #190 (line in Coconut source)
            else [(key, _value_to(options, kind, x)),])  #191 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #193 (line in Coconut source)
        if TYPE_CHECKING:  #193 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #193 (line in Coconut source)
            _coconut_match_set_name_kind = _coconut.unmatched  #193 (line in Coconut source)
            _coconut_match_set_name_wraps = _coconut.unmatched  #193 (line in Coconut source)
            kind = _coconut.unmatched  #193 (line in Coconut source)
            wraps = _coconut.unmatched  #193 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Perhaps if TYPE_CHECKING or _coconut_type(Perhaps) is _coconut_type else _coconut_checkable(Perhaps)):  #193 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_0, Perhaps, 'Perhaps', 2)  # type: _coconut_matched_fields  #193 (line in Coconut source)
            if _coconut_match_temp_5 is not None:  #193 (line in Coconut source)
                _coconut_match_set_name_kind = _coconut_match_temp_5[0]  #193 (line in Coconut source)
                _coconut_match_set_name_wraps = _coconut_match_temp_5[1]  #193 (line in Coconut source)
                _coconut_case_match_check_0 = True  #193 (line in Coconut source)
        if _coconut_case_match_check_0:  #193 (line in Coconut source)
            kind = _coconut_match_set_name_kind  #193 (line in Coconut source)
            wraps = _coconut_match_set_name_wraps  #193 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #193 (line in Coconut source)
            return [] if x is None or (isinstance)(x, Nothing) else [  #194 (line in Coconut source)
                (key, _value_to(options, kind, x.x if wraps else x)),]  #195 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #197 (line in Coconut source)
        if TYPE_CHECKING:  #197 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #197 (line in Coconut source)
            _coconut_match_set_name_kind = _coconut.unmatched  #197 (line in Coconut source)
            kind = _coconut.unmatched  #197 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Many if TYPE_CHECKING or _coconut_type(Many) is _coconut_type else _coconut_checkable(Many)):  #197 (line in Coconut source)
            _coconut_match_temp_6 = _coconut_match_fields(_coconut_case_match_to_0, Many, 'Many', 3)  # type: _coconut_matched_fields  #197 (line in Coconut source)
            if _coconut_match_temp_6 is not None:  #197 (line in Coconut source)
                _coconut_match_set_name_kind = _coconut_match_temp_6[0]  #197 (line in Coconut source)
                _coconut_case_match_check_0 = True  #197 (line in Coconut source)
        if _coconut_case_match_check_0:  #197 (line in Coconut source)
            kind = _coconut_match_set_name_kind  #197 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #197 (line in Coconut source)
            values = [_value_to(options, kind, y) for y in toList(x)]  #198 (line in Coconut source)
            return [(key, values),] if values or emits else []  #199 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #200 (line in Coconut source)
        if TYPE_CHECKING:  #200 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #200 (line in Coconut source)
            _coconut_match_set_name_key_kind = _coconut.unmatched  #200 (line in Coconut source)
            _coconut_match_set_name_kind = _coconut.unmatched  #200 (line in Coconut source)
            key_kind = _coconut.unmatched  #200 (line in Coconut source)
            kind = _coconut.unmatched  #200 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Table if TYPE_CHECKING or _coconut_type(Table) is _coconut_type else _coconut_checkable(Table)):  #200 (line in Coconut source)
            _coconut_match_temp_7 = _coconut_match_fields(_coconut_case_match_to_0, Table, 'Table', 2)  # type: _coconut_matched_fields  #200 (line in Coconut source)
            if _coconut_match_temp_7 is not None:  #200 (line in Coconut source)
                _coconut_match_set_name_key_kind = _coconut_match_temp_7[0]  #200 (line in Coconut source)
                _coconut_match_set_name_kind = _coconut_match_temp_7[1]  #200 (line in Coconut source)
                _coconut_case_match_check_0 = True  #200 (line in Coconut source)
        if _coconut_case_match_check_0:  #200 (line in Coconut source)
            key_kind = _coconut_match_set_name_key_kind  #200 (line in Coconut source)
            kind = _coconut_match_set_name_kind  #200 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #200 (line in Coconut source)
            entries = {  #201 (line in Coconut source)
                _map_key(key_kind, _value_to(options, key_kind, k)): _value_to(  #202 (line in Coconut source)
                    options, kind, v)  #203 (line in Coconut source)
                for k, v in x.items()}  #205 (line in Coconut source)
            return [(key, entries),] if entries or emits else []  #207 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #208 (line in Coconut source)
        if TYPE_CHECKING:  #208 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #208 (line in Coconut source)
            _coconut_match_set_name_specs = _coconut.unmatched  #208 (line in Coconut source)
            _coconut_match_set_name_wraps = _coconut.unmatched  #208 (line in Coconut source)
            specs = _coconut.unmatched  #208 (line in Coconut source)
            wraps = _coconut.unmatched  #208 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Alternatives if TYPE_CHECKING or _coconut_type(Alternatives) is _coconut_type else _coconut_checkable(Alternatives)):  #208 (line in Coconut source)
            _coconut_match_temp_8 = _coconut_match_fields(_coconut_case_match_to_0, Alternatives, 'Alternatives', 2)  # type: _coconut_matched_fields  #208 (line in Coconut source)
            if _coconut_match_temp_8 is not None:  #208 (line in Coconut source)
                _coconut_match_set_name_specs = _coconut_match_temp_8[0]  #208 (line in Coconut source)
                _coconut_match_set_name_wraps = _coconut_match_temp_8[1]  #208 (line in Coconut source)
                _coconut_case_match_check_0 = True  #208 (line in Coconut source)
        if _coconut_case_match_check_0:  #208 (line in Coconut source)
            specs = _coconut_match_set_name_specs  #208 (line in Coconut source)
            wraps = _coconut_match_set_name_wraps  #208 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #208 (line in Coconut source)
            if x is None or (isinstance)(x, Nothing):  #209 (line in Coconut source)
                return []  #210 (line in Coconut source)
            bare = x.x if wraps else x  #211 (line in Coconut source)
            option = option_of(specs, bare)  #212 (line in Coconut source)
            pair = (  #213 (line in Coconut source)
                _key(options, option),  #214 (line in Coconut source)
                _value_to(options, T.cast(T.Any, option.shape).kind, bare[0]))  #215 (line in Coconut source)
            return [(key, dict([pair,])),] if options.optEmitNamedOneof else [pair,]  #217 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #186 (line in Coconut source)
        if TYPE_CHECKING:  #186 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #186 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(One, 1)[0] or One) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Perhaps, 2)[0] or Perhaps) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Many, 3)[0] or Many) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Table, 2)[0] or Table) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Alternatives, 2)[0] or Alternatives):  #186 (line in Coconut source)
                _coconut.match_already_handled()  #186 (line in Coconut source)
            else:  #186 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #186 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #186 (line in Coconut source)
            assert not _coconut.isinstance(spec.shape, (_coconut.unhandled_data_type(One, 1)[0] or One, _coconut.unhandled_data_type(Perhaps, 2)[0] or Perhaps, _coconut.unhandled_data_type(Many, 3)[0] or Many, _coconut.unhandled_data_type(Table, 2)[0] or Table, _coconut.unhandled_data_type(Alternatives, 2)[0] or Alternatives))  #186 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_field_to)  #182 (line in Coconut source)


def _map_key(kind: Kind, v: T.Any) -> str:  #220 (line in Coconut source)
    return ("true" if v else "false") if (_coconut.isinstance)(v, bool) else str(v)  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_map_key)  #220 (line in Coconut source)


_AS_STRINGS = (Int64, UInt64, SInt64, Fixed64, SFixed64)  #224 (line in Coconut source)


if TYPE_CHECKING:  #227 (line in Coconut source)
    @_coconut_tco  #227 (line in Coconut source)
    def _value_to(options: Options, kind: Kind, x: T.Any) -> T.Any:  #227 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #227 (line in Coconut source)
            if _coconut.isinstance(kind, _coconut.unhandled_data_type(Scalar, 2)[0] or Scalar) or _coconut.isinstance(kind, _coconut.unhandled_data_type(EnumKind, 2)[0] or EnumKind) or _coconut.isinstance(kind, _coconut.unhandled_data_type(MessageKind, 1)[0] or MessageKind) or _coconut.isinstance(kind, _coconut.unhandled_data_type(WrapperKind, 1)[0] or WrapperKind) or _coconut.isinstance(kind, _coconut.unhandled_data_type(TimestampKind, 0)[0] or TimestampKind) or _coconut.isinstance(kind, _coconut.unhandled_data_type(DurationKind, 0)[0] or DurationKind):  #227 (line in Coconut source)
                pass  #227 (line in Coconut source)
            else:  #227 (line in Coconut source)
                _coconut.match_must_be_total(kind)  #227 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Scalar, 'Scalar', 2)  # type: _coconut_matched_fields  #229 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, EnumKind, 'EnumKind', 2)  # type: _coconut_matched_fields  #230 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, MessageKind, 'MessageKind', 1)  # type: _coconut_matched_fields  #234 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, WrapperKind, 'WrapperKind', 1)  # type: _coconut_matched_fields  #235 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, TimestampKind, 'TimestampKind', 0)  # type: _coconut_matched_fields  #236 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, DurationKind, 'DurationKind', 0)  # type: _coconut_matched_fields  #237 (line in Coconut source)
        if _coconut.isinstance(kind, Scalar):  #229 (line in Coconut source)
            prim = _coconut.data_fields_tuple(_coconut.fields_of(Scalar)(kind))[0]  #229 (line in Coconut source)
            return _scalar_to(prim, x)  #229 (line in Coconut source)
        if _coconut.isinstance(kind, EnumKind):  #230 (line in Coconut source)
            _coconut_case_tp_0 = _coconut.data_fields_tuple(_coconut.fields_of(EnumKind)(kind))[0]  #230 (line in Coconut source)
            _coconut_where_n_0 = enum_number(_coconut_case_tp_0, x)  #233 (line in Coconut source)
            return ({m: name for name, m in reversed(enumerate_(_coconut_case_tp_0))}.get(_coconut_where_n_0, _coconut_where_n_0))  #231 (line in Coconut source)

        if _coconut.isinstance(kind, MessageKind):  #234 (line in Coconut source)
            _coconut_case_tp_1 = _coconut.data_fields_tuple(_coconut.fields_of(MessageKind)(kind))[0]  #234 (line in Coconut source)
            return _message_to(options, _coconut_case_tp_1, x)  #234 (line in Coconut source)
        if _coconut.isinstance(kind, WrapperKind):  #235 (line in Coconut source)
            inner = _coconut.data_fields_tuple(_coconut.fields_of(WrapperKind)(kind))[0]  #235 (line in Coconut source)
            return _value_to(options, inner, x)  #235 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(TimestampKind, _coconut.typing.cast(TimestampKind, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #236 (line in Coconut source)
        if _coconut.is_instance(kind, _coconut_case_instance_0):  #236 (line in Coconut source)
            return _moment(utcTimeToPOSIXSeconds(x).picoseconds // 1000)  #236 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(DurationKind, _coconut.typing.cast(DurationKind, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #237 (line in Coconut source)
        if _coconut.is_instance(kind, _coconut_case_instance_1):  #237 (line in Coconut source)
            return _duration(x.picoseconds // 1000)  #237 (line in Coconut source)


        raise _coconut.NotImplementedError  #227 (line in Coconut source)
else:  #227 (line in Coconut source)
    @_coconut_tco  #227 (line in Coconut source)
    @_coconut_match_params('2 options, kind, x', {"options": 'Options', "kind": 'Kind', "x": 'T.Any', "return": 'T.Any'})  #227 (line in Coconut source)
    def _value_to(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #227 (line in Coconut source)

        while True:  #227 (line in Coconut source)
            _coconut_match_check_1 = False  # type: _coconut.bool  #227 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #227 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #227 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #227 (line in Coconut source)
            if not _coconut_match_check_1:  #229 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #229 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #229 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[1]  #229 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #229 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_9, Scalar if TYPE_CHECKING or _coconut_type(Scalar) is _coconut_type else _coconut_checkable(Scalar)):  #229 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_9, Scalar, 'Scalar', 2)  # type: _coconut_matched_fields  #229 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_10  #229 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #229 (line in Coconut source)
                            _coconut_match_set_name_prim = _coconut_match_temp_11[0]  #229 (line in Coconut source)
                            if not _coconut_match_kwargs:  #229 (line in Coconut source)
                                _coconut_match_check_1 = True  #229 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #229 (line in Coconut source)
                            _coconut_match_check_1 = None  #229 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_9, Scalar, 'Scalar', 2, ())  #229 (line in Coconut source)
                if _coconut_match_check_1:  #229 (line in Coconut source)
                    prim = _coconut_match_set_name_prim  #229 (line in Coconut source)
                    x = _coconut_match_set_name_x  #229 (line in Coconut source)

                    return _coconut_tail_call_of(_scalar_to)(prim, x)  #229 (line in Coconut source)

            if not _coconut_match_check_1:  #230 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #230 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #230 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[1]  #230 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #230 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_12, EnumKind if TYPE_CHECKING or _coconut_type(EnumKind) is _coconut_type else _coconut_checkable(EnumKind)):  #230 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_12, EnumKind, 'EnumKind', 2)  # type: _coconut_matched_fields  #230 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_13  #230 (line in Coconut source)
                        if _coconut_match_temp_14 is not None:  #230 (line in Coconut source)
                            _coconut_match_set_name_tp = _coconut_match_temp_14[0]  #230 (line in Coconut source)
                            if not _coconut_match_kwargs:  #230 (line in Coconut source)
                                _coconut_match_check_1 = True  #230 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_14 is None:  #230 (line in Coconut source)
                            _coconut_match_check_1 = None  #230 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_12, EnumKind, 'EnumKind', 2, ())  #230 (line in Coconut source)
                if _coconut_match_check_1:  #230 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #230 (line in Coconut source)
                    x = _coconut_match_set_name_x  #230 (line in Coconut source)

                    _coconut_where_n_0 = enum_number(tp, x)  #233 (line in Coconut source)
                    return _coconut_tail_call_of({m: name for name, m in reversed(enumerate_(tp))}.get)(_coconut_where_n_0, _coconut_where_n_0)  #231 (line in Coconut source)


            if not _coconut_match_check_1:  #234 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #234 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("options" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #234 (line in Coconut source)
                    _coconut_match_set_name_options = _coconut_match_args[0]  #234 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[1]  #234 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #234 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_15, MessageKind if TYPE_CHECKING or _coconut_type(MessageKind) is _coconut_type else _coconut_checkable(MessageKind)):  #234 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_15, MessageKind, 'MessageKind', 1)  # type: _coconut_matched_fields  #234 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_16  #234 (line in Coconut source)
                        if _coconut_match_temp_17 is not None:  #234 (line in Coconut source)
                            _coconut_match_set_name_tp = _coconut_match_temp_17[0]  #234 (line in Coconut source)
                            if not _coconut_match_kwargs:  #234 (line in Coconut source)
                                _coconut_match_check_1 = True  #234 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_17 is None:  #234 (line in Coconut source)
                            _coconut_match_check_1 = None  #234 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_15, MessageKind, 'MessageKind', 1, ())  #234 (line in Coconut source)
                if _coconut_match_check_1:  #234 (line in Coconut source)
                    options = _coconut_match_set_name_options  #234 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #234 (line in Coconut source)
                    x = _coconut_match_set_name_x  #234 (line in Coconut source)

                    return _coconut_tail_call_of(_message_to)(options, tp, x)  #234 (line in Coconut source)

            if not _coconut_match_check_1:  #235 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #235 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("options" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #235 (line in Coconut source)
                    _coconut_match_set_name_options = _coconut_match_args[0]  #235 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[1]  #235 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #235 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_18, WrapperKind if TYPE_CHECKING or _coconut_type(WrapperKind) is _coconut_type else _coconut_checkable(WrapperKind)):  #235 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_18, WrapperKind, 'WrapperKind', 1)  # type: _coconut_matched_fields  #235 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_19  #235 (line in Coconut source)
                        if _coconut_match_temp_20 is not None:  #235 (line in Coconut source)
                            _coconut_match_set_name_inner = _coconut_match_temp_20[0]  #235 (line in Coconut source)
                            if not _coconut_match_kwargs:  #235 (line in Coconut source)
                                _coconut_match_check_1 = True  #235 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_20 is None:  #235 (line in Coconut source)
                            _coconut_match_check_1 = None  #235 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_18, WrapperKind, 'WrapperKind', 1, ())  #235 (line in Coconut source)
                if _coconut_match_check_1:  #235 (line in Coconut source)
                    options = _coconut_match_set_name_options  #235 (line in Coconut source)
                    inner = _coconut_match_set_name_inner  #235 (line in Coconut source)
                    x = _coconut_match_set_name_x  #235 (line in Coconut source)

                    try:  #235 (line in Coconut source)
                        _coconut_tre_check_0 = _value_to is _coconut_recursive_func_0  #235 (line in Coconut source)
                    except _coconut.NameError:  #235 (line in Coconut source)
                        _coconut_tre_check_0 = False  #235 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #235 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (options, inner, x,), {}  #235 (line in Coconut source)
                        continue  #235 (line in Coconut source)
                    else:  #235 (line in Coconut source)
                        return _coconut_tail_call_of(_value_to)(options, inner, x)  #235 (line in Coconut source)


            if not _coconut_match_check_1:  #236 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #236 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #236 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[1]  #236 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #236 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_21, TimestampKind if TYPE_CHECKING or _coconut_type(TimestampKind) is _coconut_type else _coconut_checkable(TimestampKind)):  #236 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_21, TimestampKind, 'TimestampKind', 0)  # type: _coconut_matched_fields  #236 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_22  #236 (line in Coconut source)
                        if _coconut_match_temp_23 is not None:  #236 (line in Coconut source)
                            if not _coconut_match_kwargs:  #236 (line in Coconut source)
                                _coconut_match_check_1 = True  #236 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_23 is None:  #236 (line in Coconut source)
                            _coconut_match_check_1 = None  #236 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_21, TimestampKind, 'TimestampKind', 0, ())  #236 (line in Coconut source)
                if _coconut_match_check_1:  #236 (line in Coconut source)
                    x = _coconut_match_set_name_x  #236 (line in Coconut source)

                    return _coconut_tail_call_of(_moment)(utcTimeToPOSIXSeconds(x).picoseconds // 1000)  #236 (line in Coconut source)

            if not _coconut_match_check_1:  #237 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #237 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #237 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[1]  #237 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #237 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_24, DurationKind if TYPE_CHECKING or _coconut_type(DurationKind) is _coconut_type else _coconut_checkable(DurationKind)):  #237 (line in Coconut source)
                        _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_24, DurationKind, 'DurationKind', 0)  # type: _coconut_matched_fields  #237 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_25  #237 (line in Coconut source)
                        if _coconut_match_temp_26 is not None:  #237 (line in Coconut source)
                            if not _coconut_match_kwargs:  #237 (line in Coconut source)
                                _coconut_match_check_1 = True  #237 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_26 is None:  #237 (line in Coconut source)
                            _coconut_match_check_1 = None  #237 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_24, DurationKind, 'DurationKind', 0, ())  #237 (line in Coconut source)
                if _coconut_match_check_1:  #237 (line in Coconut source)
                    x = _coconut_match_set_name_x  #237 (line in Coconut source)

                    return _coconut_tail_call_of(_duration)(x.picoseconds // 1000)  #237 (line in Coconut source)



            if not _coconut_match_check_1:  #227 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _value_to', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_0)  #227 (line in Coconut source)
            return None  #227 (line in Coconut source)

    _coconut_recursive_func_0 = _value_to  #227 (line in Coconut source)



if TYPE_CHECKING:  #240 (line in Coconut source)
    @_coconut_tco  #240 (line in Coconut source)
    def _scalar_to(prim: DotProtoPrimType, x: T.Any) -> T.Any:  #240 (line in Coconut source)

        _coconut_case_fields_6 = _coconut_match_fields(None, Bytes, 'Bytes', 0)  # type: _coconut_matched_fields  #242 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, Bool, 'Bool', 0)  # type: _coconut_matched_fields  #243 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, Double, 'Double', 0)  # type: _coconut_matched_fields  #244 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, Float, 'Float', 0)  # type: _coconut_matched_fields  #245 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, String, 'String', 0)  # type: _coconut_matched_fields  #246 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(Bytes, _coconut.typing.cast(Bytes, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #242 (line in Coconut source)
        if _coconut.is_instance(prim, _coconut_case_instance_2):  #242 (line in Coconut source)
            return _b64encode(x).decode("ascii")  #242 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(Bool, _coconut.typing.cast(Bool, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #243 (line in Coconut source)
        if _coconut.is_instance(prim, _coconut_case_instance_3):  #243 (line in Coconut source)
            return bool(x)  #243 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(Double, _coconut.typing.cast(Double, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #244 (line in Coconut source)
        if _coconut.is_instance(prim, _coconut_case_instance_4):  #244 (line in Coconut source)
            return _number(x)  #244 (line in Coconut source)
        _coconut_case_instance_5 = _coconut.instance_of(Float, _coconut.typing.cast(Float, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #245 (line in Coconut source)
        if _coconut.is_instance(prim, _coconut_case_instance_5):  #245 (line in Coconut source)
            return _number(_shortest(x) if _isfinite(x) else x)  #245 (line in Coconut source)
        _coconut_case_instance_6 = _coconut.instance_of(String, _coconut.typing.cast(String, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #246 (line in Coconut source)
        if _coconut.is_instance(prim, _coconut_case_instance_6):  #246 (line in Coconut source)
            return str(x)  #246 (line in Coconut source)
        _coconut_case_x_2 = x  #247 (line in Coconut source)
        if (isinstance)(prim, _AS_STRINGS):  #247 (line in Coconut source)
            return str(int(_coconut_case_x_2))  #247 (line in Coconut source)
        return int(x)  #248 (line in Coconut source)


else:  #240 (line in Coconut source)
    @_coconut_tco  #240 (line in Coconut source)
    @_coconut_match_params('0 prim, x', {"prim": 'DotProtoPrimType', "x": 'T.Any', "return": 'T.Any'})  #240 (line in Coconut source)
    def _scalar_to(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #240 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #240 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #240 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #240 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #240 (line in Coconut source)
        if not _coconut_match_check_2:  #242 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #242 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #242 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0]  #242 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #242 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, Bytes if TYPE_CHECKING or _coconut_type(Bytes) is _coconut_type else _coconut_checkable(Bytes)):  #242 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_27, Bytes, 'Bytes', 0)  # type: _coconut_matched_fields  #242 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_28  #242 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #242 (line in Coconut source)
                        if not _coconut_match_kwargs:  #242 (line in Coconut source)
                            _coconut_match_check_2 = True  #242 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_29 is None:  #242 (line in Coconut source)
                        _coconut_match_check_2 = None  #242 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_27, Bytes, 'Bytes', 0, ())  #242 (line in Coconut source)
            if _coconut_match_check_2:  #242 (line in Coconut source)
                x = _coconut_match_set_name_x  #242 (line in Coconut source)

                return _coconut_tail_call_of(_b64encode(x).decode)("ascii")  #242 (line in Coconut source)

        if not _coconut_match_check_2:  #243 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #243 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #243 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0]  #243 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #243 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_30, Bool if TYPE_CHECKING or _coconut_type(Bool) is _coconut_type else _coconut_checkable(Bool)):  #243 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_fields(_coconut_match_temp_30, Bool, 'Bool', 0)  # type: _coconut_matched_fields  #243 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_31  #243 (line in Coconut source)
                    if _coconut_match_temp_32 is not None:  #243 (line in Coconut source)
                        if not _coconut_match_kwargs:  #243 (line in Coconut source)
                            _coconut_match_check_2 = True  #243 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_32 is None:  #243 (line in Coconut source)
                        _coconut_match_check_2 = None  #243 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_30, Bool, 'Bool', 0, ())  #243 (line in Coconut source)
            if _coconut_match_check_2:  #243 (line in Coconut source)
                x = _coconut_match_set_name_x  #243 (line in Coconut source)

                return bool(x)  #243 (line in Coconut source)

        if not _coconut_match_check_2:  #244 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #244 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #244 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0]  #244 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #244 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_33, Double if TYPE_CHECKING or _coconut_type(Double) is _coconut_type else _coconut_checkable(Double)):  #244 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_fields(_coconut_match_temp_33, Double, 'Double', 0)  # type: _coconut_matched_fields  #244 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_34  #244 (line in Coconut source)
                    if _coconut_match_temp_35 is not None:  #244 (line in Coconut source)
                        if not _coconut_match_kwargs:  #244 (line in Coconut source)
                            _coconut_match_check_2 = True  #244 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_35 is None:  #244 (line in Coconut source)
                        _coconut_match_check_2 = None  #244 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_33, Double, 'Double', 0, ())  #244 (line in Coconut source)
            if _coconut_match_check_2:  #244 (line in Coconut source)
                x = _coconut_match_set_name_x  #244 (line in Coconut source)

                return _coconut_tail_call_of(_number)(x)  #244 (line in Coconut source)

        if not _coconut_match_check_2:  #245 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #245 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #245 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0]  #245 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #245 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_36, Float if TYPE_CHECKING or _coconut_type(Float) is _coconut_type else _coconut_checkable(Float)):  #245 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_fields(_coconut_match_temp_36, Float, 'Float', 0)  # type: _coconut_matched_fields  #245 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_37  #245 (line in Coconut source)
                    if _coconut_match_temp_38 is not None:  #245 (line in Coconut source)
                        if not _coconut_match_kwargs:  #245 (line in Coconut source)
                            _coconut_match_check_2 = True  #245 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_38 is None:  #245 (line in Coconut source)
                        _coconut_match_check_2 = None  #245 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_36, Float, 'Float', 0, ())  #245 (line in Coconut source)
            if _coconut_match_check_2:  #245 (line in Coconut source)
                x = _coconut_match_set_name_x  #245 (line in Coconut source)

                return _coconut_tail_call_of(_number)(_shortest(x) if _isfinite(x) else x)  #245 (line in Coconut source)

        if not _coconut_match_check_2:  #246 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #246 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #246 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[0]  #246 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #246 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_39, String if TYPE_CHECKING or _coconut_type(String) is _coconut_type else _coconut_checkable(String)):  #246 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_fields(_coconut_match_temp_39, String, 'String', 0)  # type: _coconut_matched_fields  #246 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_40  #246 (line in Coconut source)
                    if _coconut_match_temp_41 is not None:  #246 (line in Coconut source)
                        if not _coconut_match_kwargs:  #246 (line in Coconut source)
                            _coconut_match_check_2 = True  #246 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_41 is None:  #246 (line in Coconut source)
                        _coconut_match_check_2 = None  #246 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_39, String, 'String', 0, ())  #246 (line in Coconut source)
            if _coconut_match_check_2:  #246 (line in Coconut source)
                x = _coconut_match_set_name_x  #246 (line in Coconut source)

                return str(x)  #246 (line in Coconut source)

        if not _coconut_match_check_2:  #247 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #247 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("prim" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #247 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("prim")  #247 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #247 (line in Coconut source)
                _coconut_match_set_name_prim = _coconut_match_temp_42  #247 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_43  #247 (line in Coconut source)
                if not _coconut_match_kwargs:  #247 (line in Coconut source)
                    _coconut_match_check_2 = True  #247 (line in Coconut source)
            if _coconut_match_check_2:  #247 (line in Coconut source)
                prim = _coconut_match_set_name_prim  #247 (line in Coconut source)
                x = _coconut_match_set_name_x  #247 (line in Coconut source)
                if (isinstance)(prim, _AS_STRINGS):  #247 (line in Coconut source)

                    return str(int(x))  #247 (line in Coconut source)
                else:  #247 (line in Coconut source)
                    _coconut_match_check_2 = False  #247 (line in Coconut source)

        if not _coconut_match_check_2:  #248 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #248 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #248 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #248 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_44  #248 (line in Coconut source)
                if not _coconut_match_kwargs:  #248 (line in Coconut source)
                    _coconut_match_check_2 = True  #248 (line in Coconut source)
            if _coconut_match_check_2:  #248 (line in Coconut source)
                x = _coconut_match_set_name_x  #248 (line in Coconut source)

                return int(x)  #248 (line in Coconut source)



        if not _coconut_match_check_2:  #240 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _scalar_to', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_1)  #240 (line in Coconut source)




def _number(x: float) -> T.Any:  #251 (line in Coconut source)
    return (x if _isfinite(x)  #252 (line in Coconut source)
        else "NaN" if _isnan(x)  #253 (line in Coconut source)
        else "Infinity" if x > 0  #254 (line in Coconut source)
        else "-Infinity")  #255 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_number)  #251 (line in Coconut source)


def _shortest(x: float) -> float:  #259 (line in Coconut source)
    """The number with the fewest digits that's the same one in 32 bits."""  #260 (line in Coconut source)
    _coconut_where_single_0 = _coconut_base_compose(_coconut_partial(_pack, "<f"), (_coconut_partial(_unpack, "<f"), 0, False))  #264 (line in Coconut source)


    return next(  #261 (line in Coconut source)
        (y for y in (float(f"{x:.{n}g}") for n in range(6, 10)) if _coconut_where_single_0(y) == _coconut_where_single_0(x)))  #262 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shortest)  #259 (line in Coconut source)


_SECOND = 10**9  #267 (line in Coconut source)
_EPOCH = _datetime(1970, 1, 1, tzinfo=_timezone.utc)  #268 (line in Coconut source)


def _fraction(nanos: int) -> str:  #271 (line in Coconut source)
    """The part of a second after its point, as 3, 6, or 9 digits if there is one."""  #272 (line in Coconut source)
    return (  #273 (line in Coconut source)
        "" if nanos == 0  #274 (line in Coconut source)
        else f".{nanos // 10**6:03}" if nanos % 10**6 == 0  #275 (line in Coconut source)
        else f".{nanos // 10**3:06}" if nanos % 10**3 == 0  #276 (line in Coconut source)
        else f".{nanos:09}")  #277 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fraction)  #271 (line in Coconut source)


def _moment(nanos: int) -> str:  #281 (line in Coconut source)
    _coconut_where_when_0 = _EPOCH + _timedelta(seconds=nanos // _SECOND)  #283 (line in Coconut source)


    return f"{_coconut_where_when_0.replace(tzinfo=None).isoformat()}{_fraction(nanos % _SECOND)}Z"  #282 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_moment)  #281 (line in Coconut source)


def _duration(nanos: int) -> str:  #286 (line in Coconut source)
    return f"{'-' if nanos < 0 else ''}{abs(nanos) // _SECOND}{_fraction(abs(nanos) % _SECOND)}s"  #287 (line in Coconut source)


# Reading:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_duration)  #286 (line in Coconut source)


def _wrong(expected: str, v: T.Any) -> T.NoReturn:  #293 (line in Coconut source)
    raise ValueError(f"expected {expected}, but got {v!r}")  #294 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wrong)  #293 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #297 (line in Coconut source)

def _within(where_: str, thunk: _coconut.typing.Callable[[], _coconut_typevar_A_2]) -> _coconut_typevar_A_2:  #297 (line in Coconut source)
    """Says where a mistake is."""  #298 (line in Coconut source)
    try:  #299 (line in Coconut source)
        return thunk()  #300 (line in Coconut source)
    except ValueError as problem:  #301 (line in Coconut source)
        raise ValueError(f"{where_}: {problem}") from None  #302 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_within)  #297 (line in Coconut source)


@_coconut_tco  #305 (line in Coconut source)
def _message_from(tp: T.Any, v: T.Any) -> T.Any:  #305 (line in Coconut source)
    origin = type_parts(tp)[0]  #306 (line in Coconut source)
    if (defines)(origin, "__parseJSONPB__"):  #307 (line in Coconut source)
        return _coconut_tail_call_of(method(origin, "__parseJSONPB__"))(v)  #308 (line in Coconut source)
    if not (_coconut.isinstance)(v, dict):  #309 (line in Coconut source)
        return _coconut_tail_call_of(_wrong)(f"an object for {nameOf(tp)}", v)  #310 (line in Coconut source)
    return _coconut_tail_call_of(origin)(**{  #311 (line in Coconut source)
        spec.attribute: _field_from(spec, v) for spec in specs_of(tp)})  #312 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_message_from)  #305 (line in Coconut source)


@_coconut_tco  #316 (line in Coconut source)
def _find(spec: Spec, fields: T.Dict[str, T.Any]) -> T.Any:  #316 (line in Coconut source)
    """A field's value, by either of its names."""  #317 (line in Coconut source)
    if (__coconut_none_coalesce_1__ := fields.get(jsonName(spec))) is None:  #318 (line in Coconut source)
        return _coconut_tail_call_of(fields.get)(spec.name)  #318 (line in Coconut source)
    return __coconut_none_coalesce_1__  #318 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_find)  #316 (line in Coconut source)


@_coconut_tco  #321 (line in Coconut source)
def _field_from(spec: Spec, fields: T.Dict[str, T.Any]) -> T.Any:  #321 (line in Coconut source)
    v = _find(spec, fields)  #322 (line in Coconut source)
    _coconut_case_match_to_1 = spec.shape  #323 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #324 (line in Coconut source)
    if TYPE_CHECKING:  #324 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #324 (line in Coconut source)
        _coconut_match_set_name_options = _coconut.unmatched  #324 (line in Coconut source)
        _coconut_match_set_name_wraps = _coconut.unmatched  #324 (line in Coconut source)
        options = _coconut.unmatched  #324 (line in Coconut source)
        wraps = _coconut.unmatched  #324 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Alternatives if TYPE_CHECKING or _coconut_type(Alternatives) is _coconut_type else _coconut_checkable(Alternatives)):  #324 (line in Coconut source)
        _coconut_match_temp_45 = _coconut_match_fields(_coconut_case_match_to_1, Alternatives, 'Alternatives', 2)  # type: _coconut_matched_fields  #324 (line in Coconut source)
        if _coconut_match_temp_45 is not None:  #324 (line in Coconut source)
            _coconut_match_set_name_options = _coconut_match_temp_45[0]  #324 (line in Coconut source)
            _coconut_match_set_name_wraps = _coconut_match_temp_45[1]  #324 (line in Coconut source)
            _coconut_case_match_check_1 = True  #324 (line in Coconut source)
    if _coconut_case_match_check_1:  #324 (line in Coconut source)
        options = _coconut_match_set_name_options  #324 (line in Coconut source)
        wraps = _coconut_match_set_name_wraps  #324 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #324 (line in Coconut source)
        return _coconut_tail_call_of(_option_from)(options, wraps, v if (_coconut.isinstance)(v, dict) else fields)  #325 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #326 (line in Coconut source)
        if TYPE_CHECKING:  #326 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #326 (line in Coconut source)
            assert not _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Alternatives, 2)[0] or Alternatives)  #326 (line in Coconut source)
            _coconut_match_set_name_shape = _coconut.unmatched  #326 (line in Coconut source)
            shape = _coconut.unmatched  #326 (line in Coconut source)
        _coconut_match_set_name_shape = _coconut_case_match_to_1  #326 (line in Coconut source)
        _coconut_case_match_check_1 = True  #326 (line in Coconut source)
        if _coconut_case_match_check_1:  #326 (line in Coconut source)
            shape = _coconut_match_set_name_shape  #326 (line in Coconut source)
        if _coconut_case_match_check_1 and not (v is None):  #326 (line in Coconut source)
            _coconut_case_match_check_1 = False  #326 (line in Coconut source)

        if _coconut_case_match_check_1 is True:  #326 (line in Coconut source)
            if TYPE_CHECKING:  #326 (line in Coconut source)
                assert v is None  #326 (line in Coconut source)
            return _coconut_tail_call_of(default_of)(shape)  #327 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #328 (line in Coconut source)
        if TYPE_CHECKING:  #328 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #328 (line in Coconut source)
            assert not _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Alternatives, 2)[0] or Alternatives)  #328 (line in Coconut source)
        shape = _coconut_case_match_to_1  #328 (line in Coconut source)
        return _coconut_tail_call_of(_within)(spec.name, lambda: _shape_from(shape, v))  #329 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_field_from)  #321 (line in Coconut source)


if TYPE_CHECKING:  #332 (line in Coconut source)
    @_coconut_tco  #332 (line in Coconut source)
    def _shape_from(shape: T.Any, v: T.Any) -> T.Any:  #332 (line in Coconut source)

        _coconut_case_fields_11 = _coconut_match_fields(None, One, 'One', 1)  # type: _coconut_matched_fields  #334 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, Perhaps, 'Perhaps', 2)  # type: _coconut_matched_fields  #335 (line in Coconut source)
        _coconut_case_fields_13 = _coconut_match_fields(None, Many, 'Many', 3)  # type: _coconut_matched_fields  #338 (line in Coconut source)
        _coconut_case_fields_14 = _coconut_match_fields(None, Table, 'Table', 2)  # type: _coconut_matched_fields  #341 (line in Coconut source)
        _coconut_case_fields_15 = _coconut_match_fields(None, Many, 'Many', 3)  # type: _coconut_matched_fields  #345 (line in Coconut source)
        if _coconut.isinstance(shape, One):  #334 (line in Coconut source)
            _coconut_case_kind_0 = _coconut.data_fields_tuple(_coconut.fields_of(One)(shape))[0]  #334 (line in Coconut source)
            return _value_from(_coconut_case_kind_0, v)  #334 (line in Coconut source)
        if _coconut.isinstance(shape, Perhaps):  #335 (line in Coconut source)
            _coconut_case_kind_1 = _coconut.data_fields_tuple(_coconut.fields_of(Perhaps)(shape))[0]  #335 (line in Coconut source)
            wraps = _coconut.data_fields_tuple(_coconut.fields_of(Perhaps)(shape))[1]  #335 (line in Coconut source)
            return (Just(_value_from(_coconut_case_kind_1, v)) if wraps else _value_from(_coconut_case_kind_1, v))  #336 (line in Coconut source)
        _coconut_case_item_0 = shape  #338 (line in Coconut source)
        _coconut_case_item_1 = v  #338 (line in Coconut source)
        if _coconut.bool():  #338 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Many)  #338 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, list)  #338 (line in Coconut source)
            _coconut_case_kind_2 = _coconut.data_fields_tuple(_coconut.fields_of(Many)(_coconut_case_item_0))[0]  #338 (line in Coconut source)
            back = _coconut.data_fields_tuple(_coconut.fields_of(Many)(_coconut_case_item_0))[2]  #338 (line in Coconut source)
            _coconut_case_v_0 = _coconut_case_item_1  #338 (line in Coconut source)
            return back([  #338 (line in Coconut source)
                _within(f"[{i}]", _coconut_partial(_value_from, _coconut_case_kind_2, x)) for i, x in enumerate(_coconut_case_v_0)])  #339 (line in Coconut source)
        _coconut_case_item_2 = shape  #341 (line in Coconut source)
        _coconut_case_item_3 = v  #341 (line in Coconut source)
        if _coconut.bool():  #341 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, Table)  #341 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, dict)  #341 (line in Coconut source)
            key = _coconut.data_fields_tuple(_coconut.fields_of(Table)(_coconut_case_item_2))[0]  #341 (line in Coconut source)
            _coconut_case_kind_3 = _coconut.data_fields_tuple(_coconut.fields_of(Table)(_coconut_case_item_2))[1]  #341 (line in Coconut source)
            _coconut_case_v_1 = _coconut_case_item_3  #341 (line in Coconut source)
            return frozendict({  #341 (line in Coconut source)
                _key_from(key, k): _within(f"[{k!r}]", _coconut_partial(_value_from, _coconut_case_kind_3, x))  #342 (line in Coconut source)
                for k, x in _coconut_case_v_1.items()})  #343 (line in Coconut source)
        if _coconut.isinstance(shape, Many):  #345 (line in Coconut source)
            _coconut_case_v_2 = _coconut_sentinel  #345 (line in Coconut source)
            return _wrong("an array", _coconut_case_v_2)  #345 (line in Coconut source)
        _coconut_case_v_3 = _coconut_sentinel  #346 (line in Coconut source)
        return _wrong("an object", _coconut_case_v_3)  #346 (line in Coconut source)


else:  #332 (line in Coconut source)
    @_coconut_tco  #332 (line in Coconut source)
    @_coconut_match_params('1 shape, v', {"shape": 'T.Any', "v": 'T.Any', "return": 'T.Any'})  #332 (line in Coconut source)
    def _shape_from(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #332 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #332 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #332 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #332 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #332 (line in Coconut source)
        if not TYPE_CHECKING:  #332 (line in Coconut source)
            _coconut_match_temp_46 = _coconut_sentinel  #332 (line in Coconut source)
        if not _coconut_match_check_3:  #334 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #334 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("v" in _coconut_match_kwargs)):  #334 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[0]  #334 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("v")  #334 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_47, One if TYPE_CHECKING or _coconut_type(One) is _coconut_type else _coconut_checkable(One)):  #334 (line in Coconut source)
                    _coconut_match_temp_49 = _coconut_match_fields(_coconut_match_temp_47, One, 'One', 1)  # type: _coconut_matched_fields  #334 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_48  #334 (line in Coconut source)
                    if _coconut_match_temp_49 is not None:  #334 (line in Coconut source)
                        _coconut_match_set_name_kind = _coconut_match_temp_49[0]  #334 (line in Coconut source)
                        if not _coconut_match_kwargs:  #334 (line in Coconut source)
                            _coconut_match_check_3 = True  #334 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_49 is None:  #334 (line in Coconut source)
                        _coconut_match_check_3 = None  #334 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_47, One, 'One', 1, ())  #334 (line in Coconut source)
            if _coconut_match_check_3:  #334 (line in Coconut source)
                kind = _coconut_match_set_name_kind  #334 (line in Coconut source)
                v = _coconut_match_set_name_v  #334 (line in Coconut source)

                return _coconut_tail_call_of(_value_from)(kind, v)  #334 (line in Coconut source)

        if not _coconut_match_check_3:  #335 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #335 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("v" in _coconut_match_kwargs)):  #335 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[0]  #335 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("v")  #335 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_50, Perhaps if TYPE_CHECKING or _coconut_type(Perhaps) is _coconut_type else _coconut_checkable(Perhaps)):  #335 (line in Coconut source)
                    _coconut_match_temp_52 = _coconut_match_fields(_coconut_match_temp_50, Perhaps, 'Perhaps', 2)  # type: _coconut_matched_fields  #335 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_51  #335 (line in Coconut source)
                    if _coconut_match_temp_52 is not None:  #335 (line in Coconut source)
                        _coconut_match_set_name_kind = _coconut_match_temp_52[0]  #335 (line in Coconut source)
                        _coconut_match_set_name_wraps = _coconut_match_temp_52[1]  #335 (line in Coconut source)
                        if not _coconut_match_kwargs:  #335 (line in Coconut source)
                            _coconut_match_check_3 = True  #335 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_52 is None:  #335 (line in Coconut source)
                        _coconut_match_check_3 = None  #335 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_50, Perhaps, 'Perhaps', 2, ())  #335 (line in Coconut source)
            if _coconut_match_check_3:  #335 (line in Coconut source)
                kind = _coconut_match_set_name_kind  #335 (line in Coconut source)
                wraps = _coconut_match_set_name_wraps  #335 (line in Coconut source)
                v = _coconut_match_set_name_v  #335 (line in Coconut source)

                if wraps:  #336 (line in Coconut source)
                    return _coconut_tail_call_of(Just)(_value_from(kind, v))  #336 (line in Coconut source)
                return _coconut_tail_call_of(_value_from)(kind, v)  #336 (line in Coconut source)

        if not _coconut_match_check_3:  #338 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #338 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("v" in _coconut_match_kwargs)):  #338 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[0]  #338 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("v")  #338 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_53, Many if TYPE_CHECKING or _coconut_type(Many) is _coconut_type else _coconut_checkable(Many)):  #338 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_fields(_coconut_match_temp_53, Many, 'Many', 3)  # type: _coconut_matched_fields  #338 (line in Coconut source)
                    if _coconut_match_temp_46 is not None:  #338 (line in Coconut source)
                        _coconut_match_set_name_kind = _coconut_match_temp_46[0]  #338 (line in Coconut source)
                        _coconut_match_set_name_back = _coconut_match_temp_46[2]  #338 (line in Coconut source)
                        if (_coconut.isinstance)(_coconut_match_temp_54, list):  #338 (line in Coconut source)
                            _coconut_match_set_name_v = _coconut_match_temp_54  #338 (line in Coconut source)
                            if not _coconut_match_kwargs:  #338 (line in Coconut source)
                                _coconut_match_check_3 = True  #338 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_46 is None:  #338 (line in Coconut source)
                        _coconut_match_check_3 = None  #338 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_53, Many, 'Many', 3, ())  #338 (line in Coconut source)
            if _coconut_match_check_3:  #338 (line in Coconut source)
                kind = _coconut_match_set_name_kind  #338 (line in Coconut source)
                back = _coconut_match_set_name_back  #338 (line in Coconut source)
                v = _coconut_match_set_name_v  #338 (line in Coconut source)

                return _coconut_tail_call_of(back)([  #338 (line in Coconut source)
                    _within(f"[{i}]", _coconut_partial(_value_from, kind, x)) for i, x in enumerate(v)])  #339 (line in Coconut source)

        if not _coconut_match_check_3:  #341 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #341 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("v" in _coconut_match_kwargs)):  #341 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[0]  #341 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("v")  #341 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_55, Table if TYPE_CHECKING or _coconut_type(Table) is _coconut_type else _coconut_checkable(Table)):  #341 (line in Coconut source)
                    _coconut_match_temp_57 = _coconut_match_fields(_coconut_match_temp_55, Table, 'Table', 2)  # type: _coconut_matched_fields  #341 (line in Coconut source)
                    if _coconut_match_temp_57 is not None:  #341 (line in Coconut source)
                        _coconut_match_set_name_key = _coconut_match_temp_57[0]  #341 (line in Coconut source)
                        _coconut_match_set_name_kind = _coconut_match_temp_57[1]  #341 (line in Coconut source)
                        if (_coconut.isinstance)(_coconut_match_temp_56, dict):  #341 (line in Coconut source)
                            _coconut_match_set_name_v = _coconut_match_temp_56  #341 (line in Coconut source)
                            if not _coconut_match_kwargs:  #341 (line in Coconut source)
                                _coconut_match_check_3 = True  #341 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_57 is None:  #341 (line in Coconut source)
                        _coconut_match_check_3 = None  #341 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_55, Table, 'Table', 2, ())  #341 (line in Coconut source)
            if _coconut_match_check_3:  #341 (line in Coconut source)
                key = _coconut_match_set_name_key  #341 (line in Coconut source)
                kind = _coconut_match_set_name_kind  #341 (line in Coconut source)
                v = _coconut_match_set_name_v  #341 (line in Coconut source)

                return _coconut_tail_call_of(frozendict)({  #341 (line in Coconut source)
                    _key_from(key, k): _within(f"[{k!r}]", _coconut_partial(_value_from, kind, x))  #342 (line in Coconut source)
                    for k, x in v.items()})  #343 (line in Coconut source)

        if not _coconut_match_check_3:  #345 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #345 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("v" in _coconut_match_kwargs)):  #345 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[0]  #345 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("v")  #345 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_match_temp_46 is _coconut_match_temp_58 or _coconut.isinstance(_coconut_match_temp_58, Many if TYPE_CHECKING or _coconut_type(Many) is _coconut_type else _coconut_checkable(Many))):  #345 (line in Coconut source)
                    _coconut_match_temp_60 = _coconut_match_fields(_coconut_match_temp_58, Many, 'Many', 3) if TYPE_CHECKING or _coconut_match_temp_46 is not _coconut_match_temp_58 else _coconut_match_temp_58  # type: _coconut_matched_fields  #345 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_59  #345 (line in Coconut source)
                    if _coconut_match_temp_60 is not None:  #345 (line in Coconut source)
                        if not _coconut_match_kwargs:  #345 (line in Coconut source)
                            _coconut_match_check_3 = True  #345 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_60 is None:  #345 (line in Coconut source)
                        _coconut_match_check_3 = None  #345 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_58, Many, 'Many', 3, ())  #345 (line in Coconut source)
            if _coconut_match_check_3:  #345 (line in Coconut source)
                v = _coconut_match_set_name_v  #345 (line in Coconut source)

                return _coconut_tail_call_of(_wrong)("an array", v)  #345 (line in Coconut source)

        if not _coconut_match_check_3:  #346 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #346 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("v" in _coconut_match_kwargs)):  #346 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("v")  #346 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_61  #346 (line in Coconut source)
                if not _coconut_match_kwargs:  #346 (line in Coconut source)
                    _coconut_match_check_3 = True  #346 (line in Coconut source)
            if _coconut_match_check_3:  #346 (line in Coconut source)
                v = _coconut_match_set_name_v  #346 (line in Coconut source)

                return _coconut_tail_call_of(_wrong)("an object", v)  #346 (line in Coconut source)



        if not _coconut_match_check_3:  #332 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _shape_from', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_2)  #332 (line in Coconut source)




@_coconut_tco  #349 (line in Coconut source)
def _option_from(  #349 (line in Coconut source)
    options: T.Tuple[(_coconut.typing.Tuple[T.Any, Spec]), ...],  #350 (line in Coconut source)
    wraps: bool,  #351 (line in Coconut source)
    fields: T.Dict[str, T.Any]  #352 (line in Coconut source)
    ) -> T.Any:  #353 (line in Coconut source)
    there = [  #354 (line in Coconut source)
        con(_within(spec.name, _coconut_partial(_value_from, T.cast(T.Any, spec.shape).kind, v)))  #355 (line in Coconut source)
        for con, spec in options  #356 (line in Coconut source)
        for v in [_find(spec, fields),]  #357 (line in Coconut source)
        if v is not None]  #358 (line in Coconut source)
    if not there:  #360 (line in Coconut source)
        return nothing if wraps else None  #361 (line in Coconut source)
    if wraps:  #362 (line in Coconut source)
        return _coconut_tail_call_of(Just)(there[0])  #362 (line in Coconut source)
    return there[0]  #362 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_option_from)  #349 (line in Coconut source)


if TYPE_CHECKING:  #365 (line in Coconut source)
    @_coconut_tco  #365 (line in Coconut source)
    def _key_from(kind: Kind, key: str) -> T.Any:  #365 (line in Coconut source)

        _coconut_case_fields_16 = _coconut_match_fields(None, Scalar, 'Scalar', 2)  # type: _coconut_matched_fields  #367 (line in Coconut source)
        _coconut_case_fields_17 = _coconut_match_fields(None, Bool, 'Bool', 0)  # type: _coconut_matched_fields  #367 (line in Coconut source)
        _coconut_case_fields_18 = _coconut_match_fields(None, Scalar, 'Scalar', 2)  # type: _coconut_matched_fields  #368 (line in Coconut source)
        _coconut_case_fields_19 = _coconut_match_fields(None, Bool, 'Bool', 0)  # type: _coconut_matched_fields  #368 (line in Coconut source)
        _coconut_case_fields_20 = _coconut_match_fields(None, Scalar, 'Scalar', 2)  # type: _coconut_matched_fields  #369 (line in Coconut source)
        _coconut_case_fields_21 = _coconut_match_fields(None, Bool, 'Bool', 0)  # type: _coconut_matched_fields  #369 (line in Coconut source)
        _coconut_case_instance_7 = _coconut.instance_of(Bool, _coconut.typing.cast(Bool, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #367 (line in Coconut source)
        if _coconut.isinstance(kind, Scalar) and key == "true" and _coconut.bool():  #367 (line in Coconut source)
            _coconut_case_item_4 = _coconut.data_fields_tuple(_coconut.fields_of(Scalar)(kind))[0]  #367 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_4, _coconut_case_instance_7)  #367 (line in Coconut source)
            return True  #367 (line in Coconut source)
        _coconut_case_instance_8 = _coconut.instance_of(Bool, _coconut.typing.cast(Bool, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #368 (line in Coconut source)
        if _coconut.isinstance(kind, Scalar) and key == "false" and _coconut.bool():  #368 (line in Coconut source)
            _coconut_case_item_5 = _coconut.data_fields_tuple(_coconut.fields_of(Scalar)(kind))[0]  #368 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_5, _coconut_case_instance_8)  #368 (line in Coconut source)
            return False  #368 (line in Coconut source)
        _coconut_case_instance_9 = _coconut.instance_of(Bool, _coconut.typing.cast(Bool, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #369 (line in Coconut source)
        if _coconut.isinstance(kind, Scalar) and _coconut.bool():  #369 (line in Coconut source)
            _coconut_case_item_6 = _coconut.data_fields_tuple(_coconut.fields_of(Scalar)(kind))[0]  #369 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_6, _coconut_case_instance_9)  #369 (line in Coconut source)
            return _wrong("true or false", key)  #369 (line in Coconut source)
        _coconut_case_kind_4 = _coconut_sentinel  #370 (line in Coconut source)
        return _value_from(_coconut_case_kind_4, key)  #370 (line in Coconut source)


else:  #365 (line in Coconut source)
    @_coconut_tco  #365 (line in Coconut source)
    @_coconut_match_params('0 kind, key', {"kind": 'Kind', "key": 'str', "return": 'T.Any'})  #365 (line in Coconut source)
    def _key_from(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #365 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #365 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #365 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #365 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #365 (line in Coconut source)
        if not TYPE_CHECKING:  #365 (line in Coconut source)
            _coconut_match_temp_62 = _coconut_match_temp_63 = _coconut_sentinel  #365 (line in Coconut source)
        if not _coconut_match_check_4:  #367 (line in Coconut source)
            if _coconut_match_args_len == 2:  #367 (line in Coconut source)
                if _coconut_match_args[1] == "true":  #367 (line in Coconut source)
                    _coconut_match_temp_64 = _coconut_match_args[0]  #367 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_64, Scalar if TYPE_CHECKING or _coconut_type(Scalar) is _coconut_type else _coconut_checkable(Scalar)):  #367 (line in Coconut source)
                        _coconut_match_temp_62 = _coconut_match_fields(_coconut_match_temp_64, Scalar, 'Scalar', 2)  # type: _coconut_matched_fields  #367 (line in Coconut source)
                        if _coconut_match_temp_62 is not None:  #367 (line in Coconut source)
                            _coconut_match_temp_65 = _coconut_match_temp_62[0]  #367 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_65, Bool if TYPE_CHECKING or _coconut_type(Bool) is _coconut_type else _coconut_checkable(Bool)):  #367 (line in Coconut source)
                                _coconut_match_temp_63 = _coconut_match_fields(_coconut_match_temp_65, Bool, 'Bool', 0)  # type: _coconut_matched_fields  #367 (line in Coconut source)
                                if _coconut_match_temp_63 is not None:  #367 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #367 (line in Coconut source)
                                        _coconut_match_check_4 = True  #367 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_63 is None:  #367 (line in Coconut source)
                                    _coconut_match_check_4 = None  #367 (line in Coconut source)
                                    _coconut_match_left_out_3 = (_coconut_match_temp_65, Bool, 'Bool', 0, ())  #367 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_62 is None:  #367 (line in Coconut source)
                            _coconut_match_check_4 = None  #367 (line in Coconut source)
                            _coconut_match_left_out_3 = (_coconut_match_temp_64, Scalar, 'Scalar', 2, ())  #367 (line in Coconut source)
            if _coconut_match_check_4:  #367 (line in Coconut source)

                return True  #367 (line in Coconut source)

        if not _coconut_match_check_4:  #368 (line in Coconut source)
            if _coconut_match_args_len == 2:  #368 (line in Coconut source)
                if _coconut_match_args[1] == "false":  #368 (line in Coconut source)
                    _coconut_match_temp_66 = _coconut_match_args[0]  #368 (line in Coconut source)
                    if (not TYPE_CHECKING and _coconut_match_temp_62 is _coconut_match_temp_66 or _coconut.isinstance(_coconut_match_temp_66, Scalar if TYPE_CHECKING or _coconut_type(Scalar) is _coconut_type else _coconut_checkable(Scalar))):  #368 (line in Coconut source)
                        _coconut_match_temp_67 = _coconut_match_fields(_coconut_match_temp_66, Scalar, 'Scalar', 2) if TYPE_CHECKING or _coconut_match_temp_62 is not _coconut_match_temp_66 else _coconut_match_temp_66  # type: _coconut_matched_fields  #368 (line in Coconut source)
                        if _coconut_match_temp_67 is not None:  #368 (line in Coconut source)
                            _coconut_match_temp_68 = _coconut_match_temp_67[0]  #368 (line in Coconut source)
                            if (not TYPE_CHECKING and _coconut_match_temp_63 is _coconut_match_temp_68 or _coconut.isinstance(_coconut_match_temp_68, Bool if TYPE_CHECKING or _coconut_type(Bool) is _coconut_type else _coconut_checkable(Bool))):  #368 (line in Coconut source)
                                _coconut_match_temp_69 = _coconut_match_fields(_coconut_match_temp_68, Bool, 'Bool', 0) if TYPE_CHECKING or _coconut_match_temp_63 is not _coconut_match_temp_68 else _coconut_match_temp_68  # type: _coconut_matched_fields  #368 (line in Coconut source)
                                if _coconut_match_temp_69 is not None:  #368 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #368 (line in Coconut source)
                                        _coconut_match_check_4 = True  #368 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_69 is None:  #368 (line in Coconut source)
                                    _coconut_match_check_4 = None  #368 (line in Coconut source)
                                    _coconut_match_left_out_3 = (_coconut_match_temp_68, Bool, 'Bool', 0, ())  #368 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_67 is None:  #368 (line in Coconut source)
                            _coconut_match_check_4 = None  #368 (line in Coconut source)
                            _coconut_match_left_out_3 = (_coconut_match_temp_66, Scalar, 'Scalar', 2, ())  #368 (line in Coconut source)
            if _coconut_match_check_4:  #368 (line in Coconut source)

                return False  #368 (line in Coconut source)

        if not _coconut_match_check_4:  #369 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #369 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("key" in _coconut_match_kwargs)):  #369 (line in Coconut source)
                _coconut_match_temp_70 = _coconut_match_args[0]  #369 (line in Coconut source)
                _coconut_match_temp_71 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("key")  #369 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_match_temp_62 is _coconut_match_temp_70 or _coconut.isinstance(_coconut_match_temp_70, Scalar if TYPE_CHECKING or _coconut_type(Scalar) is _coconut_type else _coconut_checkable(Scalar))):  #369 (line in Coconut source)
                    _coconut_match_temp_72 = _coconut_match_fields(_coconut_match_temp_70, Scalar, 'Scalar', 2) if TYPE_CHECKING or _coconut_match_temp_62 is not _coconut_match_temp_70 else _coconut_match_temp_70  # type: _coconut_matched_fields  #369 (line in Coconut source)
                    _coconut_match_set_name_key = _coconut_match_temp_71  #369 (line in Coconut source)
                    if _coconut_match_temp_72 is not None:  #369 (line in Coconut source)
                        _coconut_match_temp_73 = _coconut_match_temp_72[0]  #369 (line in Coconut source)
                        if (not TYPE_CHECKING and _coconut_match_temp_63 is _coconut_match_temp_73 or _coconut.isinstance(_coconut_match_temp_73, Bool if TYPE_CHECKING or _coconut_type(Bool) is _coconut_type else _coconut_checkable(Bool))):  #369 (line in Coconut source)
                            _coconut_match_temp_74 = _coconut_match_fields(_coconut_match_temp_73, Bool, 'Bool', 0) if TYPE_CHECKING or _coconut_match_temp_63 is not _coconut_match_temp_73 else _coconut_match_temp_73  # type: _coconut_matched_fields  #369 (line in Coconut source)
                            if _coconut_match_temp_74 is not None:  #369 (line in Coconut source)
                                if not _coconut_match_kwargs:  #369 (line in Coconut source)
                                    _coconut_match_check_4 = True  #369 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_74 is None:  #369 (line in Coconut source)
                                _coconut_match_check_4 = None  #369 (line in Coconut source)
                                _coconut_match_left_out_3 = (_coconut_match_temp_73, Bool, 'Bool', 0, ())  #369 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_72 is None:  #369 (line in Coconut source)
                        _coconut_match_check_4 = None  #369 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_70, Scalar, 'Scalar', 2, ())  #369 (line in Coconut source)
            if _coconut_match_check_4:  #369 (line in Coconut source)
                key = _coconut_match_set_name_key  #369 (line in Coconut source)

                return _coconut_tail_call_of(_wrong)("true or false", key)  #369 (line in Coconut source)

        if not _coconut_match_check_4:  #370 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #370 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("kind" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("key" in _coconut_match_kwargs)):  #370 (line in Coconut source)
                _coconut_match_temp_75 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("kind")  #370 (line in Coconut source)
                _coconut_match_temp_76 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("key")  #370 (line in Coconut source)
                _coconut_match_set_name_kind = _coconut_match_temp_75  #370 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_76  #370 (line in Coconut source)
                if not _coconut_match_kwargs:  #370 (line in Coconut source)
                    _coconut_match_check_4 = True  #370 (line in Coconut source)
            if _coconut_match_check_4:  #370 (line in Coconut source)
                kind = _coconut_match_set_name_kind  #370 (line in Coconut source)
                key = _coconut_match_set_name_key  #370 (line in Coconut source)

                return _coconut_tail_call_of(_value_from)(kind, key)  #370 (line in Coconut source)



        if not _coconut_match_check_4:  #365 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _key_from', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_4 is None and _coconut_match_left_out_3)  #365 (line in Coconut source)




if TYPE_CHECKING:  #373 (line in Coconut source)
    @_coconut_tco  #373 (line in Coconut source)
    def _value_from(kind: Kind, v: T.Any) -> T.Any:  #373 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #373 (line in Coconut source)
            if _coconut.isinstance(kind, _coconut.unhandled_data_type(Scalar, 2)[0] or Scalar) or _coconut.isinstance(kind, _coconut.unhandled_data_type(EnumKind, 2)[0] or EnumKind) or _coconut.isinstance(kind, _coconut.unhandled_data_type(MessageKind, 1)[0] or MessageKind) or _coconut.isinstance(kind, _coconut.unhandled_data_type(WrapperKind, 1)[0] or WrapperKind) or _coconut.isinstance(kind, _coconut.unhandled_data_type(TimestampKind, 0)[0] or TimestampKind) or _coconut.isinstance(kind, _coconut.unhandled_data_type(DurationKind, 0)[0] or DurationKind):  #373 (line in Coconut source)
                pass  #373 (line in Coconut source)
            else:  #373 (line in Coconut source)
                _coconut.match_must_be_total(kind)  #373 (line in Coconut source)
        _coconut_case_fields_22 = _coconut_match_fields(None, Scalar, 'Scalar', 2)  # type: _coconut_matched_fields  #375 (line in Coconut source)
        _coconut_case_fields_23 = _coconut_match_fields(None, EnumKind, 'EnumKind', 2)  # type: _coconut_matched_fields  #378 (line in Coconut source)
        _coconut_case_fields_24 = _coconut_match_fields(None, MessageKind, 'MessageKind', 1)  # type: _coconut_matched_fields  #379 (line in Coconut source)
        _coconut_case_fields_25 = _coconut_match_fields(None, WrapperKind, 'WrapperKind', 1)  # type: _coconut_matched_fields  #380 (line in Coconut source)
        _coconut_case_fields_26 = _coconut_match_fields(None, TimestampKind, 'TimestampKind', 0)  # type: _coconut_matched_fields  #381 (line in Coconut source)
        _coconut_case_fields_27 = _coconut_match_fields(None, DurationKind, 'DurationKind', 0)  # type: _coconut_matched_fields  #382 (line in Coconut source)
        if _coconut.isinstance(kind, Scalar):  #375 (line in Coconut source)
            prim = _coconut.data_fields_tuple(_coconut.fields_of(Scalar)(kind))[0]  #375 (line in Coconut source)
            cls = _coconut.data_fields_tuple(_coconut.fields_of(Scalar)(kind))[1]  #375 (line in Coconut source)
            _coconut_where_x_0 = _scalar_from(prim, v)  #377 (line in Coconut source)
            return cls(_coconut_where_x_0) if (is_a)(cls, FixedInt) else _coconut_where_x_0  #376 (line in Coconut source)

        if _coconut.isinstance(kind, EnumKind):  #378 (line in Coconut source)
            _coconut_case_tp_2 = _coconut.data_fields_tuple(_coconut.fields_of(EnumKind)(kind))[0]  #378 (line in Coconut source)
            is_open = _coconut.data_fields_tuple(_coconut.fields_of(EnumKind)(kind))[1]  #378 (line in Coconut source)
            return _enum_value(_coconut_case_tp_2, is_open, v)  #378 (line in Coconut source)
        if _coconut.isinstance(kind, MessageKind):  #379 (line in Coconut source)
            _coconut_case_tp_3 = _coconut.data_fields_tuple(_coconut.fields_of(MessageKind)(kind))[0]  #379 (line in Coconut source)
            return _message_from(_coconut_case_tp_3, v)  #379 (line in Coconut source)
        if _coconut.isinstance(kind, WrapperKind):  #380 (line in Coconut source)
            inner = _coconut.data_fields_tuple(_coconut.fields_of(WrapperKind)(kind))[0]  #380 (line in Coconut source)
            return _value_from(inner, v)  #380 (line in Coconut source)
        _coconut_case_instance_10 = _coconut.instance_of(TimestampKind, _coconut.typing.cast(TimestampKind, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #381 (line in Coconut source)
        if _coconut.is_instance(kind, _coconut_case_instance_10):  #381 (line in Coconut source)
            return _moment_from(v)  #381 (line in Coconut source)
        _coconut_case_instance_11 = _coconut.instance_of(DurationKind, _coconut.typing.cast(DurationKind, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #382 (line in Coconut source)
        if _coconut.is_instance(kind, _coconut_case_instance_11):  #382 (line in Coconut source)
            return _duration_from(v)  #382 (line in Coconut source)


        raise _coconut.NotImplementedError  #373 (line in Coconut source)
else:  #373 (line in Coconut source)
    @_coconut_tco  #373 (line in Coconut source)
    @_coconut_match_params('1 kind, v', {"kind": 'Kind', "v": 'T.Any', "return": 'T.Any'})  #373 (line in Coconut source)
    def _value_from(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #373 (line in Coconut source)

        while True:  #373 (line in Coconut source)
            _coconut_match_check_5 = False  # type: _coconut.bool  #373 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #373 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #373 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #373 (line in Coconut source)
            if not _coconut_match_check_5:  #375 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #375 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("v" in _coconut_match_kwargs)):  #375 (line in Coconut source)
                    _coconut_match_temp_77 = _coconut_match_args[0]  #375 (line in Coconut source)
                    _coconut_match_temp_78 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("v")  #375 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_77, Scalar if TYPE_CHECKING or _coconut_type(Scalar) is _coconut_type else _coconut_checkable(Scalar)):  #375 (line in Coconut source)
                        _coconut_match_temp_79 = _coconut_match_fields(_coconut_match_temp_77, Scalar, 'Scalar', 2)  # type: _coconut_matched_fields  #375 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_78  #375 (line in Coconut source)
                        if _coconut_match_temp_79 is not None:  #375 (line in Coconut source)
                            _coconut_match_set_name_prim = _coconut_match_temp_79[0]  #375 (line in Coconut source)
                            _coconut_match_set_name_cls = _coconut_match_temp_79[1]  #375 (line in Coconut source)
                            if not _coconut_match_kwargs:  #375 (line in Coconut source)
                                _coconut_match_check_5 = True  #375 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_79 is None:  #375 (line in Coconut source)
                            _coconut_match_check_5 = None  #375 (line in Coconut source)
                            _coconut_match_left_out_4 = (_coconut_match_temp_77, Scalar, 'Scalar', 2, ())  #375 (line in Coconut source)
                if _coconut_match_check_5:  #375 (line in Coconut source)
                    prim = _coconut_match_set_name_prim  #375 (line in Coconut source)
                    cls = _coconut_match_set_name_cls  #375 (line in Coconut source)
                    v = _coconut_match_set_name_v  #375 (line in Coconut source)

                    _coconut_where_x_0 = _scalar_from(prim, v)  #377 (line in Coconut source)
                    if (is_a)(cls, FixedInt):  #376 (line in Coconut source)
                        return _coconut_tail_call_of(cls)(_coconut_where_x_0)  #376 (line in Coconut source)
                    return _coconut_where_x_0  #376 (line in Coconut source)


            if not _coconut_match_check_5:  #378 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #378 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("v" in _coconut_match_kwargs)):  #378 (line in Coconut source)
                    _coconut_match_temp_80 = _coconut_match_args[0]  #378 (line in Coconut source)
                    _coconut_match_temp_81 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("v")  #378 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_80, EnumKind if TYPE_CHECKING or _coconut_type(EnumKind) is _coconut_type else _coconut_checkable(EnumKind)):  #378 (line in Coconut source)
                        _coconut_match_temp_82 = _coconut_match_fields(_coconut_match_temp_80, EnumKind, 'EnumKind', 2)  # type: _coconut_matched_fields  #378 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_81  #378 (line in Coconut source)
                        if _coconut_match_temp_82 is not None:  #378 (line in Coconut source)
                            _coconut_match_set_name_tp = _coconut_match_temp_82[0]  #378 (line in Coconut source)
                            _coconut_match_set_name_is_open = _coconut_match_temp_82[1]  #378 (line in Coconut source)
                            if not _coconut_match_kwargs:  #378 (line in Coconut source)
                                _coconut_match_check_5 = True  #378 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_82 is None:  #378 (line in Coconut source)
                            _coconut_match_check_5 = None  #378 (line in Coconut source)
                            _coconut_match_left_out_4 = (_coconut_match_temp_80, EnumKind, 'EnumKind', 2, ())  #378 (line in Coconut source)
                if _coconut_match_check_5:  #378 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #378 (line in Coconut source)
                    is_open = _coconut_match_set_name_is_open  #378 (line in Coconut source)
                    v = _coconut_match_set_name_v  #378 (line in Coconut source)

                    return _coconut_tail_call_of(_enum_value)(tp, is_open, v)  #378 (line in Coconut source)

            if not _coconut_match_check_5:  #379 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #379 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("v" in _coconut_match_kwargs)):  #379 (line in Coconut source)
                    _coconut_match_temp_83 = _coconut_match_args[0]  #379 (line in Coconut source)
                    _coconut_match_temp_84 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("v")  #379 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_83, MessageKind if TYPE_CHECKING or _coconut_type(MessageKind) is _coconut_type else _coconut_checkable(MessageKind)):  #379 (line in Coconut source)
                        _coconut_match_temp_85 = _coconut_match_fields(_coconut_match_temp_83, MessageKind, 'MessageKind', 1)  # type: _coconut_matched_fields  #379 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_84  #379 (line in Coconut source)
                        if _coconut_match_temp_85 is not None:  #379 (line in Coconut source)
                            _coconut_match_set_name_tp = _coconut_match_temp_85[0]  #379 (line in Coconut source)
                            if not _coconut_match_kwargs:  #379 (line in Coconut source)
                                _coconut_match_check_5 = True  #379 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_85 is None:  #379 (line in Coconut source)
                            _coconut_match_check_5 = None  #379 (line in Coconut source)
                            _coconut_match_left_out_4 = (_coconut_match_temp_83, MessageKind, 'MessageKind', 1, ())  #379 (line in Coconut source)
                if _coconut_match_check_5:  #379 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #379 (line in Coconut source)
                    v = _coconut_match_set_name_v  #379 (line in Coconut source)

                    return _coconut_tail_call_of(_message_from)(tp, v)  #379 (line in Coconut source)

            if not _coconut_match_check_5:  #380 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #380 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("v" in _coconut_match_kwargs)):  #380 (line in Coconut source)
                    _coconut_match_temp_86 = _coconut_match_args[0]  #380 (line in Coconut source)
                    _coconut_match_temp_87 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("v")  #380 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_86, WrapperKind if TYPE_CHECKING or _coconut_type(WrapperKind) is _coconut_type else _coconut_checkable(WrapperKind)):  #380 (line in Coconut source)
                        _coconut_match_temp_88 = _coconut_match_fields(_coconut_match_temp_86, WrapperKind, 'WrapperKind', 1)  # type: _coconut_matched_fields  #380 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_87  #380 (line in Coconut source)
                        if _coconut_match_temp_88 is not None:  #380 (line in Coconut source)
                            _coconut_match_set_name_inner = _coconut_match_temp_88[0]  #380 (line in Coconut source)
                            if not _coconut_match_kwargs:  #380 (line in Coconut source)
                                _coconut_match_check_5 = True  #380 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_88 is None:  #380 (line in Coconut source)
                            _coconut_match_check_5 = None  #380 (line in Coconut source)
                            _coconut_match_left_out_4 = (_coconut_match_temp_86, WrapperKind, 'WrapperKind', 1, ())  #380 (line in Coconut source)
                if _coconut_match_check_5:  #380 (line in Coconut source)
                    inner = _coconut_match_set_name_inner  #380 (line in Coconut source)
                    v = _coconut_match_set_name_v  #380 (line in Coconut source)

                    try:  #380 (line in Coconut source)
                        _coconut_tre_check_0 = _value_from is _coconut_recursive_func_1  #380 (line in Coconut source)
                    except _coconut.NameError:  #380 (line in Coconut source)
                        _coconut_tre_check_0 = False  #380 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #380 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (inner, v,), {}  #380 (line in Coconut source)
                        continue  #380 (line in Coconut source)
                    else:  #380 (line in Coconut source)
                        return _coconut_tail_call_of(_value_from)(inner, v)  #380 (line in Coconut source)


            if not _coconut_match_check_5:  #381 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #381 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("v" in _coconut_match_kwargs)):  #381 (line in Coconut source)
                    _coconut_match_temp_89 = _coconut_match_args[0]  #381 (line in Coconut source)
                    _coconut_match_temp_90 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("v")  #381 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_89, TimestampKind if TYPE_CHECKING or _coconut_type(TimestampKind) is _coconut_type else _coconut_checkable(TimestampKind)):  #381 (line in Coconut source)
                        _coconut_match_temp_91 = _coconut_match_fields(_coconut_match_temp_89, TimestampKind, 'TimestampKind', 0)  # type: _coconut_matched_fields  #381 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_90  #381 (line in Coconut source)
                        if _coconut_match_temp_91 is not None:  #381 (line in Coconut source)
                            if not _coconut_match_kwargs:  #381 (line in Coconut source)
                                _coconut_match_check_5 = True  #381 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_91 is None:  #381 (line in Coconut source)
                            _coconut_match_check_5 = None  #381 (line in Coconut source)
                            _coconut_match_left_out_4 = (_coconut_match_temp_89, TimestampKind, 'TimestampKind', 0, ())  #381 (line in Coconut source)
                if _coconut_match_check_5:  #381 (line in Coconut source)
                    v = _coconut_match_set_name_v  #381 (line in Coconut source)

                    return _coconut_tail_call_of(_moment_from)(v)  #381 (line in Coconut source)

            if not _coconut_match_check_5:  #382 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #382 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("v" in _coconut_match_kwargs)):  #382 (line in Coconut source)
                    _coconut_match_temp_92 = _coconut_match_args[0]  #382 (line in Coconut source)
                    _coconut_match_temp_93 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("v")  #382 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_92, DurationKind if TYPE_CHECKING or _coconut_type(DurationKind) is _coconut_type else _coconut_checkable(DurationKind)):  #382 (line in Coconut source)
                        _coconut_match_temp_94 = _coconut_match_fields(_coconut_match_temp_92, DurationKind, 'DurationKind', 0)  # type: _coconut_matched_fields  #382 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_93  #382 (line in Coconut source)
                        if _coconut_match_temp_94 is not None:  #382 (line in Coconut source)
                            if not _coconut_match_kwargs:  #382 (line in Coconut source)
                                _coconut_match_check_5 = True  #382 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_94 is None:  #382 (line in Coconut source)
                            _coconut_match_check_5 = None  #382 (line in Coconut source)
                            _coconut_match_left_out_4 = (_coconut_match_temp_92, DurationKind, 'DurationKind', 0, ())  #382 (line in Coconut source)
                if _coconut_match_check_5:  #382 (line in Coconut source)
                    v = _coconut_match_set_name_v  #382 (line in Coconut source)

                    return _coconut_tail_call_of(_duration_from)(v)  #382 (line in Coconut source)



            if not _coconut_match_check_5:  #373 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _value_from', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_5 is None and _coconut_match_left_out_4)  #373 (line in Coconut source)
            return None  #373 (line in Coconut source)

    _coconut_recursive_func_1 = _value_from  #373 (line in Coconut source)



@_coconut_tco  #385 (line in Coconut source)
def _enum_value(tp: T.Any, is_open: bool, v: T.Any) -> T.Any:  #385 (line in Coconut source)
    names = dict(enumerate_(tp))  #386 (line in Coconut source)
    n = names.get(v) if (_coconut.isinstance)(v, str) else _integer(v)  #387 (line in Coconut source)
    if n is None:  #388 (line in Coconut source)
        return _coconut_tail_call_of(_wrong)(f"one of {', '.join(names)}", v)  #389 (line in Coconut source)
    _coconut_case_match_to_2 = enum_from(tp, n)  #390 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #391 (line in Coconut source)
    if TYPE_CHECKING:  #391 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #391 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #391 (line in Coconut source)
        x = _coconut.unmatched  #391 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #391 (line in Coconut source)
        _coconut_match_temp_95 = _coconut_match_fields(_coconut_case_match_to_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #391 (line in Coconut source)
        if _coconut_match_temp_95 is not None:  #391 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_95[0]  #391 (line in Coconut source)
            _coconut_case_match_check_2 = True  #391 (line in Coconut source)
    if _coconut_case_match_check_2:  #391 (line in Coconut source)
        x = _coconut_match_set_name_x  #391 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #391 (line in Coconut source)
        return x  #392 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #393 (line in Coconut source)
        if TYPE_CHECKING:  #393 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #393 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #393 (line in Coconut source)
            _coconut_match_temp_96 = _coconut_match_fields(_coconut_case_match_to_2, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #393 (line in Coconut source)
            if _coconut_match_temp_96 is not None:  #393 (line in Coconut source)
                _coconut_case_match_check_2 = True  #393 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #393 (line in Coconut source)
            if is_open:  #394 (line in Coconut source)
                return n  #394 (line in Coconut source)
            return _coconut_tail_call_of(_wrong)(f"a number of {nameOf(tp)}", v)  #394 (line in Coconut source)


    if _coconut_case_match_check_2 is False:  #390 (line in Coconut source)
        if TYPE_CHECKING:  #390 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #390 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #390 (line in Coconut source)
                _coconut.match_already_handled()  #390 (line in Coconut source)
            else:  #390 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_2)  #390 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_2)  #390 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_enum_value)  #385 (line in Coconut source)


_INFINITE: T.Dict[str, float] = {  #397 (line in Coconut source)
    "NaN": float("nan"), "Infinity": float("inf"), "-Infinity": float("-inf")}  #398 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #397 (line in Coconut source)


if TYPE_CHECKING:  #402 (line in Coconut source)
    @_coconut_tco  #402 (line in Coconut source)
    def _scalar_from(prim: DotProtoPrimType, v: T.Any) -> T.Any:  #402 (line in Coconut source)

        _coconut_case_fields_28 = _coconut_match_fields(None, String, 'String', 0)  # type: _coconut_matched_fields  #404 (line in Coconut source)
        _coconut_case_fields_29 = _coconut_match_fields(None, String, 'String', 0)  # type: _coconut_matched_fields  #405 (line in Coconut source)
        _coconut_case_fields_30 = _coconut_match_fields(None, Bool, 'Bool', 0)  # type: _coconut_matched_fields  #406 (line in Coconut source)
        _coconut_case_fields_31 = _coconut_match_fields(None, Bool, 'Bool', 0)  # type: _coconut_matched_fields  #407 (line in Coconut source)
        _coconut_case_fields_32 = _coconut_match_fields(None, Bytes, 'Bytes', 0)  # type: _coconut_matched_fields  #408 (line in Coconut source)
        _coconut_case_fields_33 = _coconut_match_fields(None, Bytes, 'Bytes', 0)  # type: _coconut_matched_fields  #409 (line in Coconut source)
        _coconut_case_instance_12 = _coconut.instance_of(String, _coconut.typing.cast(String, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #404 (line in Coconut source)
        _coconut_case_item_7 = v  #404 (line in Coconut source)
        if _coconut.is_instance(prim, _coconut_case_instance_12) and _coconut.bool():  #404 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_7, str)  #404 (line in Coconut source)
            _coconut_case_v_4 = _coconut_case_item_7  #404 (line in Coconut source)
            return _coconut_case_v_4  #404 (line in Coconut source)
        _coconut_case_instance_13 = _coconut.instance_of(String, _coconut.typing.cast(String, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #405 (line in Coconut source)
        if _coconut.is_instance(prim, _coconut_case_instance_13):  #405 (line in Coconut source)
            _coconut_case_v_5 = _coconut_sentinel  #405 (line in Coconut source)
            return _wrong("a string", _coconut_case_v_5)  #405 (line in Coconut source)
        _coconut_case_instance_14 = _coconut.instance_of(Bool, _coconut.typing.cast(Bool, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #406 (line in Coconut source)
        _coconut_case_item_8 = v  #406 (line in Coconut source)
        if _coconut.is_instance(prim, _coconut_case_instance_14) and _coconut.bool():  #406 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_8, bool)  #406 (line in Coconut source)
            _coconut_case_v_6 = _coconut_case_item_8  #406 (line in Coconut source)
            return _coconut_case_v_6  #406 (line in Coconut source)
        _coconut_case_instance_15 = _coconut.instance_of(Bool, _coconut.typing.cast(Bool, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #407 (line in Coconut source)
        if _coconut.is_instance(prim, _coconut_case_instance_15):  #407 (line in Coconut source)
            _coconut_case_v_7 = _coconut_sentinel  #407 (line in Coconut source)
            return _wrong("true or false", _coconut_case_v_7)  #407 (line in Coconut source)
        _coconut_case_instance_16 = _coconut.instance_of(Bytes, _coconut.typing.cast(Bytes, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #408 (line in Coconut source)
        _coconut_case_item_9 = v  #408 (line in Coconut source)
        if _coconut.is_instance(prim, _coconut_case_instance_16) and _coconut.bool():  #408 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_9, str)  #408 (line in Coconut source)
            _coconut_case_v_8 = _coconut_case_item_9  #408 (line in Coconut source)
            return _from_base64(_coconut_case_v_8)  #408 (line in Coconut source)
        _coconut_case_instance_17 = _coconut.instance_of(Bytes, _coconut.typing.cast(Bytes, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #409 (line in Coconut source)
        if _coconut.is_instance(prim, _coconut_case_instance_17):  #409 (line in Coconut source)
            _coconut_case_v_9 = _coconut_sentinel  #409 (line in Coconut source)
            return _wrong("a string in base 64", _coconut_case_v_9)  #409 (line in Coconut source)
        _coconut_case_v_10 = _coconut_sentinel  #410 (line in Coconut source)
        if (isinstance)(prim, (Double, Float)):  #410 (line in Coconut source)
            return _float(_coconut_case_v_10)  #410 (line in Coconut source)
        _coconut_case_v_11 = _coconut_sentinel  #411 (line in Coconut source)
        return _in_range(prim, _integer(_coconut_case_v_11))  #411 (line in Coconut source)


else:  #402 (line in Coconut source)
    @_coconut_tco  #402 (line in Coconut source)
    @_coconut_match_params('0 prim, v', {"prim": 'DotProtoPrimType', "v": 'T.Any', "return": 'T.Any'})  #402 (line in Coconut source)
    def _scalar_from(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #402 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #402 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #402 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #402 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #402 (line in Coconut source)
        if not TYPE_CHECKING:  #402 (line in Coconut source)
            _coconut_match_temp_97 = _coconut_match_temp_98 = _coconut_match_temp_99 = _coconut_sentinel  #402 (line in Coconut source)
        if not _coconut_match_check_6:  #404 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #404 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("v" in _coconut_match_kwargs)):  #404 (line in Coconut source)
                _coconut_match_temp_100 = _coconut_match_args[0]  #404 (line in Coconut source)
                _coconut_match_temp_101 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("v")  #404 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_100, String if TYPE_CHECKING or _coconut_type(String) is _coconut_type else _coconut_checkable(String)):  #404 (line in Coconut source)
                    _coconut_match_temp_97 = _coconut_match_fields(_coconut_match_temp_100, String, 'String', 0)  # type: _coconut_matched_fields  #404 (line in Coconut source)
                    if (_coconut_match_temp_97 is not None) and ((_coconut.isinstance)(_coconut_match_temp_101, str)):  #404 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_101  #404 (line in Coconut source)
                        if not _coconut_match_kwargs:  #404 (line in Coconut source)
                            _coconut_match_check_6 = True  #404 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_97 is None:  #404 (line in Coconut source)
                        _coconut_match_check_6 = None  #404 (line in Coconut source)
                        _coconut_match_left_out_5 = (_coconut_match_temp_100, String, 'String', 0, ())  #404 (line in Coconut source)
            if _coconut_match_check_6:  #404 (line in Coconut source)
                v = _coconut_match_set_name_v  #404 (line in Coconut source)

                return v  #404 (line in Coconut source)

        if not _coconut_match_check_6:  #405 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #405 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("v" in _coconut_match_kwargs)):  #405 (line in Coconut source)
                _coconut_match_temp_102 = _coconut_match_args[0]  #405 (line in Coconut source)
                _coconut_match_temp_103 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("v")  #405 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_match_temp_97 is _coconut_match_temp_102 or _coconut.isinstance(_coconut_match_temp_102, String if TYPE_CHECKING or _coconut_type(String) is _coconut_type else _coconut_checkable(String))):  #405 (line in Coconut source)
                    _coconut_match_temp_104 = _coconut_match_fields(_coconut_match_temp_102, String, 'String', 0) if TYPE_CHECKING or _coconut_match_temp_97 is not _coconut_match_temp_102 else _coconut_match_temp_102  # type: _coconut_matched_fields  #405 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_103  #405 (line in Coconut source)
                    if _coconut_match_temp_104 is not None:  #405 (line in Coconut source)
                        if not _coconut_match_kwargs:  #405 (line in Coconut source)
                            _coconut_match_check_6 = True  #405 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_104 is None:  #405 (line in Coconut source)
                        _coconut_match_check_6 = None  #405 (line in Coconut source)
                        _coconut_match_left_out_5 = (_coconut_match_temp_102, String, 'String', 0, ())  #405 (line in Coconut source)
            if _coconut_match_check_6:  #405 (line in Coconut source)
                v = _coconut_match_set_name_v  #405 (line in Coconut source)

                return _coconut_tail_call_of(_wrong)("a string", v)  #405 (line in Coconut source)

        if not _coconut_match_check_6:  #406 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #406 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("v" in _coconut_match_kwargs)):  #406 (line in Coconut source)
                _coconut_match_temp_105 = _coconut_match_args[0]  #406 (line in Coconut source)
                _coconut_match_temp_106 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("v")  #406 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_105, Bool if TYPE_CHECKING or _coconut_type(Bool) is _coconut_type else _coconut_checkable(Bool)):  #406 (line in Coconut source)
                    _coconut_match_temp_98 = _coconut_match_fields(_coconut_match_temp_105, Bool, 'Bool', 0)  # type: _coconut_matched_fields  #406 (line in Coconut source)
                    if (_coconut_match_temp_98 is not None) and ((_coconut.isinstance)(_coconut_match_temp_106, bool)):  #406 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_106  #406 (line in Coconut source)
                        if not _coconut_match_kwargs:  #406 (line in Coconut source)
                            _coconut_match_check_6 = True  #406 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_98 is None:  #406 (line in Coconut source)
                        _coconut_match_check_6 = None  #406 (line in Coconut source)
                        _coconut_match_left_out_5 = (_coconut_match_temp_105, Bool, 'Bool', 0, ())  #406 (line in Coconut source)
            if _coconut_match_check_6:  #406 (line in Coconut source)
                v = _coconut_match_set_name_v  #406 (line in Coconut source)

                return v  #406 (line in Coconut source)

        if not _coconut_match_check_6:  #407 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #407 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("v" in _coconut_match_kwargs)):  #407 (line in Coconut source)
                _coconut_match_temp_107 = _coconut_match_args[0]  #407 (line in Coconut source)
                _coconut_match_temp_108 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("v")  #407 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_match_temp_98 is _coconut_match_temp_107 or _coconut.isinstance(_coconut_match_temp_107, Bool if TYPE_CHECKING or _coconut_type(Bool) is _coconut_type else _coconut_checkable(Bool))):  #407 (line in Coconut source)
                    _coconut_match_temp_109 = _coconut_match_fields(_coconut_match_temp_107, Bool, 'Bool', 0) if TYPE_CHECKING or _coconut_match_temp_98 is not _coconut_match_temp_107 else _coconut_match_temp_107  # type: _coconut_matched_fields  #407 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_108  #407 (line in Coconut source)
                    if _coconut_match_temp_109 is not None:  #407 (line in Coconut source)
                        if not _coconut_match_kwargs:  #407 (line in Coconut source)
                            _coconut_match_check_6 = True  #407 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_109 is None:  #407 (line in Coconut source)
                        _coconut_match_check_6 = None  #407 (line in Coconut source)
                        _coconut_match_left_out_5 = (_coconut_match_temp_107, Bool, 'Bool', 0, ())  #407 (line in Coconut source)
            if _coconut_match_check_6:  #407 (line in Coconut source)
                v = _coconut_match_set_name_v  #407 (line in Coconut source)

                return _coconut_tail_call_of(_wrong)("true or false", v)  #407 (line in Coconut source)

        if not _coconut_match_check_6:  #408 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #408 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("v" in _coconut_match_kwargs)):  #408 (line in Coconut source)
                _coconut_match_temp_110 = _coconut_match_args[0]  #408 (line in Coconut source)
                _coconut_match_temp_111 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("v")  #408 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_110, Bytes if TYPE_CHECKING or _coconut_type(Bytes) is _coconut_type else _coconut_checkable(Bytes)):  #408 (line in Coconut source)
                    _coconut_match_temp_99 = _coconut_match_fields(_coconut_match_temp_110, Bytes, 'Bytes', 0)  # type: _coconut_matched_fields  #408 (line in Coconut source)
                    if (_coconut_match_temp_99 is not None) and ((_coconut.isinstance)(_coconut_match_temp_111, str)):  #408 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_111  #408 (line in Coconut source)
                        if not _coconut_match_kwargs:  #408 (line in Coconut source)
                            _coconut_match_check_6 = True  #408 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_99 is None:  #408 (line in Coconut source)
                        _coconut_match_check_6 = None  #408 (line in Coconut source)
                        _coconut_match_left_out_5 = (_coconut_match_temp_110, Bytes, 'Bytes', 0, ())  #408 (line in Coconut source)
            if _coconut_match_check_6:  #408 (line in Coconut source)
                v = _coconut_match_set_name_v  #408 (line in Coconut source)

                return _coconut_tail_call_of(_from_base64)(v)  #408 (line in Coconut source)

        if not _coconut_match_check_6:  #409 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #409 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("v" in _coconut_match_kwargs)):  #409 (line in Coconut source)
                _coconut_match_temp_112 = _coconut_match_args[0]  #409 (line in Coconut source)
                _coconut_match_temp_113 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("v")  #409 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_match_temp_99 is _coconut_match_temp_112 or _coconut.isinstance(_coconut_match_temp_112, Bytes if TYPE_CHECKING or _coconut_type(Bytes) is _coconut_type else _coconut_checkable(Bytes))):  #409 (line in Coconut source)
                    _coconut_match_temp_114 = _coconut_match_fields(_coconut_match_temp_112, Bytes, 'Bytes', 0) if TYPE_CHECKING or _coconut_match_temp_99 is not _coconut_match_temp_112 else _coconut_match_temp_112  # type: _coconut_matched_fields  #409 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_113  #409 (line in Coconut source)
                    if _coconut_match_temp_114 is not None:  #409 (line in Coconut source)
                        if not _coconut_match_kwargs:  #409 (line in Coconut source)
                            _coconut_match_check_6 = True  #409 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_114 is None:  #409 (line in Coconut source)
                        _coconut_match_check_6 = None  #409 (line in Coconut source)
                        _coconut_match_left_out_5 = (_coconut_match_temp_112, Bytes, 'Bytes', 0, ())  #409 (line in Coconut source)
            if _coconut_match_check_6:  #409 (line in Coconut source)
                v = _coconut_match_set_name_v  #409 (line in Coconut source)

                return _coconut_tail_call_of(_wrong)("a string in base 64", v)  #409 (line in Coconut source)

        if not _coconut_match_check_6:  #410 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #410 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("prim" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("v" in _coconut_match_kwargs)):  #410 (line in Coconut source)
                _coconut_match_temp_115 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("prim")  #410 (line in Coconut source)
                _coconut_match_temp_116 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("v")  #410 (line in Coconut source)
                _coconut_match_set_name_prim = _coconut_match_temp_115  #410 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_116  #410 (line in Coconut source)
                if not _coconut_match_kwargs:  #410 (line in Coconut source)
                    _coconut_match_check_6 = True  #410 (line in Coconut source)
            if _coconut_match_check_6:  #410 (line in Coconut source)
                prim = _coconut_match_set_name_prim  #410 (line in Coconut source)
                v = _coconut_match_set_name_v  #410 (line in Coconut source)
                if (isinstance)(prim, (Double, Float)):  #410 (line in Coconut source)

                    return _coconut_tail_call_of(_float)(v)  #410 (line in Coconut source)
                else:  #410 (line in Coconut source)
                    _coconut_match_check_6 = False  #410 (line in Coconut source)

        if not _coconut_match_check_6:  #411 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #411 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("prim" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("v" in _coconut_match_kwargs)):  #411 (line in Coconut source)
                _coconut_match_temp_117 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("prim")  #411 (line in Coconut source)
                _coconut_match_temp_118 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("v")  #411 (line in Coconut source)
                _coconut_match_set_name_prim = _coconut_match_temp_117  #411 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_118  #411 (line in Coconut source)
                if not _coconut_match_kwargs:  #411 (line in Coconut source)
                    _coconut_match_check_6 = True  #411 (line in Coconut source)
            if _coconut_match_check_6:  #411 (line in Coconut source)
                prim = _coconut_match_set_name_prim  #411 (line in Coconut source)
                v = _coconut_match_set_name_v  #411 (line in Coconut source)

                return _coconut_tail_call_of(_in_range)(prim, _integer(v))  #411 (line in Coconut source)



        if not _coconut_match_check_6:  #402 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _scalar_from', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_6 is None and _coconut_match_left_out_5)  #402 (line in Coconut source)




def _in_range(prim: DotProtoPrimType, n: int) -> int:  #414 (line in Coconut source)
    try:  #415 (line in Coconut source)
        return in_range(*INTEGERS[type(prim)], n)  #416 (line in Coconut source)
    except OverflowError as problem:  #417 (line in Coconut source)
        raise ValueError(str(problem)) from None  #418 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_range)  #414 (line in Coconut source)


@_coconut_tco  #421 (line in Coconut source)
def _from_base64(s: str) -> bytes:  #421 (line in Coconut source)
    """(Both alphabets are fine, and nothing has to be at the end.)"""  #422 (line in Coconut source)
    plain = s.rstrip("=").replace("-", "+").replace("_", "/")  #423 (line in Coconut source)
    try:  #424 (line in Coconut source)
        return _b64decode(plain + "=" * (-len(plain) % 4), validate=True)  #425 (line in Coconut source)
    except _binascii.Error:  #426 (line in Coconut source)
        return _coconut_tail_call_of(_wrong)("a string in base 64", s)  #427 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_base64)  #421 (line in Coconut source)


@_coconut_tco  #430 (line in Coconut source)
def _float(v: T.Any) -> float:  #430 (line in Coconut source)
    if (_coconut.isinstance)(v, bool) or not (_coconut.isinstance)(v, (int, float, str)):  #431 (line in Coconut source)
        return _coconut_tail_call_of(_wrong)("a number", v)  #432 (line in Coconut source)
    if v in _INFINITE:  #433 (line in Coconut source)
        return _INFINITE[T.cast(str, v)]  #434 (line in Coconut source)
    if (_coconut.isinstance)(v, str) and not _re.fullmatch(r"-?[0-9.]+([eE][-+]?[0-9]+)?", v):  #435 (line in Coconut source)
        return _coconut_tail_call_of(_wrong)("a number", v)  #436 (line in Coconut source)
    return float(v)  #437 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_float)  #430 (line in Coconut source)


@_coconut_tco  #440 (line in Coconut source)
def _integer(v: T.Any) -> int:  #440 (line in Coconut source)
    """An integer, which can be in a string, and can have a point with only zeros after it."""  #441 (line in Coconut source)
    if (_coconut.isinstance)(v, str) and _re.fullmatch("-?[0-9]+", v):  #442 (line in Coconut source)
        return int(v)  #443 (line in Coconut source)
    x = _float(v)  #444 (line in Coconut source)
    if _isfinite(x) and x == int(x):  #445 (line in Coconut source)
        return int(x)  #445 (line in Coconut source)
    return _coconut_tail_call_of(_wrong)("an integer", v)  #445 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_integer)  #440 (line in Coconut source)


_MOMENT = _re.compile(  #448 (line in Coconut source)
    r"(\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d)(?:\.(\d{1,9}))?(Z|[+-]\d\d:\d\d)", _re.ASCII)  #449 (line in Coconut source)


@_coconut_tco  #453 (line in Coconut source)
def _moment_from(v: T.Any) -> UTCTime:  #453 (line in Coconut source)
    found = _MOMENT.fullmatch(v) if (_coconut.isinstance)(v, str) else None  #454 (line in Coconut source)
    if found is None:  #455 (line in Coconut source)
        return _coconut_tail_call_of(_wrong)("a moment such as 2024-02-29T12:30:00.5Z", v)  #456 (line in Coconut source)
    when, fraction, zone = found.groups()  #457 (line in Coconut source)
    passed = _datetime.fromisoformat(when + ("+00:00" if zone == "Z" else zone)) - _EPOCH  #458 (line in Coconut source)
    seconds = passed.days * 86400 + passed.seconds  #459 (line in Coconut source)
    return _coconut_tail_call_of(posixSecondsToUTCTime)(  #460 (line in Coconut source)
        NominalDiffTime((seconds * _SECOND + _nanos(fraction)) * 1000))  #461 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_moment_from)  #453 (line in Coconut source)


def _nanos(fraction: _coconut.typing.Optional[str]) -> int:  #465 (line in Coconut source)
    return int((("" if fraction is None else fraction)).ljust(9, "0"))  #465 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_nanos)  #465 (line in Coconut source)


@_coconut_tco  #468 (line in Coconut source)
def _duration_from(v: T.Any) -> NominalDiffTime:  #468 (line in Coconut source)
    found = (  #469 (line in Coconut source)
        _re.fullmatch(r"(-?)([0-9]+)(?:\.([0-9]{1,9}))?s", v)  #470 (line in Coconut source)
        if (_coconut.isinstance)(v, str)  #471 (line in Coconut source)
        else None)  #472 (line in Coconut source)
    if found is None:  #474 (line in Coconut source)
        return _coconut_tail_call_of(_wrong)("a duration such as 1.5s", v)  #475 (line in Coconut source)
    sign, seconds, fraction = found.groups()  #476 (line in Coconut source)
    nanos = int(seconds) * _SECOND + _nanos(fraction)  #477 (line in Coconut source)
    return _coconut_tail_call_of(NominalDiffTime)((-nanos if sign else nanos) * 1000)  #478 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_duration_from)  #468 (line in Coconut source)


__all__ = [  #481 (line in Coconut source)
    "ToJSONPB",  #482 (line in Coconut source)
    "FromJSONPB",  #483 (line in Coconut source)
    "Options",  #484 (line in Coconut source)
    "defaultOptions",  #485 (line in Coconut source)
    "jsonPBOptions",  #486 (line in Coconut source)
    "toJSONPB",  #487 (line in Coconut source)
    "toAesonValue",  #488 (line in Coconut source)
    "encode",  #489 (line in Coconut source)
    "parseJSONPB",  #490 (line in Coconut source)
    "eitherDecode",  #491 (line in Coconut source)
    "jsonName"]  #492 (line in Coconut source)
