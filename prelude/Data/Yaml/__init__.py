#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xec54eab0

# Compiled with Coconut version 3.4.0-post_dev113
# This file was compiled from ../../../prelude-source/Data/Yaml/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

r"""
Data.Yaml (the yaml package): reading and writing YAML, through the same
conversions as Data.Aeson's, so whatever has one for JSON has one for YAML:

    import prelude.Data.Yaml as Y

    data Server(host: str, port: int)
    data Config(name: str, servers: T.List[Server])

    Y.decodeThrow(Config, '''
    name: example
    servers:
      - host: localhost
        port: 8080
      - {host: example.com, port: 80}
    ''')

    Y.encode(Config("example", [Server("localhost", 8080)]))
    # b'name: example\nservers:\n- host: localhost\n  port: 8080\n'

The functions that decode take the type first: Y.Value for anything, which has
the Value constructors to match on. The ones that end in Throw work in any
MonadThrow, and the ones that end in Either_ (decodeEither' in Haskell) and
FileEither return an Either with a ParseException, whose str says what's wrong
and where. A document's anchors and aliases are resolved, and <<: *other puts
in the fields of another mapping.

Data.Yaml.Config merges files with each other and with environment variables,
Data.Yaml.Include lets files include others, Data.Yaml.Pretty sorts keys, and
Data.Yaml.Builder and Text.Libyaml control everything else.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev113', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



if TYPE_CHECKING:  #33 (line in Coconut source)
    import typing as T  #33 (line in Coconut source)
else:  #33 (line in Coconut source)
    try:  #33 (line in Coconut source)
        T = _coconut.typing  #33 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #33 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #33 (line in Coconut source)

from prelude.base.classes import pure  #35 (line in Coconut source)
from prelude.base.io import IO  #36 (line in Coconut source)
from prelude.base.types import Either  #37 (line in Coconut source)
from prelude.base.types import Just  #37 (line in Coconut source)
from prelude.base.types import Left  #37 (line in Coconut source)
from prelude.base.types import Maybe  #37 (line in Coconut source)
from prelude.base.types import Right  #37 (line in Coconut source)
from prelude.base.types import Unit  #37 (line in Coconut source)
from prelude.base.types import nothing  #37 (line in Coconut source)
from prelude.Control.Exception import throwIO  #38 (line in Coconut source)
from prelude.Control.Monad.Catch import throwM  #39 (line in Coconut source)
from prelude.Data.Aeson import Array  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Data.Aeson import Bool  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Data.Aeson import Null  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Data.Aeson import Number  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Data.Aeson import Object  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Data.Aeson import String  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Data.Aeson import Value  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Data.Aeson import fromJSON  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Data.Aeson import object  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Data.Aeson import pair  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Data.Aeson import parseEither  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Data.Aeson import parseJSON  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Data.Aeson import parseMaybe  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Data.Aeson import toJSON  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Data.Aeson import withArray  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Data.Aeson import withBool  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Data.Aeson import withObject  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Data.Aeson import withScientific  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Data.Aeson import withText  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Data.Aeson import field  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Data.Aeson import fieldMaybe  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Data.Aeson import _coconut_op_U2e_U21_U3d  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Data.Yaml.Internal import AesonException  # NOQA (re-exported)  #64 (line in Coconut source)
from prelude.Data.Yaml.Internal import CyclicIncludes  # NOQA (re-exported)  #64 (line in Coconut source)
from prelude.Data.Yaml.Internal import DuplicateKey  # NOQA (re-exported)  #64 (line in Coconut source)
from prelude.Data.Yaml.Internal import InvalidYaml  # NOQA (re-exported)  #64 (line in Coconut source)
from prelude.Data.Yaml.Internal import LoadSettingsException  # NOQA (re-exported)  #64 (line in Coconut source)
from prelude.Data.Yaml.Internal import MultipleDocuments  # NOQA (re-exported)  #64 (line in Coconut source)
from prelude.Data.Yaml.Internal import NonScalarKey  # NOQA (re-exported)  #64 (line in Coconut source)
from prelude.Data.Yaml.Internal import NonStringKey  # NOQA (re-exported)  #64 (line in Coconut source)
from prelude.Data.Yaml.Internal import NonStringKeyAlias  # NOQA (re-exported)  #64 (line in Coconut source)
from prelude.Data.Yaml.Internal import OtherParseException  # NOQA (re-exported)  #64 (line in Coconut source)
from prelude.Data.Yaml.Internal import ParseException  # NOQA (re-exported)  #64 (line in Coconut source)
from prelude.Data.Yaml.Internal import StringStyle  # NOQA (re-exported)  #64 (line in Coconut source)
from prelude.Data.Yaml.Internal import UnexpectedEvent  # NOQA (re-exported)  #64 (line in Coconut source)
from prelude.Data.Yaml.Internal import UnknownAlias  # NOQA (re-exported)  #64 (line in Coconut source)
from prelude.Data.Yaml.Internal import Warning  # NOQA (re-exported)  #64 (line in Coconut source)
from prelude.Data.Yaml.Internal import decodeAllHelper_  # NOQA (re-exported)  #64 (line in Coconut source)
from prelude.Data.Yaml.Internal import decodeHelper  # NOQA (re-exported)  #64 (line in Coconut source)
from prelude.Data.Yaml.Internal import decodeHelper_  # NOQA (re-exported)  #64 (line in Coconut source)
from prelude.Data.Yaml.Internal import defaultStringStyle  # NOQA (re-exported)  #64 (line in Coconut source)
from prelude.Data.Yaml.Internal import isSpecialString  # NOQA (re-exported)  #64 (line in Coconut source)
from prelude.Data.Yaml.Internal import objToStream  # NOQA (re-exported)  #64 (line in Coconut source)
from prelude.Data.Yaml.Internal import prettyPrintParseException  # NOQA (re-exported)  #64 (line in Coconut source)
from prelude.Data.Yaml.Internal import _Result  # NOQA (re-exported)  #64 (line in Coconut source)
from prelude.Data.Yaml.Internal import _decode_all  # NOQA (re-exported)  #64 (line in Coconut source)
from prelude.Data.Yaml.Internal import _decode_one  # NOQA (re-exported)  #64 (line in Coconut source)
from prelude.Data.Yaml.Internal import _flattened  # NOQA (re-exported)  #64 (line in Coconut source)
from prelude.Text.Libyaml import FormatOptions  # NOQA (re-exported)  #92 (line in Coconut source)
from prelude.Text.Libyaml import YamlException  # NOQA (re-exported)  #92 (line in Coconut source)
from prelude.Text.Libyaml import YamlMark  # NOQA (re-exported)  #92 (line in Coconut source)
from prelude.Text.Libyaml import YamlParseException  # NOQA (re-exported)  #92 (line in Coconut source)
from prelude.Text.Libyaml import defaultFormatOptions  # NOQA (re-exported)  #92 (line in Coconut source)
from prelude.Text.Libyaml import setWidth  # NOQA (re-exported)  #92 (line in Coconut source)
from prelude.Text.Libyaml import _events  # NOQA (re-exported)  #92 (line in Coconut source)
from prelude.Text.Libyaml import _write_file  # NOQA (re-exported)  #92 (line in Coconut source)
from prelude.Text.Libyaml import decodeFile as _file_events  #102 (line in Coconut source)
from prelude.Text.Libyaml.Emitter import emit  #103 (line in Coconut source)
from prelude.typevars import TypeForm  #104 (line in Coconut source)


@_coconut_tco  #107 (line in Coconut source)
def array(values: _coconut.typing.Sequence[Value]) -> Value:  #107 (line in Coconut source)
    """
    array :: [Value] -> Value
    """  #110 (line in Coconut source)
    return _coconut_tail_call_of(Array)(tuple(values))  #111 (line in Coconut source)


# Encoding:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(array)  #107 (line in Coconut source)


class EncodeOptions(_coconut.NamedTuple("EncodeOptions", [("encodeOptionsStringStyle", 'StringStyle'), ("encodeOptionsFormat", 'FormatOptions')])):  #117 (line in Coconut source)
    """
    data EncodeOptions
    -- how to write a value: make them from defaultEncodeOptions with setStringStyle and setFormat
    """  #124 (line in Coconut source)


    #: defaultEncodeOptions :: EncodeOptions
    __slots__ = ()  #117 (line in Coconut source)
    _coconut_is_data = True  #117 (line in Coconut source)
    __match_args__ = ('encodeOptionsStringStyle', 'encodeOptionsFormat')  #117 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #117 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #117 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #117 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #117 (line in Coconut source)
    def __eq__(self, other):  #117 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #117 (line in Coconut source)
    def __hash__(self):  #117 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #117 (line in Coconut source)
    if not TYPE_CHECKING:  #117 (line in Coconut source)
        encodeOptionsStringStyle: StringStyle  #117 (line in Coconut source)
        encodeOptionsFormat: FormatOptions  #117 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #117 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #117 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #117 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #117 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #117 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (encodeOptionsStringStyle, encodeOptionsFormat,) = _coconut.data_field_getters(2)  #117 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #117 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('encodeOptionsStringStyle', 'encodeOptionsFormat'))  #117 (line in Coconut source)

defaultEncodeOptions: EncodeOptions = EncodeOptions(  #128 (line in Coconut source)
    defaultStringStyle, defaultFormatOptions)  #129 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #128 (line in Coconut source)


@_coconut_tco  #133 (line in Coconut source)
def setStringStyle(style: StringStyle, options: EncodeOptions) -> EncodeOptions:  #133 (line in Coconut source)
    """
    setStringStyle :: (Text -> (Tag, Style)) -> EncodeOptions -> EncodeOptions
    -- how to write each string. One that isSpecialString is true for needs
    --  quotes, or it won't be a string when it's decoded.
    """  #138 (line in Coconut source)
    return _coconut_tail_call_of(options._replace)(encodeOptionsStringStyle=style)  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setStringStyle)  #133 (line in Coconut source)


@_coconut_tco  #142 (line in Coconut source)
def setFormat(layout: FormatOptions, options: EncodeOptions) -> EncodeOptions:  #142 (line in Coconut source)
    """
    setFormat :: FormatOptions -> EncodeOptions -> EncodeOptions
    """  #145 (line in Coconut source)
    return _coconut_tail_call_of(options._replace)(encodeOptionsFormat=layout)  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setFormat)  #142 (line in Coconut source)


@_coconut_tco  #149 (line in Coconut source)
def encodeWith(options: EncodeOptions, x: T.Any) -> bytes:  #149 (line in Coconut source)
    """
    encodeWith :: ToJSON a => EncodeOptions -> a -> ByteString
    """  #152 (line in Coconut source)
    return _coconut_tail_call_of(emit(  #153 (line in Coconut source)
        options.encodeOptionsFormat, objToStream(options.encodeOptionsStringStyle, x)  #154 (line in Coconut source)
        ).encode)()  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeWith)  #149 (line in Coconut source)


@_coconut_tco  #158 (line in Coconut source)
def encode(x: T.Any) -> bytes:  #158 (line in Coconut source)
    """
    encode :: ToJSON a => a -> ByteString
    -- encode({"xs": [1, 2]}) == b"xs:\\n- 1\\n- 2\\n"
    """  #162 (line in Coconut source)
    return _coconut_tail_call_of(encodeWith)(defaultEncodeOptions, x)  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encode)  #158 (line in Coconut source)


@_coconut_tco  #166 (line in Coconut source)
def encodeFileWith(options: EncodeOptions, path: str, x: T.Any) -> IO[Unit]:  #166 (line in Coconut source)
    """
    encodeFileWith :: ToJSON a => EncodeOptions -> FilePath -> a -> IO ()
    """  #169 (line in Coconut source)
    return _coconut_tail_call_of(_write_file)(path, encodeWith(options, x))  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeFileWith)  #166 (line in Coconut source)


@_coconut_tco  #173 (line in Coconut source)
def encodeFile(path: str, x: T.Any) -> IO[Unit]:  #173 (line in Coconut source)
    """
    encodeFile :: ToJSON a => FilePath -> a -> IO ()
    """  #176 (line in Coconut source)
    return _coconut_tail_call_of(encodeFileWith)(defaultEncodeOptions, path, x)  #177 (line in Coconut source)


# Decoding:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeFile)  #173 (line in Coconut source)


def _without_warnings(  #183 (line in Coconut source)
    result: _Result[T.Any]  #184 (line in Coconut source)
    ) -> Either[ParseException, T.Any]:  #185 (line in Coconut source)
    return (fmap)(_coconut.operator.itemgetter((1)), result)  #185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_without_warnings)  #183 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #188 (line in Coconut source)

@_coconut_tco  #194 (line in Coconut source)
def decodeEither_(  #188 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_0],  #189 (line in Coconut source)
    document: _coconut.typing.Union[bytes, str]  #190 (line in Coconut source)
    ) -> Either[ParseException, _coconut_typevar_A_0]:  #191 (line in Coconut source)
    """
    decodeEither' :: FromJSON a => ByteString -> Either ParseException a
    """  #194 (line in Coconut source)
    return _coconut_tail_call_of((_without_warnings))(  #195 (line in Coconut source)
        (_flattened)(  #197 (line in Coconut source)
        _decode_one(tp, _events_of(document))))  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeEither_)  #188 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #202 (line in Coconut source)

@_coconut_tco  #209 (line in Coconut source)
def decodeAllEither_(  #202 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_1],  #203 (line in Coconut source)
    document: _coconut.typing.Union[bytes, str]  #204 (line in Coconut source)
    ) -> Either[ParseException, T.List[_coconut_typevar_A_1]]:  #205 (line in Coconut source)
    """
    decodeAllEither' :: FromJSON a => ByteString -> Either ParseException [a]
    -- every document in a stream of them, with --- between them
    """  #209 (line in Coconut source)
    return _coconut_tail_call_of((_without_warnings))(  #210 (line in Coconut source)
        (_flattened)(  #212 (line in Coconut source)
        _decode_all(tp, _events_of(document))))  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeAllEither_)  #202 (line in Coconut source)


def _events_of(document: _coconut.typing.Union[bytes, str]) -> _coconut.typing.Iterable[T.Any]:  #217 (line in Coconut source)
    """A document's events, where even a problem with its first character waits until they're asked for."""  #218 (line in Coconut source)
    yield from _events(document)  #219 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_events_of)  #217 (line in Coconut source)


@_coconut_tco  #222 (line in Coconut source)
def _throwing(result: Either[ParseException, T.Any]) -> T.Any:  #222 (line in Coconut source)
    if (isinstance)(result, Left):  #223 (line in Coconut source)
        return _coconut_tail_call_of(throwM)(result.x)  #223 (line in Coconut source)
    return _coconut_tail_call_of(pure)(result.x)  #223 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_throwing)  #222 (line in Coconut source)


@_coconut_tco  #227 (line in Coconut source)
def decodeThrow(tp: T.Any, document: _coconut.typing.Union[bytes, str]) -> T.Any:  #227 (line in Coconut source)
    """
    decodeThrow :: (MonadThrow m, FromJSON a) => ByteString -> m a
    """  #230 (line in Coconut source)
    return _coconut_tail_call_of(_throwing)(decodeEither_(tp, document))  #231 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeThrow)  #227 (line in Coconut source)


@_coconut_tco  #234 (line in Coconut source)
def decodeAllThrow(tp: T.Any, document: _coconut.typing.Union[bytes, str]) -> T.Any:  #234 (line in Coconut source)
    """
    decodeAllThrow :: (MonadThrow m, FromJSON a) => ByteString -> m [a]
    """  #237 (line in Coconut source)
    return _coconut_tail_call_of(_throwing)(decodeAllEither_(tp, document))  #238 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeAllThrow)  #234 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #241 (line in Coconut source)

@_coconut_tco  #245 (line in Coconut source)
def decodeFileWithWarnings(tp: TypeForm[_coconut_typevar_A_2], path: str) -> IO[_Result[_coconut_typevar_A_2]]:  #241 (line in Coconut source)
    """
    decodeFileWithWarnings :: FromJSON a => FilePath -> IO (Either ParseException ([Warning], a))
    -- the warnings are the keys that a mapping has more than once
    """  #245 (line in Coconut source)
    return _coconut_tail_call_of(decodeHelper_)(tp, _file_events(path))  #246 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeFileWithWarnings)  #241 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #249 (line in Coconut source)

@_coconut_tco  #252 (line in Coconut source)
def decodeAllFileWithWarnings(tp: TypeForm[_coconut_typevar_A_3], path: str) -> IO[_Result[_coconut_typevar_A_3]]:  #249 (line in Coconut source)
    """
    decodeAllFileWithWarnings :: FromJSON a => FilePath -> IO (Either ParseException ([Warning], [a]))
    """  #252 (line in Coconut source)
    return _coconut_tail_call_of(decodeAllHelper_)(tp, _file_events(path))  #253 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeAllFileWithWarnings)  #249 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #256 (line in Coconut source)

def decodeFileEither(tp: TypeForm[_coconut_typevar_A_4], path: str) -> IO[Either[ParseException, _coconut_typevar_A_4]]:  #256 (line in Coconut source)
    """
    decodeFileEither :: FromJSON a => FilePath -> IO (Either ParseException a)
    """  #259 (line in Coconut source)
    return (fmap)(_without_warnings, decodeFileWithWarnings(tp, path))  #260 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeFileEither)  #256 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #263 (line in Coconut source)

def decodeAllFileEither(  #263 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_5],  #264 (line in Coconut source)
    path: str  #265 (line in Coconut source)
    ) -> IO[Either[ParseException, T.List[_coconut_typevar_A_5]]]:  #266 (line in Coconut source)
    """
    decodeAllFileEither :: FromJSON a => FilePath -> IO (Either ParseException [a])
    """  #269 (line in Coconut source)
    return (fmap)(_without_warnings, decodeAllFileWithWarnings(tp, path))  #270 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeAllFileEither)  #263 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #273 (line in Coconut source)

@_coconut_tco  #276 (line in Coconut source)
def decodeFileThrow(tp: TypeForm[_coconut_typevar_A_6], path: str) -> IO[_coconut_typevar_A_6]:  #273 (line in Coconut source)
    """
    decodeFileThrow :: (MonadIO m, FromJSON a) => FilePath -> m a
    """  #276 (line in Coconut source)
    return _coconut_tail_call_of(decodeFileEither(tp, path).__bind__)(_thrown)  #277 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeFileThrow)  #273 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #280 (line in Coconut source)

@_coconut_tco  #283 (line in Coconut source)
def decodeAllFileThrow(tp: TypeForm[_coconut_typevar_A_7], path: str) -> IO[T.List[_coconut_typevar_A_7]]:  #280 (line in Coconut source)
    """
    decodeAllFileThrow :: (MonadIO m, FromJSON a) => FilePath -> m [a]
    """  #283 (line in Coconut source)
    return _coconut_tail_call_of(decodeAllFileEither(tp, path).__bind__)(_thrown)  #284 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeAllFileThrow)  #280 (line in Coconut source)


@_coconut_tco  #287 (line in Coconut source)
def _thrown(result: Either[ParseException, T.Any]) -> IO[T.Any]:  #287 (line in Coconut source)
    if (isinstance)(result, Left):  #288 (line in Coconut source)
        return _coconut_tail_call_of(throwIO)(result.x)  #288 (line in Coconut source)
    return _coconut_tail_call_of(IO.__pure__)(result.x)  #288 (line in Coconut source)


# Deprecated in Haskell:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_thrown)  #287 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #294 (line in Coconut source)

@_coconut_tco  #298 (line in Coconut source)
def decode(tp: TypeForm[_coconut_typevar_A_8], document: _coconut.typing.Union[bytes, str]) -> Maybe[_coconut_typevar_A_8]:  #294 (line in Coconut source)
    """
    decode :: FromJSON a => ByteString -> Maybe a
    -- decodeEither_ also says what's wrong
    """  #298 (line in Coconut source)
    return _coconut_tail_call_of((_found))(decodeEither_(tp, document))  #299 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decode)  #294 (line in Coconut source)


@_coconut_tco  #302 (line in Coconut source)
def _found(result: Either[ParseException, T.Any]) -> Maybe[T.Any]:  #302 (line in Coconut source)
    if (isinstance)(result, Right):  #303 (line in Coconut source)
        return _coconut_tail_call_of(Just)(result.x)  #303 (line in Coconut source)
    return nothing  #303 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_found)  #302 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #307 (line in Coconut source)

@_coconut_tco  #311 (line in Coconut source)
def decodeEither(tp: TypeForm[_coconut_typevar_A_9], document: _coconut.typing.Union[bytes, str]) -> Either[str, _coconut_typevar_A_9]:  #307 (line in Coconut source)
    """
    decodeEither :: FromJSON a => ByteString -> Either String a
    -- decodeEither_ with the exception as a string
    """  #311 (line in Coconut source)
    return _coconut_tail_call_of((_described))(decodeEither_(tp, document))  #312 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeEither)  #307 (line in Coconut source)


@_coconut_tco  #315 (line in Coconut source)
def _described(result: Either[ParseException, T.Any]) -> Either[str, T.Any]:  #315 (line in Coconut source)
    if (isinstance)(result, Left):  #316 (line in Coconut source)
        return _coconut_tail_call_of(Left)(str(result.x))  #316 (line in Coconut source)
    return _coconut_tail_call_of(Right)(result.x)  #316 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_described)  #315 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #319 (line in Coconut source)

@_coconut_tco  #323 (line in Coconut source)
def decodeFile(tp: TypeForm[_coconut_typevar_A_10], path: str) -> IO[Maybe[_coconut_typevar_A_10]]:  #319 (line in Coconut source)
    """
    decodeFile :: FromJSON a => FilePath -> IO (Maybe a)
    -- Nothing for YAML of the wrong type, and an exception for something that isn't YAML
    """  #323 (line in Coconut source)
    return _coconut_tail_call_of(decodeHelper(tp, _file_events(path)).__bind__)(_file_found)  #324 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeFile)  #319 (line in Coconut source)


if TYPE_CHECKING:  #327 (line in Coconut source)
    @_coconut_tco  #327 (line in Coconut source)
    def _file_found(result: _Result[Either]) -> IO[Maybe[T.Any]]:  #327 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #327 (line in Coconut source)
            if _coconut.isinstance(result, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #327 (line in Coconut source)
                pass  #327 (line in Coconut source)
            elif _coconut.isinstance(result, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #327 (line in Coconut source)
                _coconut.match_unhandled(result)  #327 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(result))[0]  #327 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_0) == 2:  #327 (line in Coconut source)
                    pass  #327 (line in Coconut source)
                else:  #327 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_0, _coconut_exhaustiveness_field_0 if not _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #327 (line in Coconut source)
            else:  #327 (line in Coconut source)
                _coconut.match_must_be_total(result)  #327 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #329 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #330 (line in Coconut source)
        if _coconut.isinstance(result, Left):  #329 (line in Coconut source)
            err = _coconut.data_fields_tuple(_coconut.fields_of(Left)(result))[0]  #329 (line in Coconut source)
            return throwIO(err)  #329 (line in Coconut source)
        if _coconut.isinstance(result, Right) and _coconut.bool():  #330 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(result))[0]  #330 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #330 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 2  #330 (line in Coconut source)
            parsed = _coconut_case_item_0[1]  # pyright: ignore[reportGeneralTypeIssues]  #330 (line in Coconut source)
            return IO.__pure__(  #330 (line in Coconut source)
                Just(parsed.x) if (isinstance)(parsed, Right) else nothing)  #331 (line in Coconut source)


        raise _coconut.NotImplementedError  #327 (line in Coconut source)
else:  #327 (line in Coconut source)
    @_coconut_tco  #327 (line in Coconut source)
    @_coconut_match_params('1 result', {"result": '_Result[Either]', "return": 'IO[Maybe[T.Any]]'})  #327 (line in Coconut source)
    def _file_found(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #327 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #327 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #327 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #327 (line in Coconut source)
        if not _coconut_match_check_0:  #329 (line in Coconut source)
            if _coconut_match_args_len == 1:  #329 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #329 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Left):  #329 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #329 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #329 (line in Coconut source)
                        _coconut_match_set_name_err = _coconut_match_temp_1[0]  #329 (line in Coconut source)
                        if not _coconut_match_kwargs:  #329 (line in Coconut source)
                            _coconut_match_check_0 = True  #329 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #329 (line in Coconut source)
                        _coconut_match_check_0 = None  #329 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Left, 'Left', 1, ())  #329 (line in Coconut source)
            if _coconut_match_check_0:  #329 (line in Coconut source)
                err = _coconut_match_set_name_err  #329 (line in Coconut source)

                return _coconut_tail_call_of(throwIO)(err)  #329 (line in Coconut source)

        if not _coconut_match_check_0:  #330 (line in Coconut source)
            if _coconut_match_args_len == 1:  #330 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #330 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Right):  #330 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Right, 'Right', 1)  # type: _coconut_matched_fields  #330 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #330 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_temp_3[0]  #330 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_4) == 2):  #330 (line in Coconut source)
                            _coconut_match_set_name_parsed = _coconut_match_temp_4[1]  #330 (line in Coconut source)
                            if not _coconut_match_kwargs:  #330 (line in Coconut source)
                                _coconut_match_check_0 = True  #330 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #330 (line in Coconut source)
                        _coconut_match_check_0 = None  #330 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, Right, 'Right', 1, ())  #330 (line in Coconut source)
            if _coconut_match_check_0:  #330 (line in Coconut source)
                parsed = _coconut_match_set_name_parsed  #330 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #330 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(Right((_, parsed)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #330 (line in Coconut source)

                return _coconut_tail_call_of(IO.__pure__)(  #330 (line in Coconut source)
                    Just(parsed.x) if (isinstance)(parsed, Right) else nothing)  #331 (line in Coconut source)



        if not _coconut_match_check_0:  #327 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _file_found', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #327 (line in Coconut source)




__all__ = [  #335 (line in Coconut source)
    "encode",  #336 (line in Coconut source)
    "encodeWith",  #337 (line in Coconut source)
    "encodeFile",  #338 (line in Coconut source)
    "encodeFileWith",  #339 (line in Coconut source)
    "decodeEither_",  #340 (line in Coconut source)
    "decodeFileEither",  #341 (line in Coconut source)
    "decodeFileWithWarnings",  #342 (line in Coconut source)
    "decodeThrow",  #343 (line in Coconut source)
    "decodeFileThrow",  #344 (line in Coconut source)
    "decodeAllEither_",  #345 (line in Coconut source)
    "decodeAllFileEither",  #346 (line in Coconut source)
    "decodeAllFileWithWarnings",  #347 (line in Coconut source)
    "decodeAllThrow",  #348 (line in Coconut source)
    "decodeAllFileThrow",  #349 (line in Coconut source)
    "decodeHelper",  #350 (line in Coconut source)
    "Value",  #351 (line in Coconut source)
    "Object",  #352 (line in Coconut source)
    "Array",  #353 (line in Coconut source)
    "String",  #354 (line in Coconut source)
    "Number",  #355 (line in Coconut source)
    "Bool",  #356 (line in Coconut source)
    "Null",  #357 (line in Coconut source)
    "ParseException",  #358 (line in Coconut source)
    "NonScalarKey",  #359 (line in Coconut source)
    "UnknownAlias",  #360 (line in Coconut source)
    "UnexpectedEvent",  #361 (line in Coconut source)
    "InvalidYaml",  #362 (line in Coconut source)
    "MultipleDocuments",  #363 (line in Coconut source)
    "AesonException",  #364 (line in Coconut source)
    "OtherParseException",  #365 (line in Coconut source)
    "NonStringKey",  #366 (line in Coconut source)
    "NonStringKeyAlias",  #367 (line in Coconut source)
    "CyclicIncludes",  #368 (line in Coconut source)
    "LoadSettingsException",  #369 (line in Coconut source)
    "prettyPrintParseException",  #370 (line in Coconut source)
    "Warning",  #371 (line in Coconut source)
    "DuplicateKey",  #372 (line in Coconut source)
    "YamlException",  #373 (line in Coconut source)
    "YamlParseException",  #374 (line in Coconut source)
    "YamlMark",  #375 (line in Coconut source)
    "object",  #376 (line in Coconut source)
    "array",  #377 (line in Coconut source)
    "pair",  #378 (line in Coconut source)
    "field",  #379 (line in Coconut source)
    "fieldMaybe", "_coconut_op_U2e_U21_U3d",  #380 (line in Coconut source)
    "withObject",  #382 (line in Coconut source)
    "withText",  #383 (line in Coconut source)
    "withArray",  #384 (line in Coconut source)
    "withScientific",  #385 (line in Coconut source)
    "withBool",  #386 (line in Coconut source)
    "parseEither",  #387 (line in Coconut source)
    "parseMaybe",  #388 (line in Coconut source)
    "toJSON",  #389 (line in Coconut source)
    "fromJSON",  #390 (line in Coconut source)
    "parseJSON",  #391 (line in Coconut source)
    "isSpecialString",  #392 (line in Coconut source)
    "EncodeOptions",  #393 (line in Coconut source)
    "defaultEncodeOptions",  #394 (line in Coconut source)
    "StringStyle",  #395 (line in Coconut source)
    "defaultStringStyle",  #396 (line in Coconut source)
    "setStringStyle",  #397 (line in Coconut source)
    "setFormat",  #398 (line in Coconut source)
    "FormatOptions",  #399 (line in Coconut source)
    "defaultFormatOptions",  #400 (line in Coconut source)
    "setWidth",  #401 (line in Coconut source)
    "decode",  #402 (line in Coconut source)
    "decodeFile",  #403 (line in Coconut source)
    "decodeEither"]  #404 (line in Coconut source)
