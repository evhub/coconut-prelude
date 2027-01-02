#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5077f1a4

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/Autodocodec/Yaml.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Autodocodec.Yaml: YAML with codecs, and documentation of what a file can have in
it (the autodocodec-yaml package; Haskell's Autodocodec.Yaml.Encode, IO, and
Schema too).

    print(renderPlainSchemaViaCodec(Person))
    # Person
    name: # required
      # what to call them
      <string>

readYamlConfigFile(tp, path) shows that in colour when a file is wrong.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



if TYPE_CHECKING:  #15 (line in Coconut source)
    import typing as T  #15 (line in Coconut source)
else:  #15 (line in Coconut source)
    try:  #15 (line in Coconut source)
        T = _coconut.typing  #15 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #15 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #15 (line in Coconut source)

from prelude.base.classes import pure  #17 (line in Coconut source)
from prelude.base.io import IO  #18 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3e_U3e_U3e_U3d  #19 (line in Coconut source)
from prelude.base.types import Either  #20 (line in Coconut source)
from prelude.base.types import Just  #20 (line in Coconut source)
from prelude.base.types import Left  #20 (line in Coconut source)
from prelude.base.types import Maybe  #20 (line in Coconut source)
from prelude.base.types import nothing  #20 (line in Coconut source)
from prelude.base.types import Nothing  #20 (line in Coconut source)
from prelude.base.types import Right  #20 (line in Coconut source)
from prelude.Autodocodec.Aeson import parseJSONViaCodec  #21 (line in Coconut source)
from prelude.Autodocodec.Aeson import toJSONVia  #21 (line in Coconut source)
from prelude.Autodocodec.Aeson import toJSONViaCodec  #21 (line in Coconut source)
from prelude.Autodocodec.Class import codec  #22 (line in Coconut source)
from prelude.Autodocodec.Class import objectCodec  #22 (line in Coconut source)
from prelude.Autodocodec.Codec import _AnyCodec  #23 (line in Coconut source)
from prelude.Autodocodec.Codec import BitSInt  #23 (line in Coconut source)
from prelude.Autodocodec.Codec import BitUInt  #23 (line in Coconut source)
from prelude.Autodocodec.Codec import Bounds  #23 (line in Coconut source)
from prelude.Autodocodec.Codec import guessIntegerBoundsSymbolic  #23 (line in Coconut source)
from prelude.Autodocodec.Codec import IntegerSymbolic  #23 (line in Coconut source)
from prelude.Autodocodec.Codec import MinusPowerOf2  #23 (line in Coconut source)
from prelude.Autodocodec.Codec import MinusPowerOf2MinusOne  #23 (line in Coconut source)
from prelude.Autodocodec.Codec import OtherInteger  #23 (line in Coconut source)
from prelude.Autodocodec.Codec import OtherIntegerBounds  #23 (line in Coconut source)
from prelude.Autodocodec.Codec import PowerOf2  #23 (line in Coconut source)
from prelude.Autodocodec.Codec import PowerOf2MinusOne  #23 (line in Coconut source)
from prelude.Autodocodec.Codec import StringBounds  #23 (line in Coconut source)
from prelude.Autodocodec.Codec import Zero  #23 (line in Coconut source)
from prelude.Autodocodec.Schema import AnyObjectSchema  #39 (line in Coconut source)
from prelude.Autodocodec.Schema import AnyOfSchema  #39 (line in Coconut source)
from prelude.Autodocodec.Schema import AnySchema  #39 (line in Coconut source)
from prelude.Autodocodec.Schema import ArraySchema  #39 (line in Coconut source)
from prelude.Autodocodec.Schema import BoolSchema  #39 (line in Coconut source)
from prelude.Autodocodec.Schema import CommentSchema  #39 (line in Coconut source)
from prelude.Autodocodec.Schema import IntegerSchema  #39 (line in Coconut source)
from prelude.Autodocodec.Schema import jsonObjectSchemaVia  #39 (line in Coconut source)
from prelude.Autodocodec.Schema import JSONSchema  #39 (line in Coconut source)
from prelude.Autodocodec.Schema import jsonSchemaVia  #39 (line in Coconut source)
from prelude.Autodocodec.Schema import KeyRequirement  #39 (line in Coconut source)
from prelude.Autodocodec.Schema import MapSchema  #39 (line in Coconut source)
from prelude.Autodocodec.Schema import NullSchema  #39 (line in Coconut source)
from prelude.Autodocodec.Schema import NumberSchema  #39 (line in Coconut source)
from prelude.Autodocodec.Schema import ObjectAllOfSchema  #39 (line in Coconut source)
from prelude.Autodocodec.Schema import ObjectAnyOfSchema  #39 (line in Coconut source)
from prelude.Autodocodec.Schema import ObjectAnySchema  #39 (line in Coconut source)
from prelude.Autodocodec.Schema import ObjectKeySchema  #39 (line in Coconut source)
from prelude.Autodocodec.Schema import ObjectOneOfSchema  #39 (line in Coconut source)
from prelude.Autodocodec.Schema import ObjectSchema  #39 (line in Coconut source)
from prelude.Autodocodec.Schema import OneOfSchema  #39 (line in Coconut source)
from prelude.Autodocodec.Schema import Optional  #39 (line in Coconut source)
from prelude.Autodocodec.Schema import RefSchema  #39 (line in Coconut source)
from prelude.Autodocodec.Schema import Required  #39 (line in Coconut source)
from prelude.Autodocodec.Schema import StringSchema  #39 (line in Coconut source)
from prelude.Autodocodec.Schema import ValueSchema  #39 (line in Coconut source)
from prelude.Autodocodec.Schema import WithDefSchema  #39 (line in Coconut source)
from prelude.Data.Aeson import _with_path_prefix  #68 (line in Coconut source)
from prelude.Data.Aeson import Value  #68 (line in Coconut source)
from prelude.Data.ByteString import readFile  #69 (line in Coconut source)
from prelude.Data.Yaml import AesonException  #70 (line in Coconut source)
from prelude.Data.Yaml import decodeEither_  #70 (line in Coconut source)
from prelude.Data.Yaml import encode  #70 (line in Coconut source)
from prelude.Data.Yaml import ParseException  #70 (line in Coconut source)
from prelude.Path.IO import forgivingAbsence  #71 (line in Coconut source)
from prelude.System.Exit import die  #72 (line in Coconut source)
from prelude.Text.Colour import blue  #73 (line in Coconut source)
from prelude.Text.Colour import Chunk  #73 (line in Coconut source)
from prelude.Text.Colour import cyan  #73 (line in Coconut source)
from prelude.Text.Colour import fore  #73 (line in Coconut source)
from prelude.Text.Colour import green  #73 (line in Coconut source)
from prelude.Text.Colour import magenta  #73 (line in Coconut source)
from prelude.Text.Colour import red  #73 (line in Coconut source)
from prelude.Text.Colour import renderChunksText  #73 (line in Coconut source)
from prelude.Text.Colour import unlinesChunks  #73 (line in Coconut source)
from prelude.Text.Colour import white  #73 (line in Coconut source)
from prelude.Text.Colour import With24BitColours  #73 (line in Coconut source)
from prelude.Text.Colour import WithoutColours  #73 (line in Coconut source)
from prelude.Text.Colour import yellow  #73 (line in Coconut source)
from prelude.typevars import TypeForm  #88 (line in Coconut source)

# Reading and writing:


@_coconut_tco  #93 (line in Coconut source)
def encodeYamlViaCodec(x: T.Any, tp: T.Any=None) -> bytes:  #93 (line in Coconut source)
    """
    encodeYamlViaCodec :: HasCodec a => a -> ByteString
    """  #96 (line in Coconut source)
    return _coconut_tail_call_of(encode)(toJSONViaCodec(x, tp))  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeYamlViaCodec)  #93 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #100 (line in Coconut source)

@_coconut_tco  #106 (line in Coconut source)
def eitherDecodeYamlViaCodec(  #100 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_0],  #101 (line in Coconut source)
    document: _coconut.typing.Union[bytes, str]  #102 (line in Coconut source)
    ) -> Either[ParseException, _coconut_typevar_A_0]:  #103 (line in Coconut source)
    """
    eitherDecodeYamlViaCodec :: HasCodec a => ByteString -> Either ParseException a
    """  #106 (line in Coconut source)
    _coconut_case_match_to_0 = decodeEither_(Value, document)  #107 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #108 (line in Coconut source)
    if TYPE_CHECKING:  #108 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #108 (line in Coconut source)
        _coconut_match_set_name_exc = _coconut.unmatched  #108 (line in Coconut source)
        exc = _coconut.unmatched  #108 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #108 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #108 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #108 (line in Coconut source)
            _coconut_match_set_name_exc = _coconut_match_temp_0[0]  #108 (line in Coconut source)
            _coconut_case_match_check_0 = True  #108 (line in Coconut source)
    if _coconut_case_match_check_0:  #108 (line in Coconut source)
        exc = _coconut_match_set_name_exc  #108 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #108 (line in Coconut source)
        return _coconut_tail_call_of(Left)(exc)  #108 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #109 (line in Coconut source)
        if TYPE_CHECKING:  #109 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #109 (line in Coconut source)
            _coconut_match_set_name_v = _coconut.unmatched  #109 (line in Coconut source)
            v = _coconut.unmatched  #109 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #109 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #109 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #109 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_1[0]  #109 (line in Coconut source)
                _coconut_case_match_check_0 = True  #109 (line in Coconut source)
        if _coconut_case_match_check_0:  #109 (line in Coconut source)
            v = _coconut_match_set_name_v  #109 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #109 (line in Coconut source)
            _coconut_case_match_to_1 = parseJSONViaCodec(tp, v)  #110 (line in Coconut source)
            _coconut_case_match_check_1 = False  # type: _coconut.bool  #111 (line in Coconut source)
            if TYPE_CHECKING:  #111 (line in Coconut source)
                _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #111 (line in Coconut source)
                _coconut_match_set_name_wrong = _coconut.unmatched  #111 (line in Coconut source)
                wrong = _coconut.unmatched  #111 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #111 (line in Coconut source)
                _coconut_match_set_name_wrong = _coconut_case_match_to_1  #111 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_1, Left, 'Left', 1)  # type: _coconut_matched_fields  #111 (line in Coconut source)
                if _coconut_match_temp_2 is not None:  #111 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #111 (line in Coconut source)
            if _coconut_case_match_check_1:  #111 (line in Coconut source)
                wrong = _coconut_match_set_name_wrong  #111 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #111 (line in Coconut source)
                return _coconut_tail_call_of(Left)(AesonException(_with_path_prefix(wrong).x))  #111 (line in Coconut source)
            if _coconut_case_match_check_1 is False:  #112 (line in Coconut source)
                if TYPE_CHECKING:  #112 (line in Coconut source)
                    _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #112 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut.unmatched  #112 (line in Coconut source)
                    x = _coconut.unmatched  #112 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #112 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_1, Right, 'Right', 1)  # type: _coconut_matched_fields  #112 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #112 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_3[0]  #112 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #112 (line in Coconut source)
                if _coconut_case_match_check_1:  #112 (line in Coconut source)
                    x = _coconut_match_set_name_x  #112 (line in Coconut source)
                if _coconut_case_match_check_1 is True:  #112 (line in Coconut source)
                    return _coconut_tail_call_of(Right)(x)  #112 (line in Coconut source)


            if _coconut_case_match_check_1 is False:  #110 (line in Coconut source)
                if TYPE_CHECKING:  #110 (line in Coconut source)
                    _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #110 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #110 (line in Coconut source)
                        _coconut.match_already_handled()  #110 (line in Coconut source)
                    else:  #110 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_case_match_to_1)  #110 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_case_match_to_1)  #110 (line in Coconut source)

            raise _coconut_MatchError('match parseJSONViaCodec(tp, v):', _coconut_case_match_to_1)  #110 (line in Coconut source)

    if _coconut_case_match_check_0 is False:  #107 (line in Coconut source)
        if TYPE_CHECKING:  #107 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #107 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #107 (line in Coconut source)
                _coconut.match_already_handled()  #107 (line in Coconut source)
            else:  #107 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #107 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #107 (line in Coconut source)

    raise _coconut_MatchError('match decodeEither_(Value, document):', _coconut_case_match_to_0)  #107 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(eitherDecodeYamlViaCodec)  #100 (line in Coconut source)


@_coconut_tco  #115 (line in Coconut source)
def toYamlVia(c: _AnyCodec, x: T.Any) -> Value:  #115 (line in Coconut source)
    """
    toYamlVia :: ValueCodec a void -> a -> YamlBuilder
    -- a Value is something that Data.Yaml.Builder's functions take
    """  #119 (line in Coconut source)
    return _coconut_tail_call_of(toJSONVia)(c, x)  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toYamlVia)  #115 (line in Coconut source)


@_coconut_tco  #123 (line in Coconut source)
def toYamlViaCodec(x: T.Any, tp: T.Any=None) -> Value:  #123 (line in Coconut source)
    """
    toYamlViaCodec :: HasCodec a => a -> YamlBuilder
    """  #126 (line in Coconut source)
    return _coconut_tail_call_of(toJSONViaCodec)(x, tp)  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toYamlViaCodec)  #123 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #130 (line in Coconut source)

@_coconut_tco  #135 (line in Coconut source)
def readYamlConfigFile(tp: TypeForm[_coconut_typevar_A_1], path: str) -> IO[Maybe[_coconut_typevar_A_1]]:  #130 (line in Coconut source)
    """
    readYamlConfigFile :: HasCodec a => Path r File -> IO (Maybe a)
    -- Nothing if there's no such file. If there's something wrong with it,
    --  the program ends with an explanation.
    """  #135 (line in Coconut source)
    return _coconut_tail_call_of(readFirstYamlConfigFile)(tp, [path,])  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readYamlConfigFile)  #130 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #139 (line in Coconut source)

@_coconut_tco  #143 (line in Coconut source)
def readFirstYamlConfigFile(tp: TypeForm[_coconut_typevar_A_2], paths: _coconut.typing.Sequence[str]) -> IO[Maybe[_coconut_typevar_A_2]]:  #139 (line in Coconut source)
    """
    readFirstYamlConfigFile :: HasCodec a => [Path r File] -> IO (Maybe a)
    -- the first of them that exists
    """  #143 (line in Coconut source)
    return _coconut_tail_call_of(_read_first)(tp, paths, tuple(paths))  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readFirstYamlConfigFile)  #139 (line in Coconut source)


if TYPE_CHECKING:  #147 (line in Coconut source)
    @_coconut_tco  #147 (line in Coconut source)
    def _read_first(tp: T.Any, paths: _coconut.typing.Sequence[str], left: T.Tuple[T.Any, ...]) -> IO[T.Any]:  #147 (line in Coconut source)

        _coconut_case_item_0 = left  #149 (line in Coconut source)
        if _coconut.bool():  #149 (line in Coconut source)
            return pure(nothing)  #149 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((left,)))  #150 (line in Coconut source)
        if _coconut.isinstance(left, _coconut.abc.Sequence) and _coconut.len(left) >= 1:  #150 (line in Coconut source)
            path = left[0]  # pyright: ignore[reportGeneralTypeIssues]  #150 (line in Coconut source)
            rest = _coconut.tuple(left)[1:]  #151 (line in Coconut source)
            return ((_coconut_op_U3e_U3e_U3e_U3d)(forgivingAbsence(readFile(str(path))), (lambda contents: (  #151 (line in Coconut source)
                    _read_first(tp, paths, rest) if (isinstance)(contents, Nothing)  #152 (line in Coconut source)
                    else _decoded(tp, paths, path, contents.x)))))  #153 (line in Coconut source)


        raise _coconut.NotImplementedError  #147 (line in Coconut source)
else:  #147 (line in Coconut source)
    @_coconut_tco  #147 (line in Coconut source)
    @_coconut_match_params('3 tp, paths, left', {"tp": 'T.Any', "paths": '_coconut.typing.Sequence[str]', "left": 'T.Tuple[T.Any, ...]', "return": 'IO[T.Any]'})  #147 (line in Coconut source)
    def _read_first(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #147 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #147 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #147 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #147 (line in Coconut source)
        if not _coconut_match_check_0:  #149 (line in Coconut source)
            if _coconut_match_args_len == 3:  #149 (line in Coconut source)
                if _coconut_match_args[2] == ():  #149 (line in Coconut source)
                    if not _coconut_match_kwargs:  #149 (line in Coconut source)
                        _coconut_match_check_0 = True  #149 (line in Coconut source)
            if _coconut_match_check_0:  #149 (line in Coconut source)

                return _coconut_tail_call_of(pure)(nothing)  #149 (line in Coconut source)

        if not _coconut_match_check_0:  #150 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("tp" not in _coconut_match_kwargs) and ("paths" not in _coconut_match_kwargs):  #150 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[0]  #150 (line in Coconut source)
                _coconut_match_set_name_paths = _coconut_match_args[1]  #150 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[2]  #150 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_4, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_4) >= 1):  #150 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_match_temp_4[0]  #150 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut.tuple(_coconut_match_temp_4)[1:]  #150 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_5  #150 (line in Coconut source)
                    if not _coconut_match_kwargs:  #150 (line in Coconut source)
                        _coconut_match_check_0 = True  #150 (line in Coconut source)
            if _coconut_match_check_0:  #150 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #150 (line in Coconut source)
                paths = _coconut_match_set_name_paths  #150 (line in Coconut source)
                path = _coconut_match_set_name_path  #150 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #150 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #150 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(tp, paths, (path,) + rest)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #150 (line in Coconut source)

                return _coconut_tail_call_of((_coconut_op_U3e_U3e_U3e_U3d))(forgivingAbsence(readFile(str(path))), (lambda contents: (  #151 (line in Coconut source)
                        _read_first(tp, paths, rest) if (isinstance)(contents, Nothing)  #152 (line in Coconut source)
                        else _decoded(tp, paths, path, contents.x))))  #153 (line in Coconut source)



        if _coconut_match_check_0 is False:  #147 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _read_first', _coconut_match_args, _coconut_match_kwargs)  #147 (line in Coconut source)




@_coconut_tco  #158 (line in Coconut source)
def _decoded(tp: T.Any, paths: _coconut.typing.Sequence[str], path: T.Any, contents: bytes) -> IO[T.Any]:  #158 (line in Coconut source)
    _coconut_case_match_to_2 = eitherDecodeYamlViaCodec(tp, contents)  #159 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #160 (line in Coconut source)
    if TYPE_CHECKING:  #160 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #160 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #160 (line in Coconut source)
        x = _coconut.unmatched  #160 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #160 (line in Coconut source)
        _coconut_match_temp_6 = _coconut_match_fields(_coconut_case_match_to_2, Right, 'Right', 1)  # type: _coconut_matched_fields  #160 (line in Coconut source)
        if _coconut_match_temp_6 is not None:  #160 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_6[0]  #160 (line in Coconut source)
            _coconut_case_match_check_2 = True  #160 (line in Coconut source)
    if _coconut_case_match_check_2:  #160 (line in Coconut source)
        x = _coconut_match_set_name_x  #160 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #160 (line in Coconut source)
        return _coconut_tail_call_of(pure)(Just(x))  #160 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #161 (line in Coconut source)
        if TYPE_CHECKING:  #161 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #161 (line in Coconut source)
            _coconut_match_set_name_exc = _coconut.unmatched  #161 (line in Coconut source)
            exc = _coconut.unmatched  #161 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #161 (line in Coconut source)
            _coconut_match_temp_7 = _coconut_match_fields(_coconut_case_match_to_2, Left, 'Left', 1)  # type: _coconut_matched_fields  #161 (line in Coconut source)
            if _coconut_match_temp_7 is not None:  #161 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_match_temp_7[0]  #161 (line in Coconut source)
                _coconut_case_match_check_2 = True  #161 (line in Coconut source)
        if _coconut_case_match_check_2:  #161 (line in Coconut source)
            exc = _coconut_match_set_name_exc  #161 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #161 (line in Coconut source)
            return _coconut_tail_call_of(die)("\n".join([  #161 (line in Coconut source)
                "Failed to parse yaml file",  #162 (line in Coconut source)
                str(path),  #163 (line in Coconut source)
                "with error:",  #164 (line in Coconut source)
                str(exc), *(  #165 (line in Coconut source)
                    [f"While parsing file: {path}",] if len(paths) == 1  #167 (line in Coconut source)
                    else ["While parsing files:", *(f"* {p}" for p in paths)]),  #168 (line in Coconut source)
                "Reference: ",  #170 (line in Coconut source)
                renderColouredSchemaViaCodec(tp)]))  #171 (line in Coconut source)


    # Documentation:


    if _coconut_case_match_check_2 is False:  #159 (line in Coconut source)
        if TYPE_CHECKING:  #159 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #159 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #159 (line in Coconut source)
                _coconut.match_already_handled()  #159 (line in Coconut source)
            else:  #159 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_2)  #159 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_2)  #159 (line in Coconut source)

    raise _coconut_MatchError('match eitherDecodeYamlViaCodec(tp, contents):', _coconut_case_match_to_2)  #159 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decoded)  #158 (line in Coconut source)


@_coconut_tco  #178 (line in Coconut source)
def renderColouredSchemaViaCodec(tp: TypeForm[T.Any]) -> str:  #178 (line in Coconut source)
    """
    renderColouredSchemaViaCodec :: HasCodec a => Text
    """  #181 (line in Coconut source)
    return _coconut_tail_call_of(renderColouredSchemaVia)(codec(tp))  #182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderColouredSchemaViaCodec)  #178 (line in Coconut source)


@_coconut_tco  #185 (line in Coconut source)
def renderColouredSchemaVia(c: _AnyCodec) -> str:  #185 (line in Coconut source)
    """
    renderColouredSchemaVia :: ValueCodec input output -> Text
    """  #188 (line in Coconut source)
    return _coconut_tail_call_of(renderChunksText)(With24BitColours(), schemaChunksVia(c))  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderColouredSchemaVia)  #185 (line in Coconut source)


@_coconut_tco  #192 (line in Coconut source)
def renderPlainSchemaViaCodec(tp: TypeForm[T.Any]) -> str:  #192 (line in Coconut source)
    """
    renderPlainSchemaViaCodec :: HasCodec a => Text
    """  #195 (line in Coconut source)
    return _coconut_tail_call_of(renderPlainSchemaVia)(codec(tp))  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderPlainSchemaViaCodec)  #192 (line in Coconut source)


@_coconut_tco  #199 (line in Coconut source)
def renderPlainSchemaVia(c: _AnyCodec) -> str:  #199 (line in Coconut source)
    """
    renderPlainSchemaVia :: ValueCodec input output -> Text
    """  #202 (line in Coconut source)
    return _coconut_tail_call_of(renderChunksText)(WithoutColours(), schemaChunksVia(c))  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderPlainSchemaVia)  #199 (line in Coconut source)


@_coconut_tco  #206 (line in Coconut source)
def renderColouredObjectSchemaViaCodec(tp: TypeForm[T.Any]) -> str:  #206 (line in Coconut source)
    """
    renderColouredObjectSchemaViaCodec :: HasObjectCodec a => Text
    """  #209 (line in Coconut source)
    return _coconut_tail_call_of(renderColouredObjectSchemaVia)(objectCodec(tp))  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderColouredObjectSchemaViaCodec)  #206 (line in Coconut source)


@_coconut_tco  #213 (line in Coconut source)
def renderColouredObjectSchemaVia(c: _AnyCodec) -> str:  #213 (line in Coconut source)
    """
    renderColouredObjectSchemaVia :: ObjectCodec input output -> Text
    """  #216 (line in Coconut source)
    return _coconut_tail_call_of(renderChunksText)(With24BitColours(), objectSchemaChunksVia(c))  #217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderColouredObjectSchemaVia)  #213 (line in Coconut source)


@_coconut_tco  #220 (line in Coconut source)
def renderPlainObjectSchemaViaCodec(tp: TypeForm[T.Any]) -> str:  #220 (line in Coconut source)
    """
    renderPlainObjectSchemaViaCodec :: HasObjectCodec a => Text
    """  #223 (line in Coconut source)
    return _coconut_tail_call_of(renderPlainObjectSchemaVia)(objectCodec(tp))  #224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderPlainObjectSchemaViaCodec)  #220 (line in Coconut source)


@_coconut_tco  #227 (line in Coconut source)
def renderPlainObjectSchemaVia(c: _AnyCodec) -> str:  #227 (line in Coconut source)
    """
    renderPlainObjectSchemaVia :: ObjectCodec input output -> Text
    """  #230 (line in Coconut source)
    return _coconut_tail_call_of(renderChunksText)(WithoutColours(), objectSchemaChunksVia(c))  #231 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderPlainObjectSchemaVia)  #227 (line in Coconut source)


@_coconut_tco  #234 (line in Coconut source)
def schemaChunksViaCodec(tp: TypeForm[T.Any]) -> _coconut.typing.Sequence[Chunk]:  #234 (line in Coconut source)
    """
    schemaChunksViaCodec :: HasCodec a => [Chunk]
    """  #237 (line in Coconut source)
    return _coconut_tail_call_of(schemaChunksVia)(codec(tp))  #238 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(schemaChunksViaCodec)  #234 (line in Coconut source)


@_coconut_tco  #241 (line in Coconut source)
def objectSchemaChunksViaCodec(tp: TypeForm[T.Any]) -> _coconut.typing.Sequence[Chunk]:  #241 (line in Coconut source)
    """
    objectSchemaChunksViaCodec :: HasObjectCodec a => [Chunk]
    """  #244 (line in Coconut source)
    return _coconut_tail_call_of(objectSchemaChunksVia)(objectCodec(tp))  #245 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(objectSchemaChunksViaCodec)  #241 (line in Coconut source)


@_coconut_tco  #248 (line in Coconut source)
def schemaChunksVia(c: _AnyCodec) -> _coconut.typing.Sequence[Chunk]:  #248 (line in Coconut source)
    """
    schemaChunksVia :: ValueCodec input output -> [Chunk]
    """  #251 (line in Coconut source)
    return _coconut_tail_call_of(jsonSchemaChunks)(jsonSchemaVia(c))  #252 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(schemaChunksVia)  #248 (line in Coconut source)


@_coconut_tco  #255 (line in Coconut source)
def objectSchemaChunksVia(c: _AnyCodec) -> _coconut.typing.Sequence[Chunk]:  #255 (line in Coconut source)
    """
    objectSchemaChunksVia :: ObjectCodec input output -> [Chunk]
    """  #258 (line in Coconut source)
    return _coconut_tail_call_of(jsonObjectSchemaChunks)(jsonObjectSchemaVia(c))  #259 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(objectSchemaChunksVia)  #255 (line in Coconut source)


@_coconut_tco  #262 (line in Coconut source)
def jsonSchemaChunks(schema: JSONSchema) -> _coconut.typing.Sequence[Chunk]:  #262 (line in Coconut source)
    """
    jsonSchemaChunks :: JSONSchema -> [Chunk]
    """  #265 (line in Coconut source)
    return _coconut_tail_call_of(unlinesChunks)(jsonSchemaChunkLines(schema))  #266 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(jsonSchemaChunks)  #262 (line in Coconut source)


@_coconut_tco  #269 (line in Coconut source)
def jsonObjectSchemaChunks(schema: AnyObjectSchema) -> _coconut.typing.Sequence[Chunk]:  #269 (line in Coconut source)
    """
    jsonObjectSchemaChunks :: ObjectSchema -> [Chunk]
    """  #272 (line in Coconut source)
    return _coconut_tail_call_of(unlinesChunks)(jsonObjectSchemaChunkLines(schema))  #273 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(jsonObjectSchemaChunks)  #269 (line in Coconut source)


if TYPE_CHECKING:  #276 (line in Coconut source)
    _Line = _coconut.TypeAliasType("_Line", 'T.List[_coconut.Union[Chunk, str]]')  # type: _coconut.typing.TypeAlias  #276 (line in Coconut source)
else:  #276 (line in Coconut source)
    _Line = _coconut_type_alias('_Line', 'T.List[_coconut.Union[Chunk, str]]', _coconut.globals())  #276 (line in Coconut source)

if TYPE_CHECKING:  #277 (line in Coconut source)
    _Lines = _coconut.TypeAliasType("_Lines", 'T.List[_Line]')  # type: _coconut.typing.TypeAlias  #277 (line in Coconut source)
else:  #277 (line in Coconut source)
    _Lines = _coconut_type_alias('_Lines', 'T.List[_Line]', _coconut.globals())  #277 (line in Coconut source)



if TYPE_CHECKING:  #280 (line in Coconut source)
    def _after(start: _Line, lines: _Lines) -> _Lines:  #280 (line in Coconut source)
        """Lines after something: the rest of them are indented."""  #280 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((lines,)))  #283 (line in Coconut source)
        if _coconut.isinstance(lines, _coconut.abc.Sequence) and not _coconut.isinstance(lines, (_coconut.str, _coconut.bytes)) and _coconut.len(lines) >= 1:  #283 (line in Coconut source)
            line = lines[0]  # pyright: ignore[reportGeneralTypeIssues]  #283 (line in Coconut source)
            _coconut_case_lines_0 = _coconut.list(lines)[1:]  #283 (line in Coconut source)
            return [[*start, *line], *(["  ", *line] for line in _coconut_case_lines_0)]  #283 (line in Coconut source)
        return [start,]  #284 (line in Coconut source)


else:  #280 (line in Coconut source)
    @_coconut_match_params('2 start, lines', {"start": '_Line', "lines": '_Lines', "return": '_Lines'})  #280 (line in Coconut source)
    def _after(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #280 (line in Coconut source)
        """Lines after something: the rest of them are indented."""  #280 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #280 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #280 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #280 (line in Coconut source)
        if not _coconut_match_check_1:  #283 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("start" not in _coconut_match_kwargs):  #283 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_match_args[0]  #283 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1]  #283 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_8, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_8) >= 1):  #283 (line in Coconut source)
                    _coconut_match_set_name_line = _coconut_match_temp_8[0]  #283 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut.list(_coconut_match_temp_8)[1:]  #283 (line in Coconut source)
                    _coconut_match_set_name_lines = _coconut_match_temp_9  #283 (line in Coconut source)
                    if not _coconut_match_kwargs:  #283 (line in Coconut source)
                        _coconut_match_check_1 = True  #283 (line in Coconut source)
            if _coconut_match_check_1:  #283 (line in Coconut source)
                start = _coconut_match_set_name_start  #283 (line in Coconut source)
                line = _coconut_match_set_name_line  #283 (line in Coconut source)
                lines = _coconut_match_set_name_lines  #283 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)):  #283 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(start, [line] + lines)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #283 (line in Coconut source)

                return [[*start, *line], *(["  ", *line] for line in lines)]  #283 (line in Coconut source)

        if not _coconut_match_check_1:  #284 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("start" not in _coconut_match_kwargs):  #284 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_match_args[0]  #284 (line in Coconut source)
                if not _coconut_match_kwargs:  #284 (line in Coconut source)
                    _coconut_match_check_1 = True  #284 (line in Coconut source)
            if _coconut_match_check_1:  #284 (line in Coconut source)
                start = _coconut_match_set_name_start  #284 (line in Coconut source)

                return [start,]  #284 (line in Coconut source)



        if _coconut_match_check_1 is False:  #280 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _after', _coconut_match_args, _coconut_match_kwargs)  #280 (line in Coconut source)




def _value_lines(v: Value) -> _Lines:  #287 (line in Coconut source)
    return ([[line,] for line in  #289 (line in Coconut source)
        encode(v).decode("utf-8", "replace").strip().splitlines()])  #288 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_value_lines)  #287 (line in Coconut source)


def _doc_lines(doc: str) -> _Lines:  #294 (line in Coconut source)
    return [["# ", line] for line in doc.splitlines()]  #294 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_doc_lines)  #294 (line in Coconut source)


def _choices(kind: str, choices: _coconut.typing.Iterable[_Lines]) -> _Lines:  #297 (line in Coconut source)
    return [["# ", fore(green, kind)], *(  #298 (line in Coconut source)
            line  #300 (line in Coconut source)
            for i, lines in enumerate(choices)  #301 (line in Coconut source)
            for line in _after(["[ " if i == 0 else ", ",], lines)),  #302 (line in Coconut source)
        ["]",]]  #304 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_choices)  #297 (line in Coconut source)


def _or_null(schema: JSONSchema) -> _Lines:  #308 (line in Coconut source)
    return [["# ", fore(green, "or null")], *jsonSchemaChunkLines(schema)]  #309 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_or_null)  #308 (line in Coconut source)


def _defined(name: str, schema: JSONSchema) -> _Lines:  #312 (line in Coconut source)
    return [[fore(cyan, f"def: {name}"),], *jsonSchemaChunkLines(schema)]  #313 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_defined)  #312 (line in Coconut source)


if TYPE_CHECKING:  #316 (line in Coconut source)
    @_coconut_tco  #316 (line in Coconut source)
    def jsonSchemaChunkLines(schema: JSONSchema) -> T.List[T.List[_coconut.Union[Chunk, str]]]:  #316 (line in Coconut source)
        """
    jsonSchemaChunkLines :: JSONSchema -> [[Chunk]]
    """  #316 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #316 (line in Coconut source)
            if _coconut.isinstance(schema, _coconut.unhandled_data_type(AnySchema, 0)[0] or AnySchema) or _coconut.isinstance(schema, _coconut.unhandled_data_type(NullSchema, 0)[0] or NullSchema) or _coconut.isinstance(schema, _coconut.unhandled_data_type(BoolSchema, 0)[0] or BoolSchema) or _coconut.isinstance(schema, _coconut.unhandled_data_type(StringSchema, 1)[0] or StringSchema) or _coconut.isinstance(schema, _coconut.unhandled_data_type(IntegerSchema, 1)[0] or IntegerSchema) or _coconut.isinstance(schema, _coconut.unhandled_data_type(NumberSchema, 1)[0] or NumberSchema) or _coconut.isinstance(schema, _coconut.unhandled_data_type(ArraySchema, 1)[0] or ArraySchema) or _coconut.isinstance(schema, _coconut.unhandled_data_type(MapSchema, 1)[0] or MapSchema) or _coconut.isinstance(schema, _coconut.unhandled_data_type(ObjectSchema, 1)[0] or ObjectSchema) or _coconut.isinstance(schema, _coconut.unhandled_data_type(ValueSchema, 1)[0] or ValueSchema) or _coconut.isinstance(schema, _coconut.unhandled_data_type(AnyOfSchema, 1)[0] or AnyOfSchema) or _coconut.isinstance(schema, _coconut.unhandled_data_type(OneOfSchema, 1)[0] or OneOfSchema) or _coconut.isinstance(schema, _coconut.unhandled_data_type(CommentSchema, 2)[0] or CommentSchema) or _coconut.isinstance(schema, _coconut.unhandled_data_type(RefSchema, 1)[0] or RefSchema) or _coconut.isinstance(schema, _coconut.unhandled_data_type(WithDefSchema, 2)[0] or WithDefSchema):  #316 (line in Coconut source)
                pass  #316 (line in Coconut source)
            else:  #316 (line in Coconut source)
                _coconut.match_must_be_total(schema)  #316 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, AnySchema, 'AnySchema', 0)  # type: _coconut_matched_fields  #321 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, NullSchema, 'NullSchema', 0)  # type: _coconut_matched_fields  #322 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, BoolSchema, 'BoolSchema', 0)  # type: _coconut_matched_fields  #323 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, StringSchema, 'StringSchema', 1)  # type: _coconut_matched_fields  #324 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, IntegerSchema, 'IntegerSchema', 1)  # type: _coconut_matched_fields  #325 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, NumberSchema, 'NumberSchema', 1)  # type: _coconut_matched_fields  #326 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, ArraySchema, 'ArraySchema', 1)  # type: _coconut_matched_fields  #327 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, MapSchema, 'MapSchema', 1)  # type: _coconut_matched_fields  #328 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, ObjectSchema, 'ObjectSchema', 1)  # type: _coconut_matched_fields  #331 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, ValueSchema, 'ValueSchema', 1)  # type: _coconut_matched_fields  #332 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, AnyOfSchema, 'AnyOfSchema', 1)  # type: _coconut_matched_fields  #333 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, NullSchema, 'NullSchema', 0)  # type: _coconut_matched_fields  #333 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, AnyOfSchema, 'AnyOfSchema', 1)  # type: _coconut_matched_fields  #334 (line in Coconut source)
        _coconut_case_fields_13 = _coconut_match_fields(None, NullSchema, 'NullSchema', 0)  # type: _coconut_matched_fields  #334 (line in Coconut source)
        _coconut_case_fields_14 = _coconut_match_fields(None, AnyOfSchema, 'AnyOfSchema', 1)  # type: _coconut_matched_fields  #335 (line in Coconut source)
        _coconut_case_fields_15 = _coconut_match_fields(None, OneOfSchema, 'OneOfSchema', 1)  # type: _coconut_matched_fields  #336 (line in Coconut source)
        _coconut_case_fields_16 = _coconut_match_fields(None, NullSchema, 'NullSchema', 0)  # type: _coconut_matched_fields  #336 (line in Coconut source)
        _coconut_case_fields_17 = _coconut_match_fields(None, OneOfSchema, 'OneOfSchema', 1)  # type: _coconut_matched_fields  #337 (line in Coconut source)
        _coconut_case_fields_18 = _coconut_match_fields(None, NullSchema, 'NullSchema', 0)  # type: _coconut_matched_fields  #337 (line in Coconut source)
        _coconut_case_fields_19 = _coconut_match_fields(None, OneOfSchema, 'OneOfSchema', 1)  # type: _coconut_matched_fields  #338 (line in Coconut source)
        _coconut_case_fields_20 = _coconut_match_fields(None, CommentSchema, 'CommentSchema', 2)  # type: _coconut_matched_fields  #339 (line in Coconut source)
        _coconut_case_fields_21 = _coconut_match_fields(None, RefSchema, 'RefSchema', 1)  # type: _coconut_matched_fields  #340 (line in Coconut source)
        _coconut_case_fields_22 = _coconut_match_fields(None, WithDefSchema, 'WithDefSchema', 2)  # type: _coconut_matched_fields  #341 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(AnySchema, _coconut.typing.cast(AnySchema, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #321 (line in Coconut source)
        if _coconut.is_instance(schema, _coconut_case_instance_0):  #321 (line in Coconut source)
            return [[fore(yellow, "<any>"),],]  #321 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(NullSchema, _coconut.typing.cast(NullSchema, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #322 (line in Coconut source)
        if _coconut.is_instance(schema, _coconut_case_instance_1):  #322 (line in Coconut source)
            return [[fore(yellow, "null"),],]  #322 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(BoolSchema, _coconut.typing.cast(BoolSchema, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #323 (line in Coconut source)
        if _coconut.is_instance(schema, _coconut_case_instance_2):  #323 (line in Coconut source)
            return [[fore(yellow, "<boolean>"),],]  #323 (line in Coconut source)
        if _coconut.isinstance(schema, StringSchema):  #324 (line in Coconut source)
            _coconut_case_bounds_0 = _coconut.data_fields_tuple(_coconut.fields_of(StringSchema)(schema))[0]  #324 (line in Coconut source)
            return [[fore(yellow, "<string>"), *_string_bounds(_coconut_case_bounds_0)],]  #324 (line in Coconut source)
        if _coconut.isinstance(schema, IntegerSchema):  #325 (line in Coconut source)
            _coconut_case_bounds_1 = _coconut.data_fields_tuple(_coconut.fields_of(IntegerSchema)(schema))[0]  #325 (line in Coconut source)
            return [[fore(yellow, "<integer>"), *_integer_bounds(_coconut_case_bounds_1)],]  #325 (line in Coconut source)
        if _coconut.isinstance(schema, NumberSchema):  #326 (line in Coconut source)
            return [[fore(yellow, "<number>"),],]  #326 (line in Coconut source)
        if _coconut.isinstance(schema, ArraySchema):  #327 (line in Coconut source)
            _coconut_case_s_0 = _coconut.data_fields_tuple(_coconut.fields_of(ArraySchema)(schema))[0]  #327 (line in Coconut source)
            return _after(["- ",], jsonSchemaChunkLines(_coconut_case_s_0))  #327 (line in Coconut source)
        if _coconut.isinstance(schema, MapSchema):  #328 (line in Coconut source)
            _coconut_case_s_1 = _coconut.data_fields_tuple(_coconut.fields_of(MapSchema)(schema))[0]  #328 (line in Coconut source)
            return _after(  #328 (line in Coconut source)
                [fore(white, "<key>"), ": "], [[], *jsonSchemaChunkLines(_coconut_case_s_1)])  #329 (line in Coconut source)
        if _coconut.isinstance(schema, ObjectSchema):  #331 (line in Coconut source)
            _coconut_case_s_2 = _coconut.data_fields_tuple(_coconut.fields_of(ObjectSchema)(schema))[0]  #331 (line in Coconut source)
            return jsonObjectSchemaChunkLines(_coconut_case_s_2)  #331 (line in Coconut source)
        if _coconut.isinstance(schema, ValueSchema):  #332 (line in Coconut source)
            v = _coconut.data_fields_tuple(_coconut.fields_of(ValueSchema)(schema))[0]  #332 (line in Coconut source)
            return _value_lines(v)  #332 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(NullSchema, _coconut.typing.cast(NullSchema, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #333 (line in Coconut source)
        if _coconut.isinstance(schema, AnyOfSchema) and _coconut.bool():  #333 (line in Coconut source)
            _coconut_case_item_1 = _coconut.data_fields_tuple(_coconut.fields_of(AnyOfSchema)(schema))[0]  #333 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_1, (_coconut.str, _coconut.bytes))  #333 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) == 2  #333 (line in Coconut source)
            _coconut_case_item_2 = _coconut_case_item_1[0]  # pyright: ignore[reportGeneralTypeIssues]  #333 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_2, _coconut_case_instance_3)  #333 (line in Coconut source)
            _coconut_case_s_3 = _coconut_case_item_1[1]  # pyright: ignore[reportGeneralTypeIssues]  #333 (line in Coconut source)
            return _or_null(_coconut_case_s_3)  #333 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(NullSchema, _coconut.typing.cast(NullSchema, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #334 (line in Coconut source)
        if _coconut.isinstance(schema, AnyOfSchema) and _coconut.bool():  #334 (line in Coconut source)
            _coconut_case_s_4 = _coconut_sentinel  #334 (line in Coconut source)
            _coconut_case_item_3 = _coconut.data_fields_tuple(_coconut.fields_of(AnyOfSchema)(schema))[0]  #334 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_3, (_coconut.str, _coconut.bytes))  #334 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_3) == 2  #334 (line in Coconut source)
            _coconut_case_item_4 = _coconut_case_item_3[1]  # pyright: ignore[reportGeneralTypeIssues]  #334 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_4, _coconut_case_instance_4)  #334 (line in Coconut source)
            return _or_null(_coconut_case_s_4)  #334 (line in Coconut source)
        if _coconut.isinstance(schema, AnyOfSchema):  #335 (line in Coconut source)
            _coconut_case_ss_0 = _coconut_sentinel  #335 (line in Coconut source)
            return _choices("any of", map(jsonSchemaChunkLines, _coconut_case_ss_0))  #335 (line in Coconut source)
        _coconut_case_instance_5 = _coconut.instance_of(NullSchema, _coconut.typing.cast(NullSchema, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #336 (line in Coconut source)
        if _coconut.isinstance(schema, OneOfSchema) and _coconut.bool():  #336 (line in Coconut source)
            _coconut_case_s_5 = _coconut_sentinel  #336 (line in Coconut source)
            _coconut_case_item_5 = _coconut.data_fields_tuple(_coconut.fields_of(OneOfSchema)(schema))[0]  #336 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_5, (_coconut.str, _coconut.bytes))  #336 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_5) == 2  #336 (line in Coconut source)
            _coconut_case_item_6 = _coconut_case_item_5[0]  # pyright: ignore[reportGeneralTypeIssues]  #336 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_6, _coconut_case_instance_5)  #336 (line in Coconut source)
            return _or_null(_coconut_case_s_5)  #336 (line in Coconut source)
        _coconut_case_instance_6 = _coconut.instance_of(NullSchema, _coconut.typing.cast(NullSchema, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #337 (line in Coconut source)
        if _coconut.isinstance(schema, OneOfSchema) and _coconut.bool():  #337 (line in Coconut source)
            _coconut_case_s_6 = _coconut_sentinel  #337 (line in Coconut source)
            _coconut_case_item_7 = _coconut.data_fields_tuple(_coconut.fields_of(OneOfSchema)(schema))[0]  #337 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_7, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_7, (_coconut.str, _coconut.bytes))  #337 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_7) == 2  #337 (line in Coconut source)
            _coconut_case_item_8 = _coconut_case_item_7[1]  # pyright: ignore[reportGeneralTypeIssues]  #337 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_8, _coconut_case_instance_6)  #337 (line in Coconut source)
            return _or_null(_coconut_case_s_6)  #337 (line in Coconut source)
        if _coconut.isinstance(schema, OneOfSchema):  #338 (line in Coconut source)
            _coconut_case_ss_1 = _coconut_sentinel  #338 (line in Coconut source)
            return _choices("one of", map(jsonSchemaChunkLines, _coconut_case_ss_1))  #338 (line in Coconut source)
        if _coconut.isinstance(schema, CommentSchema):  #339 (line in Coconut source)
            comment = _coconut_sentinel  #339 (line in Coconut source)
            _coconut_case_s_7 = _coconut.data_fields_tuple(_coconut.fields_of(CommentSchema)(schema))[1]  #339 (line in Coconut source)
            return [*_doc_lines(comment), *jsonSchemaChunkLines(_coconut_case_s_7)]  #339 (line in Coconut source)
        if _coconut.isinstance(schema, RefSchema):  #340 (line in Coconut source)
            _coconut_case_name_0 = _coconut_sentinel  #340 (line in Coconut source)
            return [[fore(cyan, f"ref: {_coconut_case_name_0}"),],]  #340 (line in Coconut source)
        if _coconut.isinstance(schema, WithDefSchema):  #341 (line in Coconut source)
            defs = _coconut_sentinel  #341 (line in Coconut source)
            _coconut_case_s_8 = _coconut.data_fields_tuple(_coconut.fields_of(WithDefSchema)(schema))[1]  #341 (line in Coconut source)
            return [*(line for name, d in defs.items() for line in _defined(name, d)),  #342 (line in Coconut source)
                *([] if (isinstance)(_coconut_case_s_8, RefSchema) else jsonSchemaChunkLines(_coconut_case_s_8))]  #343 (line in Coconut source)


        raise _coconut.NotImplementedError  #316 (line in Coconut source)
else:  #316 (line in Coconut source)
    @_coconut_tco  #316 (line in Coconut source)
    @_coconut_match_params('1 schema', {"schema": 'JSONSchema', "return": 'T.List[T.List[_coconut.Union[Chunk, str]]]'})  #316 (line in Coconut source)
    def jsonSchemaChunkLines(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #316 (line in Coconut source)
        """
    jsonSchemaChunkLines :: JSONSchema -> [[Chunk]]
    """  #316 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #316 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #316 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #316 (line in Coconut source)
        if not TYPE_CHECKING:  #316 (line in Coconut source)
            _coconut_match_temp_10 = _coconut_match_temp_11 = _coconut_match_temp_12 = _coconut_match_temp_13 = _coconut_sentinel  #316 (line in Coconut source)
        if not _coconut_match_check_2:  #321 (line in Coconut source)
            if _coconut_match_args_len == 1:  #321 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0]  #321 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, AnySchema if TYPE_CHECKING or _coconut_type(AnySchema) is _coconut_type else _coconut_checkable(AnySchema)):  #321 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, AnySchema, 'AnySchema', 0)  # type: _coconut_matched_fields  #321 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #321 (line in Coconut source)
                        if not _coconut_match_kwargs:  #321 (line in Coconut source)
                            _coconut_match_check_2 = True  #321 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_15 is None:  #321 (line in Coconut source)
                        _coconut_match_check_2 = None  #321 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_14, AnySchema, 'AnySchema', 0, ())  #321 (line in Coconut source)
            if _coconut_match_check_2:  #321 (line in Coconut source)

                return [[fore(yellow, "<any>"),],]  #321 (line in Coconut source)

        if not _coconut_match_check_2:  #322 (line in Coconut source)
            if _coconut_match_args_len == 1:  #322 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #322 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, NullSchema if TYPE_CHECKING or _coconut_type(NullSchema) is _coconut_type else _coconut_checkable(NullSchema)):  #322 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, NullSchema, 'NullSchema', 0)  # type: _coconut_matched_fields  #322 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #322 (line in Coconut source)
                        if not _coconut_match_kwargs:  #322 (line in Coconut source)
                            _coconut_match_check_2 = True  #322 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_17 is None:  #322 (line in Coconut source)
                        _coconut_match_check_2 = None  #322 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_16, NullSchema, 'NullSchema', 0, ())  #322 (line in Coconut source)
            if _coconut_match_check_2:  #322 (line in Coconut source)

                return [[fore(yellow, "null"),],]  #322 (line in Coconut source)

        if not _coconut_match_check_2:  #323 (line in Coconut source)
            if _coconut_match_args_len == 1:  #323 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #323 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, BoolSchema if TYPE_CHECKING or _coconut_type(BoolSchema) is _coconut_type else _coconut_checkable(BoolSchema)):  #323 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_18, BoolSchema, 'BoolSchema', 0)  # type: _coconut_matched_fields  #323 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #323 (line in Coconut source)
                        if not _coconut_match_kwargs:  #323 (line in Coconut source)
                            _coconut_match_check_2 = True  #323 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_19 is None:  #323 (line in Coconut source)
                        _coconut_match_check_2 = None  #323 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_18, BoolSchema, 'BoolSchema', 0, ())  #323 (line in Coconut source)
            if _coconut_match_check_2:  #323 (line in Coconut source)

                return [[fore(yellow, "<boolean>"),],]  #323 (line in Coconut source)

        if not _coconut_match_check_2:  #324 (line in Coconut source)
            if _coconut_match_args_len == 1:  #324 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0]  #324 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, StringSchema if TYPE_CHECKING or _coconut_type(StringSchema) is _coconut_type else _coconut_checkable(StringSchema)):  #324 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_20, StringSchema, 'StringSchema', 1)  # type: _coconut_matched_fields  #324 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #324 (line in Coconut source)
                        _coconut_match_set_name_bounds = _coconut_match_temp_21[0]  #324 (line in Coconut source)
                        if not _coconut_match_kwargs:  #324 (line in Coconut source)
                            _coconut_match_check_2 = True  #324 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_21 is None:  #324 (line in Coconut source)
                        _coconut_match_check_2 = None  #324 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_20, StringSchema, 'StringSchema', 1, ())  #324 (line in Coconut source)
            if _coconut_match_check_2:  #324 (line in Coconut source)
                bounds = _coconut_match_set_name_bounds  #324 (line in Coconut source)

                return [[fore(yellow, "<string>"), *_string_bounds(bounds)],]  #324 (line in Coconut source)

        if not _coconut_match_check_2:  #325 (line in Coconut source)
            if _coconut_match_args_len == 1:  #325 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0]  #325 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, IntegerSchema if TYPE_CHECKING or _coconut_type(IntegerSchema) is _coconut_type else _coconut_checkable(IntegerSchema)):  #325 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_22, IntegerSchema, 'IntegerSchema', 1)  # type: _coconut_matched_fields  #325 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #325 (line in Coconut source)
                        _coconut_match_set_name_bounds = _coconut_match_temp_23[0]  #325 (line in Coconut source)
                        if not _coconut_match_kwargs:  #325 (line in Coconut source)
                            _coconut_match_check_2 = True  #325 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_23 is None:  #325 (line in Coconut source)
                        _coconut_match_check_2 = None  #325 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_22, IntegerSchema, 'IntegerSchema', 1, ())  #325 (line in Coconut source)
            if _coconut_match_check_2:  #325 (line in Coconut source)
                bounds = _coconut_match_set_name_bounds  #325 (line in Coconut source)

                return [[fore(yellow, "<integer>"), *_integer_bounds(bounds)],]  #325 (line in Coconut source)

        if not _coconut_match_check_2:  #326 (line in Coconut source)
            if _coconut_match_args_len == 1:  #326 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0]  #326 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, NumberSchema if TYPE_CHECKING or _coconut_type(NumberSchema) is _coconut_type else _coconut_checkable(NumberSchema)):  #326 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_24, NumberSchema, 'NumberSchema', 1)  # type: _coconut_matched_fields  #326 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #326 (line in Coconut source)
                        if not _coconut_match_kwargs:  #326 (line in Coconut source)
                            _coconut_match_check_2 = True  #326 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_25 is None:  #326 (line in Coconut source)
                        _coconut_match_check_2 = None  #326 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_24, NumberSchema, 'NumberSchema', 1, ())  #326 (line in Coconut source)
            if _coconut_match_check_2:  #326 (line in Coconut source)

                return [[fore(yellow, "<number>"),],]  #326 (line in Coconut source)

        if not _coconut_match_check_2:  #327 (line in Coconut source)
            if _coconut_match_args_len == 1:  #327 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0]  #327 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_26, ArraySchema if TYPE_CHECKING or _coconut_type(ArraySchema) is _coconut_type else _coconut_checkable(ArraySchema)):  #327 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_26, ArraySchema, 'ArraySchema', 1)  # type: _coconut_matched_fields  #327 (line in Coconut source)
                    if _coconut_match_temp_27 is not None:  #327 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_27[0]  #327 (line in Coconut source)
                        if not _coconut_match_kwargs:  #327 (line in Coconut source)
                            _coconut_match_check_2 = True  #327 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_27 is None:  #327 (line in Coconut source)
                        _coconut_match_check_2 = None  #327 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_26, ArraySchema, 'ArraySchema', 1, ())  #327 (line in Coconut source)
            if _coconut_match_check_2:  #327 (line in Coconut source)
                s = _coconut_match_set_name_s  #327 (line in Coconut source)

                return _coconut_tail_call_of(_after)(["- ",], jsonSchemaChunkLines(s))  #327 (line in Coconut source)

        if not _coconut_match_check_2:  #328 (line in Coconut source)
            if _coconut_match_args_len == 1:  #328 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0]  #328 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, MapSchema if TYPE_CHECKING or _coconut_type(MapSchema) is _coconut_type else _coconut_checkable(MapSchema)):  #328 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_28, MapSchema, 'MapSchema', 1)  # type: _coconut_matched_fields  #328 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #328 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_29[0]  #328 (line in Coconut source)
                        if not _coconut_match_kwargs:  #328 (line in Coconut source)
                            _coconut_match_check_2 = True  #328 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_29 is None:  #328 (line in Coconut source)
                        _coconut_match_check_2 = None  #328 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_28, MapSchema, 'MapSchema', 1, ())  #328 (line in Coconut source)
            if _coconut_match_check_2:  #328 (line in Coconut source)
                s = _coconut_match_set_name_s  #328 (line in Coconut source)

                return _coconut_tail_call_of(_after)(  #328 (line in Coconut source)
                    [fore(white, "<key>"), ": "], [[], *jsonSchemaChunkLines(s)])  #329 (line in Coconut source)

        if not _coconut_match_check_2:  #331 (line in Coconut source)
            if _coconut_match_args_len == 1:  #331 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0]  #331 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_30, ObjectSchema if TYPE_CHECKING or _coconut_type(ObjectSchema) is _coconut_type else _coconut_checkable(ObjectSchema)):  #331 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_30, ObjectSchema, 'ObjectSchema', 1)  # type: _coconut_matched_fields  #331 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #331 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_31[0]  #331 (line in Coconut source)
                        if not _coconut_match_kwargs:  #331 (line in Coconut source)
                            _coconut_match_check_2 = True  #331 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_31 is None:  #331 (line in Coconut source)
                        _coconut_match_check_2 = None  #331 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_30, ObjectSchema, 'ObjectSchema', 1, ())  #331 (line in Coconut source)
            if _coconut_match_check_2:  #331 (line in Coconut source)
                s = _coconut_match_set_name_s  #331 (line in Coconut source)

                return _coconut_tail_call_of(jsonObjectSchemaChunkLines)(s)  #331 (line in Coconut source)

        if not _coconut_match_check_2:  #332 (line in Coconut source)
            if _coconut_match_args_len == 1:  #332 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0]  #332 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_32, ValueSchema if TYPE_CHECKING or _coconut_type(ValueSchema) is _coconut_type else _coconut_checkable(ValueSchema)):  #332 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_fields(_coconut_match_temp_32, ValueSchema, 'ValueSchema', 1)  # type: _coconut_matched_fields  #332 (line in Coconut source)
                    if _coconut_match_temp_33 is not None:  #332 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_33[0]  #332 (line in Coconut source)
                        if not _coconut_match_kwargs:  #332 (line in Coconut source)
                            _coconut_match_check_2 = True  #332 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_33 is None:  #332 (line in Coconut source)
                        _coconut_match_check_2 = None  #332 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_32, ValueSchema, 'ValueSchema', 1, ())  #332 (line in Coconut source)
            if _coconut_match_check_2:  #332 (line in Coconut source)
                v = _coconut_match_set_name_v  #332 (line in Coconut source)

                return _coconut_tail_call_of(_value_lines)(v)  #332 (line in Coconut source)

        if not _coconut_match_check_2:  #333 (line in Coconut source)
            if not TYPE_CHECKING:  #333 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], AnyOfSchema if TYPE_CHECKING or _coconut_type(AnyOfSchema) is _coconut_type else _coconut_checkable(AnyOfSchema))) if _coconut_match_args_len == 1 else False  #333 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #333 (line in Coconut source)
                if _coconut_match_args_len == 1:  #333 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_args[0]  #333 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_34, AnyOfSchema if TYPE_CHECKING or _coconut_type(AnyOfSchema) is _coconut_type else _coconut_checkable(AnyOfSchema))):  #333 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_34, AnyOfSchema, 'AnyOfSchema', 1)  # type: _coconut_matched_fields  #333 (line in Coconut source)
                        if _coconut_match_temp_10 is not None:  #333 (line in Coconut source)
                            _coconut_match_temp_35 = _coconut_match_temp_10[0]  #333 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_35, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_35, _coconut.list) or _coconut.isinstance(_coconut_match_temp_35, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_35, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_35) == 2):  #333 (line in Coconut source)
                                _coconut_match_temp_36 = _coconut_match_temp_35[0]  #333 (line in Coconut source)
                                _coconut_match_set_name_s = _coconut_match_temp_35[1]  #333 (line in Coconut source)
                                if _coconut.isinstance(_coconut_match_temp_36, NullSchema if TYPE_CHECKING or _coconut_type(NullSchema) is _coconut_type else _coconut_checkable(NullSchema)):  #333 (line in Coconut source)
                                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_36, NullSchema, 'NullSchema', 0)  # type: _coconut_matched_fields  #333 (line in Coconut source)
                                    if _coconut_match_temp_11 is not None:  #333 (line in Coconut source)
                                        if not _coconut_match_kwargs:  #333 (line in Coconut source)
                                            _coconut_match_check_2 = True  #333 (line in Coconut source)
                                    elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #333 (line in Coconut source)
                                        _coconut_match_check_2 = None  #333 (line in Coconut source)
                                        _coconut_match_left_out_0 = (_coconut_match_temp_36, NullSchema, 'NullSchema', 0, ())  #333 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_10 is None:  #333 (line in Coconut source)
                            _coconut_match_check_2 = None  #333 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_34, AnyOfSchema, 'AnyOfSchema', 1, ())  #333 (line in Coconut source)
                if _coconut_match_check_2:  #333 (line in Coconut source)
                    s = _coconut_match_set_name_s  #333 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_35, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_35, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_35, _coconut.str_like_types)):  #333 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(AnyOfSchema((NullSchema(), s)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #333 (line in Coconut source)

                    return _coconut_tail_call_of(_or_null)(s)  #333 (line in Coconut source)

        if not _coconut_match_check_2:  #334 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #334 (line in Coconut source)
                if _coconut_match_args_len == 1:  #334 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_args[0]  #334 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_37, AnyOfSchema if TYPE_CHECKING or _coconut_type(AnyOfSchema) is _coconut_type else _coconut_checkable(AnyOfSchema))):  #334 (line in Coconut source)
                        _coconut_match_temp_38 = _coconut_match_fields(_coconut_match_temp_37, AnyOfSchema, 'AnyOfSchema', 1) if TYPE_CHECKING or _coconut_match_temp_10 is not _coconut_match_temp_37 else _coconut_match_temp_37  # type: _coconut_matched_fields  #334 (line in Coconut source)
                        if _coconut_match_temp_38 is not None:  #334 (line in Coconut source)
                            _coconut_match_temp_39 = _coconut_match_temp_38[0]  #334 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_39, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_39, _coconut.list) or _coconut.isinstance(_coconut_match_temp_39, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_39, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_39) == 2):  #334 (line in Coconut source)
                                _coconut_match_set_name_s = _coconut_match_temp_39[0]  #334 (line in Coconut source)
                                _coconut_match_temp_40 = _coconut_match_temp_39[1]  #334 (line in Coconut source)
                                if _coconut.isinstance(_coconut_match_temp_40, NullSchema if TYPE_CHECKING or _coconut_type(NullSchema) is _coconut_type else _coconut_checkable(NullSchema)):  #334 (line in Coconut source)
                                    _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_40, NullSchema, 'NullSchema', 0)  # type: _coconut_matched_fields  #334 (line in Coconut source)
                                    if _coconut_match_temp_13 is not None:  #334 (line in Coconut source)
                                        if not _coconut_match_kwargs:  #334 (line in Coconut source)
                                            _coconut_match_check_2 = True  #334 (line in Coconut source)
                                    elif not TYPE_CHECKING and _coconut_match_temp_13 is None:  #334 (line in Coconut source)
                                        _coconut_match_check_2 = None  #334 (line in Coconut source)
                                        _coconut_match_left_out_0 = (_coconut_match_temp_40, NullSchema, 'NullSchema', 0, ())  #334 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_38 is None:  #334 (line in Coconut source)
                            _coconut_match_check_2 = None  #334 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_37, AnyOfSchema, 'AnyOfSchema', 1, ())  #334 (line in Coconut source)
                if _coconut_match_check_2:  #334 (line in Coconut source)
                    s = _coconut_match_set_name_s  #334 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_39, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_39, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_39, _coconut.str_like_types)):  #334 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(AnyOfSchema((s, NullSchema())))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #334 (line in Coconut source)

                    return _coconut_tail_call_of(_or_null)(s)  #334 (line in Coconut source)

        if not _coconut_match_check_2:  #335 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #335 (line in Coconut source)
                if _coconut_match_args_len == 1:  #335 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_args[0]  #335 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_41, AnyOfSchema if TYPE_CHECKING or _coconut_type(AnyOfSchema) is _coconut_type else _coconut_checkable(AnyOfSchema))):  #335 (line in Coconut source)
                        _coconut_match_temp_42 = _coconut_match_fields(_coconut_match_temp_41, AnyOfSchema, 'AnyOfSchema', 1) if TYPE_CHECKING or _coconut_match_temp_10 is not _coconut_match_temp_41 else _coconut_match_temp_41  # type: _coconut_matched_fields  #335 (line in Coconut source)
                        if _coconut_match_temp_42 is not None:  #335 (line in Coconut source)
                            _coconut_match_set_name_ss = _coconut_match_temp_42[0]  #335 (line in Coconut source)
                            if not _coconut_match_kwargs:  #335 (line in Coconut source)
                                _coconut_match_check_2 = True  #335 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_42 is None:  #335 (line in Coconut source)
                            _coconut_match_check_2 = None  #335 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_41, AnyOfSchema, 'AnyOfSchema', 1, ())  #335 (line in Coconut source)
                if _coconut_match_check_2:  #335 (line in Coconut source)
                    ss = _coconut_match_set_name_ss  #335 (line in Coconut source)

                    return _coconut_tail_call_of(_choices)("any of", map(jsonSchemaChunkLines, ss))  #335 (line in Coconut source)

        if not _coconut_match_check_2:  #336 (line in Coconut source)
            if not TYPE_CHECKING:  #336 (line in Coconut source)
                _coconut_case_fact_1 = (_coconut.isinstance(_coconut_match_args[0], OneOfSchema if TYPE_CHECKING or _coconut_type(OneOfSchema) is _coconut_type else _coconut_checkable(OneOfSchema))) if _coconut_match_args_len == 1 else False  #336 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #336 (line in Coconut source)
                if _coconut_match_args_len == 1:  #336 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_args[0]  #336 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_43, OneOfSchema if TYPE_CHECKING or _coconut_type(OneOfSchema) is _coconut_type else _coconut_checkable(OneOfSchema))):  #336 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_43, OneOfSchema, 'OneOfSchema', 1)  # type: _coconut_matched_fields  #336 (line in Coconut source)
                        if _coconut_match_temp_12 is not None:  #336 (line in Coconut source)
                            _coconut_match_temp_44 = _coconut_match_temp_12[0]  #336 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_44, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_44, _coconut.list) or _coconut.isinstance(_coconut_match_temp_44, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_44, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_44) == 2):  #336 (line in Coconut source)
                                _coconut_match_temp_45 = _coconut_match_temp_44[0]  #336 (line in Coconut source)
                                _coconut_match_set_name_s = _coconut_match_temp_44[1]  #336 (line in Coconut source)
                                if (not TYPE_CHECKING and _coconut_match_temp_11 is _coconut_match_temp_45 or _coconut.isinstance(_coconut_match_temp_45, NullSchema if TYPE_CHECKING or _coconut_type(NullSchema) is _coconut_type else _coconut_checkable(NullSchema))):  #336 (line in Coconut source)
                                    _coconut_match_temp_46 = _coconut_match_fields(_coconut_match_temp_45, NullSchema, 'NullSchema', 0) if TYPE_CHECKING or _coconut_match_temp_11 is not _coconut_match_temp_45 else _coconut_match_temp_45  # type: _coconut_matched_fields  #336 (line in Coconut source)
                                    if _coconut_match_temp_46 is not None:  #336 (line in Coconut source)
                                        if not _coconut_match_kwargs:  #336 (line in Coconut source)
                                            _coconut_match_check_2 = True  #336 (line in Coconut source)
                                    elif not TYPE_CHECKING and _coconut_match_temp_46 is None:  #336 (line in Coconut source)
                                        _coconut_match_check_2 = None  #336 (line in Coconut source)
                                        _coconut_match_left_out_0 = (_coconut_match_temp_45, NullSchema, 'NullSchema', 0, ())  #336 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_12 is None:  #336 (line in Coconut source)
                            _coconut_match_check_2 = None  #336 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_43, OneOfSchema, 'OneOfSchema', 1, ())  #336 (line in Coconut source)
                if _coconut_match_check_2:  #336 (line in Coconut source)
                    s = _coconut_match_set_name_s  #336 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_44, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_44, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_44, _coconut.str_like_types)):  #336 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(OneOfSchema((NullSchema(), s)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #336 (line in Coconut source)

                    return _coconut_tail_call_of(_or_null)(s)  #336 (line in Coconut source)

        if not _coconut_match_check_2:  #337 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #337 (line in Coconut source)
                if _coconut_match_args_len == 1:  #337 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_args[0]  #337 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_47, OneOfSchema if TYPE_CHECKING or _coconut_type(OneOfSchema) is _coconut_type else _coconut_checkable(OneOfSchema))):  #337 (line in Coconut source)
                        _coconut_match_temp_48 = _coconut_match_fields(_coconut_match_temp_47, OneOfSchema, 'OneOfSchema', 1) if TYPE_CHECKING or _coconut_match_temp_12 is not _coconut_match_temp_47 else _coconut_match_temp_47  # type: _coconut_matched_fields  #337 (line in Coconut source)
                        if _coconut_match_temp_48 is not None:  #337 (line in Coconut source)
                            _coconut_match_temp_49 = _coconut_match_temp_48[0]  #337 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_49, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_49, _coconut.list) or _coconut.isinstance(_coconut_match_temp_49, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_49, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_49) == 2):  #337 (line in Coconut source)
                                _coconut_match_set_name_s = _coconut_match_temp_49[0]  #337 (line in Coconut source)
                                _coconut_match_temp_50 = _coconut_match_temp_49[1]  #337 (line in Coconut source)
                                if (not TYPE_CHECKING and _coconut_match_temp_13 is _coconut_match_temp_50 or _coconut.isinstance(_coconut_match_temp_50, NullSchema if TYPE_CHECKING or _coconut_type(NullSchema) is _coconut_type else _coconut_checkable(NullSchema))):  #337 (line in Coconut source)
                                    _coconut_match_temp_51 = _coconut_match_fields(_coconut_match_temp_50, NullSchema, 'NullSchema', 0) if TYPE_CHECKING or _coconut_match_temp_13 is not _coconut_match_temp_50 else _coconut_match_temp_50  # type: _coconut_matched_fields  #337 (line in Coconut source)
                                    if _coconut_match_temp_51 is not None:  #337 (line in Coconut source)
                                        if not _coconut_match_kwargs:  #337 (line in Coconut source)
                                            _coconut_match_check_2 = True  #337 (line in Coconut source)
                                    elif not TYPE_CHECKING and _coconut_match_temp_51 is None:  #337 (line in Coconut source)
                                        _coconut_match_check_2 = None  #337 (line in Coconut source)
                                        _coconut_match_left_out_0 = (_coconut_match_temp_50, NullSchema, 'NullSchema', 0, ())  #337 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_48 is None:  #337 (line in Coconut source)
                            _coconut_match_check_2 = None  #337 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_47, OneOfSchema, 'OneOfSchema', 1, ())  #337 (line in Coconut source)
                if _coconut_match_check_2:  #337 (line in Coconut source)
                    s = _coconut_match_set_name_s  #337 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_49, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_49, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_49, _coconut.str_like_types)):  #337 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(OneOfSchema((s, NullSchema())))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #337 (line in Coconut source)

                    return _coconut_tail_call_of(_or_null)(s)  #337 (line in Coconut source)

        if not _coconut_match_check_2:  #338 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #338 (line in Coconut source)
                if _coconut_match_args_len == 1:  #338 (line in Coconut source)
                    _coconut_match_temp_52 = _coconut_match_args[0]  #338 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_52, OneOfSchema if TYPE_CHECKING or _coconut_type(OneOfSchema) is _coconut_type else _coconut_checkable(OneOfSchema))):  #338 (line in Coconut source)
                        _coconut_match_temp_53 = _coconut_match_fields(_coconut_match_temp_52, OneOfSchema, 'OneOfSchema', 1) if TYPE_CHECKING or _coconut_match_temp_12 is not _coconut_match_temp_52 else _coconut_match_temp_52  # type: _coconut_matched_fields  #338 (line in Coconut source)
                        if _coconut_match_temp_53 is not None:  #338 (line in Coconut source)
                            _coconut_match_set_name_ss = _coconut_match_temp_53[0]  #338 (line in Coconut source)
                            if not _coconut_match_kwargs:  #338 (line in Coconut source)
                                _coconut_match_check_2 = True  #338 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_53 is None:  #338 (line in Coconut source)
                            _coconut_match_check_2 = None  #338 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_52, OneOfSchema, 'OneOfSchema', 1, ())  #338 (line in Coconut source)
                if _coconut_match_check_2:  #338 (line in Coconut source)
                    ss = _coconut_match_set_name_ss  #338 (line in Coconut source)

                    return _coconut_tail_call_of(_choices)("one of", map(jsonSchemaChunkLines, ss))  #338 (line in Coconut source)

        if not _coconut_match_check_2:  #339 (line in Coconut source)
            if _coconut_match_args_len == 1:  #339 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[0]  #339 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_54, CommentSchema if TYPE_CHECKING or _coconut_type(CommentSchema) is _coconut_type else _coconut_checkable(CommentSchema)):  #339 (line in Coconut source)
                    _coconut_match_temp_55 = _coconut_match_fields(_coconut_match_temp_54, CommentSchema, 'CommentSchema', 2)  # type: _coconut_matched_fields  #339 (line in Coconut source)
                    if _coconut_match_temp_55 is not None:  #339 (line in Coconut source)
                        _coconut_match_set_name_comment = _coconut_match_temp_55[0]  #339 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_55[1]  #339 (line in Coconut source)
                        if not _coconut_match_kwargs:  #339 (line in Coconut source)
                            _coconut_match_check_2 = True  #339 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_55 is None:  #339 (line in Coconut source)
                        _coconut_match_check_2 = None  #339 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_54, CommentSchema, 'CommentSchema', 2, ())  #339 (line in Coconut source)
            if _coconut_match_check_2:  #339 (line in Coconut source)
                comment = _coconut_match_set_name_comment  #339 (line in Coconut source)
                s = _coconut_match_set_name_s  #339 (line in Coconut source)

                return [*_doc_lines(comment), *jsonSchemaChunkLines(s)]  #339 (line in Coconut source)

        if not _coconut_match_check_2:  #340 (line in Coconut source)
            if _coconut_match_args_len == 1:  #340 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[0]  #340 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_56, RefSchema if TYPE_CHECKING or _coconut_type(RefSchema) is _coconut_type else _coconut_checkable(RefSchema)):  #340 (line in Coconut source)
                    _coconut_match_temp_57 = _coconut_match_fields(_coconut_match_temp_56, RefSchema, 'RefSchema', 1)  # type: _coconut_matched_fields  #340 (line in Coconut source)
                    if _coconut_match_temp_57 is not None:  #340 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_57[0]  #340 (line in Coconut source)
                        if not _coconut_match_kwargs:  #340 (line in Coconut source)
                            _coconut_match_check_2 = True  #340 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_57 is None:  #340 (line in Coconut source)
                        _coconut_match_check_2 = None  #340 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_56, RefSchema, 'RefSchema', 1, ())  #340 (line in Coconut source)
            if _coconut_match_check_2:  #340 (line in Coconut source)
                name = _coconut_match_set_name_name  #340 (line in Coconut source)

                return [[fore(cyan, f"ref: {name}"),],]  #340 (line in Coconut source)

        if not _coconut_match_check_2:  #341 (line in Coconut source)
            if _coconut_match_args_len == 1:  #341 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[0]  #341 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_58, WithDefSchema if TYPE_CHECKING or _coconut_type(WithDefSchema) is _coconut_type else _coconut_checkable(WithDefSchema)):  #341 (line in Coconut source)
                    _coconut_match_temp_59 = _coconut_match_fields(_coconut_match_temp_58, WithDefSchema, 'WithDefSchema', 2)  # type: _coconut_matched_fields  #341 (line in Coconut source)
                    if _coconut_match_temp_59 is not None:  #341 (line in Coconut source)
                        _coconut_match_set_name_defs = _coconut_match_temp_59[0]  #341 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_59[1]  #341 (line in Coconut source)
                        if not _coconut_match_kwargs:  #341 (line in Coconut source)
                            _coconut_match_check_2 = True  #341 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_59 is None:  #341 (line in Coconut source)
                        _coconut_match_check_2 = None  #341 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_58, WithDefSchema, 'WithDefSchema', 2, ())  #341 (line in Coconut source)
            if _coconut_match_check_2:  #341 (line in Coconut source)
                defs = _coconut_match_set_name_defs  #341 (line in Coconut source)
                s = _coconut_match_set_name_s  #341 (line in Coconut source)

                return [*(line for name, d in defs.items() for line in _defined(name, d)),  #342 (line in Coconut source)
                    *([] if (isinstance)(s, RefSchema) else jsonSchemaChunkLines(s))]  #343 (line in Coconut source)



        if not _coconut_match_check_2:  #316 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def jsonSchemaChunkLines', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_0)  #316 (line in Coconut source)




if TYPE_CHECKING:  #347 (line in Coconut source)
    def _string_bounds(bounds: StringBounds) -> _Line:  #347 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #347 (line in Coconut source)
            if _coconut.isinstance(bounds, _coconut.unhandled_data_type(StringBounds, 2)[0] or StringBounds):  #347 (line in Coconut source)
                pass  #347 (line in Coconut source)
            else:  #347 (line in Coconut source)
                _coconut.match_must_be_total(bounds)  #347 (line in Coconut source)
        _coconut_case_fields_23 = _coconut_match_fields(None, StringBounds, 'StringBounds', 2)  # type: _coconut_matched_fields  #349 (line in Coconut source)
        _coconut_case_fields_24 = _coconut_match_fields(None, StringBounds, 'StringBounds', 2)  # type: _coconut_matched_fields  #350 (line in Coconut source)
        _coconut_case_fields_25 = _coconut_match_fields(None, StringBounds, 'StringBounds', 2)  # type: _coconut_matched_fields  #351 (line in Coconut source)
        _coconut_case_fields_26 = _coconut_match_fields(None, StringBounds, 'StringBounds', 2)  # type: _coconut_matched_fields  #352 (line in Coconut source)
        if _coconut.isinstance(bounds, StringBounds) and _coconut.bool():  #349 (line in Coconut source)
            _coconut_case_item_9 = _coconut.data_fields_tuple(_coconut.fields_of(StringBounds)(bounds))[0]  #349 (line in Coconut source)
            assert _coconut_case_item_9 is None  #349 (line in Coconut source)
            _coconut_case_item_10 = _coconut.data_fields_tuple(_coconut.fields_of(StringBounds)(bounds))[1]  #349 (line in Coconut source)
            assert _coconut_case_item_10 is None  #349 (line in Coconut source)
            return []  #349 (line in Coconut source)
        if _coconut.isinstance(bounds, StringBounds) and _coconut.bool():  #350 (line in Coconut source)
            _coconut_case_lo_0 = _coconut_sentinel  #350 (line in Coconut source)
            _coconut_case_item_11 = _coconut.data_fields_tuple(_coconut.fields_of(StringBounds)(bounds))[1]  #350 (line in Coconut source)
            assert _coconut_case_item_11 is None  #350 (line in Coconut source)
            return [" # ", fore(green, f"at least {_coconut_case_lo_0} characters")]  #350 (line in Coconut source)
        if _coconut.isinstance(bounds, StringBounds) and _coconut.bool():  #351 (line in Coconut source)
            _coconut_case_hi_0 = _coconut_sentinel  #351 (line in Coconut source)
            _coconut_case_item_12 = _coconut.data_fields_tuple(_coconut.fields_of(StringBounds)(bounds))[0]  #351 (line in Coconut source)
            assert _coconut_case_item_12 is None  #351 (line in Coconut source)
            return [" # ", fore(green, f"at most {_coconut_case_hi_0} characters")]  #351 (line in Coconut source)
        if _coconut.isinstance(bounds, StringBounds):  #352 (line in Coconut source)
            _coconut_case_lo_1 = _coconut_case_hi_1 = _coconut_sentinel  #352 (line in Coconut source)
            return [" # ", fore(green, f"between {_coconut_case_lo_1} and {_coconut_case_hi_1} characters")]  #353 (line in Coconut source)


        raise _coconut.NotImplementedError  #347 (line in Coconut source)
else:  #347 (line in Coconut source)
    @_coconut_match_params('1 bounds', {"bounds": 'StringBounds', "return": '_Line'})  #347 (line in Coconut source)
    def _string_bounds(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #347 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #347 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #347 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #347 (line in Coconut source)
        if not TYPE_CHECKING:  #347 (line in Coconut source)
            _coconut_match_temp_60 = _coconut_sentinel  #347 (line in Coconut source)
        if not _coconut_match_check_3:  #349 (line in Coconut source)
            if not TYPE_CHECKING:  #349 (line in Coconut source)
                _coconut_case_fact_2 = (_coconut.isinstance(_coconut_match_args[0], StringBounds if TYPE_CHECKING or _coconut_type(StringBounds) is _coconut_type else _coconut_checkable(StringBounds))) if _coconut_match_args_len == 1 else False  #349 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_2:  #349 (line in Coconut source)
                if _coconut_match_args_len == 1:  #349 (line in Coconut source)
                    _coconut_match_temp_61 = _coconut_match_args[0]  #349 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_61, StringBounds if TYPE_CHECKING or _coconut_type(StringBounds) is _coconut_type else _coconut_checkable(StringBounds))):  #349 (line in Coconut source)
                        _coconut_match_temp_60 = _coconut_match_fields(_coconut_match_temp_61, StringBounds, 'StringBounds', 2)  # type: _coconut_matched_fields  #349 (line in Coconut source)
                        if (_coconut_match_temp_60 is not None) and (_coconut_match_temp_60[0] is None) and (_coconut_match_temp_60[1] is None):  #349 (line in Coconut source)
                            if not _coconut_match_kwargs:  #349 (line in Coconut source)
                                _coconut_match_check_3 = True  #349 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_60 is None:  #349 (line in Coconut source)
                            _coconut_match_check_3 = None  #349 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_61, StringBounds, 'StringBounds', 2, ())  #349 (line in Coconut source)
                if _coconut_match_check_3:  #349 (line in Coconut source)

                    return []  #349 (line in Coconut source)

        if not _coconut_match_check_3:  #350 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_2:  #350 (line in Coconut source)
                if _coconut_match_args_len == 1:  #350 (line in Coconut source)
                    _coconut_match_temp_62 = _coconut_match_args[0]  #350 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_62, StringBounds if TYPE_CHECKING or _coconut_type(StringBounds) is _coconut_type else _coconut_checkable(StringBounds))):  #350 (line in Coconut source)
                        _coconut_match_temp_63 = _coconut_match_fields(_coconut_match_temp_62, StringBounds, 'StringBounds', 2) if TYPE_CHECKING or _coconut_match_temp_60 is not _coconut_match_temp_62 else _coconut_match_temp_62  # type: _coconut_matched_fields  #350 (line in Coconut source)
                        if (_coconut_match_temp_63 is not None) and (_coconut_match_temp_63[1] is None):  #350 (line in Coconut source)
                            _coconut_match_set_name_lo = _coconut_match_temp_63[0]  #350 (line in Coconut source)
                            if not _coconut_match_kwargs:  #350 (line in Coconut source)
                                _coconut_match_check_3 = True  #350 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_63 is None:  #350 (line in Coconut source)
                            _coconut_match_check_3 = None  #350 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_62, StringBounds, 'StringBounds', 2, ())  #350 (line in Coconut source)
                if _coconut_match_check_3:  #350 (line in Coconut source)
                    lo = _coconut_match_set_name_lo  #350 (line in Coconut source)

                    return [" # ", fore(green, f"at least {lo} characters")]  #350 (line in Coconut source)

        if not _coconut_match_check_3:  #351 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_2:  #351 (line in Coconut source)
                if _coconut_match_args_len == 1:  #351 (line in Coconut source)
                    _coconut_match_temp_64 = _coconut_match_args[0]  #351 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_64, StringBounds if TYPE_CHECKING or _coconut_type(StringBounds) is _coconut_type else _coconut_checkable(StringBounds))):  #351 (line in Coconut source)
                        _coconut_match_temp_65 = _coconut_match_fields(_coconut_match_temp_64, StringBounds, 'StringBounds', 2) if TYPE_CHECKING or _coconut_match_temp_60 is not _coconut_match_temp_64 else _coconut_match_temp_64  # type: _coconut_matched_fields  #351 (line in Coconut source)
                        if (_coconut_match_temp_65 is not None) and (_coconut_match_temp_65[0] is None):  #351 (line in Coconut source)
                            _coconut_match_set_name_hi = _coconut_match_temp_65[1]  #351 (line in Coconut source)
                            if not _coconut_match_kwargs:  #351 (line in Coconut source)
                                _coconut_match_check_3 = True  #351 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_65 is None:  #351 (line in Coconut source)
                            _coconut_match_check_3 = None  #351 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_64, StringBounds, 'StringBounds', 2, ())  #351 (line in Coconut source)
                if _coconut_match_check_3:  #351 (line in Coconut source)
                    hi = _coconut_match_set_name_hi  #351 (line in Coconut source)

                    return [" # ", fore(green, f"at most {hi} characters")]  #351 (line in Coconut source)

        if not _coconut_match_check_3:  #352 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_2:  #352 (line in Coconut source)
                if _coconut_match_args_len == 1:  #352 (line in Coconut source)
                    _coconut_match_temp_66 = _coconut_match_args[0]  #352 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_66, StringBounds if TYPE_CHECKING or _coconut_type(StringBounds) is _coconut_type else _coconut_checkable(StringBounds))):  #352 (line in Coconut source)
                        _coconut_match_temp_67 = _coconut_match_fields(_coconut_match_temp_66, StringBounds, 'StringBounds', 2) if TYPE_CHECKING or _coconut_match_temp_60 is not _coconut_match_temp_66 else _coconut_match_temp_66  # type: _coconut_matched_fields  #352 (line in Coconut source)
                        if _coconut_match_temp_67 is not None:  #352 (line in Coconut source)
                            _coconut_match_set_name_lo = _coconut_match_temp_67[0]  #352 (line in Coconut source)
                            _coconut_match_set_name_hi = _coconut_match_temp_67[1]  #352 (line in Coconut source)
                            if not _coconut_match_kwargs:  #352 (line in Coconut source)
                                _coconut_match_check_3 = True  #352 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_67 is None:  #352 (line in Coconut source)
                            _coconut_match_check_3 = None  #352 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_66, StringBounds, 'StringBounds', 2, ())  #352 (line in Coconut source)
                if _coconut_match_check_3:  #352 (line in Coconut source)
                    lo = _coconut_match_set_name_lo  #352 (line in Coconut source)
                    hi = _coconut_match_set_name_hi  #352 (line in Coconut source)

                    return [" # ", fore(green, f"between {lo} and {hi} characters")]  #353 (line in Coconut source)



        if not _coconut_match_check_3:  #347 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _string_bounds', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_1)  #347 (line in Coconut source)




def _integer_bounds(bounds: Bounds[int]) -> _Line:  #357 (line in Coconut source)
    _coconut_case_match_to_3 = guessIntegerBoundsSymbolic(bounds)  #358 (line in Coconut source)
    if not TYPE_CHECKING:  #359 (line in Coconut source)
        _coconut_match_temp_68 = _coconut_sentinel  #359 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #359 (line in Coconut source)
    if TYPE_CHECKING:  #359 (line in Coconut source)
        _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #359 (line in Coconut source)
        _coconut_match_set_name_w = _coconut.unmatched  #359 (line in Coconut source)
        w = _coconut.unmatched  #359 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_3, BitUInt if TYPE_CHECKING or _coconut_type(BitUInt) is _coconut_type else _coconut_checkable(BitUInt)):  #359 (line in Coconut source)
        _coconut_match_temp_69 = _coconut_match_fields(_coconut_case_match_to_3, BitUInt, 'BitUInt', 1)  # type: _coconut_matched_fields  #359 (line in Coconut source)
        if _coconut_match_temp_69 is not None:  #359 (line in Coconut source)
            _coconut_match_set_name_w = _coconut_match_temp_69[0]  #359 (line in Coconut source)
            _coconut_case_match_check_3 = True  #359 (line in Coconut source)
    if _coconut_case_match_check_3:  #359 (line in Coconut source)
        w = _coconut_match_set_name_w  #359 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #359 (line in Coconut source)
        return [" # ", fore(green, f"{w} bit unsigned integer")]  #359 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #360 (line in Coconut source)
        if TYPE_CHECKING:  #360 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #360 (line in Coconut source)
            _coconut_match_set_name_w = _coconut.unmatched  #360 (line in Coconut source)
            w = _coconut.unmatched  #360 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, BitSInt if TYPE_CHECKING or _coconut_type(BitSInt) is _coconut_type else _coconut_checkable(BitSInt)):  #360 (line in Coconut source)
            _coconut_match_temp_70 = _coconut_match_fields(_coconut_case_match_to_3, BitSInt, 'BitSInt', 1)  # type: _coconut_matched_fields  #360 (line in Coconut source)
            if _coconut_match_temp_70 is not None:  #360 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_match_temp_70[0]  #360 (line in Coconut source)
                _coconut_case_match_check_3 = True  #360 (line in Coconut source)
        if _coconut_case_match_check_3:  #360 (line in Coconut source)
            w = _coconut_match_set_name_w  #360 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #360 (line in Coconut source)
            return [" # ", fore(green, f"{w} bit signed integer")]  #360 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #361 (line in Coconut source)
        if not TYPE_CHECKING:  #361 (line in Coconut source)
            _coconut_case_fact_3 = _coconut.isinstance(_coconut_case_match_to_3, OtherIntegerBounds if TYPE_CHECKING or _coconut_type(OtherIntegerBounds) is _coconut_type else _coconut_checkable(OtherIntegerBounds))  #361 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_3:  #361 (line in Coconut source)
            if TYPE_CHECKING:  #361 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #361 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_3, OtherIntegerBounds if TYPE_CHECKING or _coconut_type(OtherIntegerBounds) is _coconut_type else _coconut_checkable(OtherIntegerBounds))):  #361 (line in Coconut source)
                _coconut_match_temp_68 = _coconut_match_fields(_coconut_case_match_to_3, OtherIntegerBounds, 'OtherIntegerBounds', 2)  # type: _coconut_matched_fields  #361 (line in Coconut source)
                if (_coconut_match_temp_68 is not None) and (_coconut_match_temp_68[0] is None) and (_coconut_match_temp_68[1] is None):  #361 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #361 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #361 (line in Coconut source)
            return []  #361 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #362 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_3:  #362 (line in Coconut source)
            if TYPE_CHECKING:  #362 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #362 (line in Coconut source)
                _coconut_match_set_name_lo = _coconut.unmatched  #362 (line in Coconut source)
                lo = _coconut.unmatched  #362 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_3, OtherIntegerBounds if TYPE_CHECKING or _coconut_type(OtherIntegerBounds) is _coconut_type else _coconut_checkable(OtherIntegerBounds))):  #362 (line in Coconut source)
                _coconut_match_temp_71 = _coconut_match_fields(_coconut_case_match_to_3, OtherIntegerBounds, 'OtherIntegerBounds', 2) if TYPE_CHECKING or _coconut_match_temp_68 is not _coconut_case_match_to_3 else _coconut_case_match_to_3  # type: _coconut_matched_fields  #362 (line in Coconut source)
                if (_coconut_match_temp_71 is not None) and (_coconut_match_temp_71[1] is None):  #362 (line in Coconut source)
                    _coconut_match_set_name_lo = _coconut_match_temp_71[0]  #362 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #362 (line in Coconut source)
            if _coconut_case_match_check_3:  #362 (line in Coconut source)
                lo = _coconut_match_set_name_lo  #362 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #362 (line in Coconut source)
            return [" # ", fore(green, _symbol(lo)), " or more"]  #363 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #365 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_3:  #365 (line in Coconut source)
            if TYPE_CHECKING:  #365 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #365 (line in Coconut source)
                _coconut_match_set_name_hi = _coconut.unmatched  #365 (line in Coconut source)
                hi = _coconut.unmatched  #365 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_3, OtherIntegerBounds if TYPE_CHECKING or _coconut_type(OtherIntegerBounds) is _coconut_type else _coconut_checkable(OtherIntegerBounds))):  #365 (line in Coconut source)
                _coconut_match_temp_72 = _coconut_match_fields(_coconut_case_match_to_3, OtherIntegerBounds, 'OtherIntegerBounds', 2) if TYPE_CHECKING or _coconut_match_temp_68 is not _coconut_case_match_to_3 else _coconut_case_match_to_3  # type: _coconut_matched_fields  #365 (line in Coconut source)
                if (_coconut_match_temp_72 is not None) and (_coconut_match_temp_72[0] is None):  #365 (line in Coconut source)
                    _coconut_match_set_name_hi = _coconut_match_temp_72[1]  #365 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #365 (line in Coconut source)
            if _coconut_case_match_check_3:  #365 (line in Coconut source)
                hi = _coconut_match_set_name_hi  #365 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #365 (line in Coconut source)
            return [" # ", fore(green, _symbol(hi)), " or less"]  #366 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #368 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_3:  #368 (line in Coconut source)
            if TYPE_CHECKING:  #368 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #368 (line in Coconut source)
                _coconut_match_set_name_lo = _coconut.unmatched  #368 (line in Coconut source)
                _coconut_match_set_name_hi = _coconut.unmatched  #368 (line in Coconut source)
                lo = _coconut.unmatched  #368 (line in Coconut source)
                hi = _coconut.unmatched  #368 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_3, OtherIntegerBounds if TYPE_CHECKING or _coconut_type(OtherIntegerBounds) is _coconut_type else _coconut_checkable(OtherIntegerBounds))):  #368 (line in Coconut source)
                _coconut_match_temp_73 = _coconut_match_fields(_coconut_case_match_to_3, OtherIntegerBounds, 'OtherIntegerBounds', 2) if TYPE_CHECKING or _coconut_match_temp_68 is not _coconut_case_match_to_3 else _coconut_case_match_to_3  # type: _coconut_matched_fields  #368 (line in Coconut source)
                if _coconut_match_temp_73 is not None:  #368 (line in Coconut source)
                    _coconut_match_set_name_lo = _coconut_match_temp_73[0]  #368 (line in Coconut source)
                    _coconut_match_set_name_hi = _coconut_match_temp_73[1]  #368 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #368 (line in Coconut source)
            if _coconut_case_match_check_3:  #368 (line in Coconut source)
                lo = _coconut_match_set_name_lo  #368 (line in Coconut source)
                hi = _coconut_match_set_name_hi  #368 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #368 (line in Coconut source)
            return [" # between ", fore(green, _symbol(lo)), " and ", fore(green, _symbol(hi))]  #369 (line in Coconut source)


    if _coconut_case_match_check_3 is False:  #358 (line in Coconut source)
        if TYPE_CHECKING:  #358 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #358 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(BitUInt, 1)[0] or BitUInt) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(BitSInt, 1)[0] or BitSInt) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(OtherIntegerBounds, 2)[0] or OtherIntegerBounds):  #358 (line in Coconut source)
                _coconut.match_already_handled()  #358 (line in Coconut source)
            else:  #358 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_3)  #358 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_3)  #358 (line in Coconut source)

    raise _coconut_MatchError('match guessIntegerBoundsSymbolic(bounds):', _coconut_case_match_to_3)  #358 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_integer_bounds)  #357 (line in Coconut source)


if TYPE_CHECKING:  #373 (line in Coconut source)
    def _symbol(n: IntegerSymbolic) -> str:  #373 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #373 (line in Coconut source)
            if _coconut.isinstance(n, _coconut.unhandled_data_type(Zero, 0)[0] or Zero) or _coconut.isinstance(n, _coconut.unhandled_data_type(PowerOf2, 1)[0] or PowerOf2) or _coconut.isinstance(n, _coconut.unhandled_data_type(PowerOf2MinusOne, 1)[0] or PowerOf2MinusOne) or _coconut.isinstance(n, _coconut.unhandled_data_type(MinusPowerOf2, 1)[0] or MinusPowerOf2) or _coconut.isinstance(n, _coconut.unhandled_data_type(MinusPowerOf2MinusOne, 1)[0] or MinusPowerOf2MinusOne) or _coconut.isinstance(n, _coconut.unhandled_data_type(OtherInteger, 1)[0] or OtherInteger):  #373 (line in Coconut source)
                pass  #373 (line in Coconut source)
            else:  #373 (line in Coconut source)
                _coconut.match_must_be_total(n)  #373 (line in Coconut source)
        _coconut_case_fields_27 = _coconut_match_fields(None, Zero, 'Zero', 0)  # type: _coconut_matched_fields  #375 (line in Coconut source)
        _coconut_case_fields_28 = _coconut_match_fields(None, PowerOf2, 'PowerOf2', 1)  # type: _coconut_matched_fields  #376 (line in Coconut source)
        _coconut_case_fields_29 = _coconut_match_fields(None, PowerOf2MinusOne, 'PowerOf2MinusOne', 1)  # type: _coconut_matched_fields  #377 (line in Coconut source)
        _coconut_case_fields_30 = _coconut_match_fields(None, MinusPowerOf2, 'MinusPowerOf2', 1)  # type: _coconut_matched_fields  #378 (line in Coconut source)
        _coconut_case_fields_31 = _coconut_match_fields(None, MinusPowerOf2MinusOne, 'MinusPowerOf2MinusOne', 1)  # type: _coconut_matched_fields  #379 (line in Coconut source)
        _coconut_case_fields_32 = _coconut_match_fields(None, OtherInteger, 'OtherInteger', 1)  # type: _coconut_matched_fields  #380 (line in Coconut source)
        _coconut_case_instance_7 = _coconut.instance_of(Zero, _coconut.typing.cast(Zero, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #375 (line in Coconut source)
        if _coconut.is_instance(n, _coconut_case_instance_7):  #375 (line in Coconut source)
            return "0"  #375 (line in Coconut source)
        if _coconut.isinstance(n, PowerOf2):  #376 (line in Coconut source)
            _coconut_case_w_0 = _coconut.data_fields_tuple(_coconut.fields_of(PowerOf2)(n))[0]  #376 (line in Coconut source)
            return f"2^{_coconut_case_w_0}"  #376 (line in Coconut source)
        if _coconut.isinstance(n, PowerOf2MinusOne):  #377 (line in Coconut source)
            _coconut_case_w_1 = _coconut.data_fields_tuple(_coconut.fields_of(PowerOf2MinusOne)(n))[0]  #377 (line in Coconut source)
            return f"2^{_coconut_case_w_1}-1"  #377 (line in Coconut source)
        if _coconut.isinstance(n, MinusPowerOf2):  #378 (line in Coconut source)
            _coconut_case_w_2 = _coconut.data_fields_tuple(_coconut.fields_of(MinusPowerOf2)(n))[0]  #378 (line in Coconut source)
            return f"-2^{_coconut_case_w_2}"  #378 (line in Coconut source)
        if _coconut.isinstance(n, MinusPowerOf2MinusOne):  #379 (line in Coconut source)
            _coconut_case_w_3 = _coconut.data_fields_tuple(_coconut.fields_of(MinusPowerOf2MinusOne)(n))[0]  #379 (line in Coconut source)
            return f"- (2^{_coconut_case_w_3}-1)"  #379 (line in Coconut source)
        if _coconut.isinstance(n, OtherInteger):  #380 (line in Coconut source)
            _coconut_case_n_0 = _coconut.data_fields_tuple(_coconut.fields_of(OtherInteger)(n))[0]  #380 (line in Coconut source)
            return str(_coconut_case_n_0)  #380 (line in Coconut source)


        raise _coconut.NotImplementedError  #373 (line in Coconut source)
else:  #373 (line in Coconut source)
    @_coconut_match_params('1 n', {"n": 'IntegerSymbolic', "return": 'str'})  #373 (line in Coconut source)
    def _symbol(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #373 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #373 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #373 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #373 (line in Coconut source)
        if not _coconut_match_check_4:  #375 (line in Coconut source)
            if _coconut_match_args_len == 1:  #375 (line in Coconut source)
                _coconut_match_temp_74 = _coconut_match_args[0]  #375 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_74, Zero if TYPE_CHECKING or _coconut_type(Zero) is _coconut_type else _coconut_checkable(Zero)):  #375 (line in Coconut source)
                    _coconut_match_temp_75 = _coconut_match_fields(_coconut_match_temp_74, Zero, 'Zero', 0)  # type: _coconut_matched_fields  #375 (line in Coconut source)
                    if _coconut_match_temp_75 is not None:  #375 (line in Coconut source)
                        if not _coconut_match_kwargs:  #375 (line in Coconut source)
                            _coconut_match_check_4 = True  #375 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_75 is None:  #375 (line in Coconut source)
                        _coconut_match_check_4 = None  #375 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_74, Zero, 'Zero', 0, ())  #375 (line in Coconut source)
            if _coconut_match_check_4:  #375 (line in Coconut source)

                return "0"  #375 (line in Coconut source)

        if not _coconut_match_check_4:  #376 (line in Coconut source)
            if _coconut_match_args_len == 1:  #376 (line in Coconut source)
                _coconut_match_temp_76 = _coconut_match_args[0]  #376 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_76, PowerOf2 if TYPE_CHECKING or _coconut_type(PowerOf2) is _coconut_type else _coconut_checkable(PowerOf2)):  #376 (line in Coconut source)
                    _coconut_match_temp_77 = _coconut_match_fields(_coconut_match_temp_76, PowerOf2, 'PowerOf2', 1)  # type: _coconut_matched_fields  #376 (line in Coconut source)
                    if _coconut_match_temp_77 is not None:  #376 (line in Coconut source)
                        _coconut_match_set_name_w = _coconut_match_temp_77[0]  #376 (line in Coconut source)
                        if not _coconut_match_kwargs:  #376 (line in Coconut source)
                            _coconut_match_check_4 = True  #376 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_77 is None:  #376 (line in Coconut source)
                        _coconut_match_check_4 = None  #376 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_76, PowerOf2, 'PowerOf2', 1, ())  #376 (line in Coconut source)
            if _coconut_match_check_4:  #376 (line in Coconut source)
                w = _coconut_match_set_name_w  #376 (line in Coconut source)

                return f"2^{w}"  #376 (line in Coconut source)

        if not _coconut_match_check_4:  #377 (line in Coconut source)
            if _coconut_match_args_len == 1:  #377 (line in Coconut source)
                _coconut_match_temp_78 = _coconut_match_args[0]  #377 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_78, PowerOf2MinusOne if TYPE_CHECKING or _coconut_type(PowerOf2MinusOne) is _coconut_type else _coconut_checkable(PowerOf2MinusOne)):  #377 (line in Coconut source)
                    _coconut_match_temp_79 = _coconut_match_fields(_coconut_match_temp_78, PowerOf2MinusOne, 'PowerOf2MinusOne', 1)  # type: _coconut_matched_fields  #377 (line in Coconut source)
                    if _coconut_match_temp_79 is not None:  #377 (line in Coconut source)
                        _coconut_match_set_name_w = _coconut_match_temp_79[0]  #377 (line in Coconut source)
                        if not _coconut_match_kwargs:  #377 (line in Coconut source)
                            _coconut_match_check_4 = True  #377 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_79 is None:  #377 (line in Coconut source)
                        _coconut_match_check_4 = None  #377 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_78, PowerOf2MinusOne, 'PowerOf2MinusOne', 1, ())  #377 (line in Coconut source)
            if _coconut_match_check_4:  #377 (line in Coconut source)
                w = _coconut_match_set_name_w  #377 (line in Coconut source)

                return f"2^{w}-1"  #377 (line in Coconut source)

        if not _coconut_match_check_4:  #378 (line in Coconut source)
            if _coconut_match_args_len == 1:  #378 (line in Coconut source)
                _coconut_match_temp_80 = _coconut_match_args[0]  #378 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_80, MinusPowerOf2 if TYPE_CHECKING or _coconut_type(MinusPowerOf2) is _coconut_type else _coconut_checkable(MinusPowerOf2)):  #378 (line in Coconut source)
                    _coconut_match_temp_81 = _coconut_match_fields(_coconut_match_temp_80, MinusPowerOf2, 'MinusPowerOf2', 1)  # type: _coconut_matched_fields  #378 (line in Coconut source)
                    if _coconut_match_temp_81 is not None:  #378 (line in Coconut source)
                        _coconut_match_set_name_w = _coconut_match_temp_81[0]  #378 (line in Coconut source)
                        if not _coconut_match_kwargs:  #378 (line in Coconut source)
                            _coconut_match_check_4 = True  #378 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_81 is None:  #378 (line in Coconut source)
                        _coconut_match_check_4 = None  #378 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_80, MinusPowerOf2, 'MinusPowerOf2', 1, ())  #378 (line in Coconut source)
            if _coconut_match_check_4:  #378 (line in Coconut source)
                w = _coconut_match_set_name_w  #378 (line in Coconut source)

                return f"-2^{w}"  #378 (line in Coconut source)

        if not _coconut_match_check_4:  #379 (line in Coconut source)
            if _coconut_match_args_len == 1:  #379 (line in Coconut source)
                _coconut_match_temp_82 = _coconut_match_args[0]  #379 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_82, MinusPowerOf2MinusOne if TYPE_CHECKING or _coconut_type(MinusPowerOf2MinusOne) is _coconut_type else _coconut_checkable(MinusPowerOf2MinusOne)):  #379 (line in Coconut source)
                    _coconut_match_temp_83 = _coconut_match_fields(_coconut_match_temp_82, MinusPowerOf2MinusOne, 'MinusPowerOf2MinusOne', 1)  # type: _coconut_matched_fields  #379 (line in Coconut source)
                    if _coconut_match_temp_83 is not None:  #379 (line in Coconut source)
                        _coconut_match_set_name_w = _coconut_match_temp_83[0]  #379 (line in Coconut source)
                        if not _coconut_match_kwargs:  #379 (line in Coconut source)
                            _coconut_match_check_4 = True  #379 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_83 is None:  #379 (line in Coconut source)
                        _coconut_match_check_4 = None  #379 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_82, MinusPowerOf2MinusOne, 'MinusPowerOf2MinusOne', 1, ())  #379 (line in Coconut source)
            if _coconut_match_check_4:  #379 (line in Coconut source)
                w = _coconut_match_set_name_w  #379 (line in Coconut source)

                return f"- (2^{w}-1)"  #379 (line in Coconut source)

        if not _coconut_match_check_4:  #380 (line in Coconut source)
            if _coconut_match_args_len == 1:  #380 (line in Coconut source)
                _coconut_match_temp_84 = _coconut_match_args[0]  #380 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_84, OtherInteger if TYPE_CHECKING or _coconut_type(OtherInteger) is _coconut_type else _coconut_checkable(OtherInteger)):  #380 (line in Coconut source)
                    _coconut_match_temp_85 = _coconut_match_fields(_coconut_match_temp_84, OtherInteger, 'OtherInteger', 1)  # type: _coconut_matched_fields  #380 (line in Coconut source)
                    if _coconut_match_temp_85 is not None:  #380 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_85[0]  #380 (line in Coconut source)
                        if not _coconut_match_kwargs:  #380 (line in Coconut source)
                            _coconut_match_check_4 = True  #380 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_85 is None:  #380 (line in Coconut source)
                        _coconut_match_check_4 = None  #380 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_84, OtherInteger, 'OtherInteger', 1, ())  #380 (line in Coconut source)
            if _coconut_match_check_4:  #380 (line in Coconut source)
                n = _coconut_match_set_name_n  #380 (line in Coconut source)

                return str(n)  #380 (line in Coconut source)



        if not _coconut_match_check_4:  #373 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _symbol', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_4 is None and _coconut_match_left_out_2)  #373 (line in Coconut source)




if TYPE_CHECKING:  #383 (line in Coconut source)
    @_coconut_tco  #383 (line in Coconut source)
    def jsonObjectSchemaChunkLines(schema: AnyObjectSchema) -> T.List[T.List[_coconut.Union[Chunk, str]]]:  #383 (line in Coconut source)
        """
    jsonObjectSchemaChunkLines :: ObjectSchema -> [[Chunk]]
    """  #383 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #383 (line in Coconut source)
            if _coconut.isinstance(schema, _coconut.unhandled_data_type(ObjectAnySchema, 0)[0] or ObjectAnySchema) or _coconut.isinstance(schema, _coconut.unhandled_data_type(ObjectKeySchema, 4)[0] or ObjectKeySchema) or _coconut.isinstance(schema, _coconut.unhandled_data_type(ObjectAllOfSchema, 1)[0] or ObjectAllOfSchema) or _coconut.isinstance(schema, _coconut.unhandled_data_type(ObjectAnyOfSchema, 1)[0] or ObjectAnyOfSchema) or _coconut.isinstance(schema, _coconut.unhandled_data_type(ObjectOneOfSchema, 1)[0] or ObjectOneOfSchema):  #383 (line in Coconut source)
                pass  #383 (line in Coconut source)
            else:  #383 (line in Coconut source)
                _coconut.match_must_be_total(schema)  #383 (line in Coconut source)
        _coconut_case_fields_33 = _coconut_match_fields(None, ObjectAnySchema, 'ObjectAnySchema', 0)  # type: _coconut_matched_fields  #388 (line in Coconut source)
        _coconut_case_fields_34 = _coconut_match_fields(None, ObjectKeySchema, 'ObjectKeySchema', 4)  # type: _coconut_matched_fields  #389 (line in Coconut source)
        _coconut_case_fields_35 = _coconut_match_fields(None, ObjectAllOfSchema, 'ObjectAllOfSchema', 1)  # type: _coconut_matched_fields  #398 (line in Coconut source)
        _coconut_case_fields_36 = _coconut_match_fields(None, ObjectAnyOfSchema, 'ObjectAnyOfSchema', 1)  # type: _coconut_matched_fields  #401 (line in Coconut source)
        _coconut_case_fields_37 = _coconut_match_fields(None, ObjectOneOfSchema, 'ObjectOneOfSchema', 1)  # type: _coconut_matched_fields  #402 (line in Coconut source)
        _coconut_case_instance_8 = _coconut.instance_of(ObjectAnySchema, _coconut.typing.cast(ObjectAnySchema, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #388 (line in Coconut source)
        if _coconut.is_instance(schema, _coconut_case_instance_8):  #388 (line in Coconut source)
            return [["<object>",],]  #388 (line in Coconut source)
        if _coconut.isinstance(schema, ObjectKeySchema):  #389 (line in Coconut source)
            key = _coconut.data_fields_tuple(_coconut.fields_of(ObjectKeySchema)(schema))[0]  #389 (line in Coconut source)
            requirement = _coconut.data_fields_tuple(_coconut.fields_of(ObjectKeySchema)(schema))[1]  #389 (line in Coconut source)
            _coconut_case_s_9 = _coconut.data_fields_tuple(_coconut.fields_of(ObjectKeySchema)(schema))[2]  #389 (line in Coconut source)
            doc = _coconut.data_fields_tuple(_coconut.fields_of(ObjectKeySchema)(schema))[3]  #389 (line in Coconut source)
            return _after(  #389 (line in Coconut source)
                [fore(white, key), ": "], [  #390 (line in Coconut source)
                    ["# ", _requirement(requirement)],  #392 (line in Coconut source)
                    *_default_lines(requirement),  #393 (line in Coconut source)
                    *_doc_lines(("" if doc is None else doc)),  #394 (line in Coconut source)
                    *jsonSchemaChunkLines(_coconut_case_s_9)])  #395 (line in Coconut source)
        if _coconut.isinstance(schema, ObjectAllOfSchema):  #398 (line in Coconut source)
            _coconut_case_ss_2 = _coconut.data_fields_tuple(_coconut.fields_of(ObjectAllOfSchema)(schema))[0]  #398 (line in Coconut source)
            return [line for s in _coconut_case_ss_2 for line in jsonObjectSchemaChunkLines(s)]  #399 (line in Coconut source)
        if _coconut.isinstance(schema, ObjectAnyOfSchema):  #401 (line in Coconut source)
            _coconut_case_ss_3 = _coconut.data_fields_tuple(_coconut.fields_of(ObjectAnyOfSchema)(schema))[0]  #401 (line in Coconut source)
            return _choices("any of", map(jsonObjectSchemaChunkLines, _coconut_case_ss_3))  #401 (line in Coconut source)
        if _coconut.isinstance(schema, ObjectOneOfSchema):  #402 (line in Coconut source)
            _coconut_case_ss_4 = _coconut.data_fields_tuple(_coconut.fields_of(ObjectOneOfSchema)(schema))[0]  #402 (line in Coconut source)
            return _choices("one of", map(jsonObjectSchemaChunkLines, _coconut_case_ss_4))  #402 (line in Coconut source)


        raise _coconut.NotImplementedError  #383 (line in Coconut source)
else:  #383 (line in Coconut source)
    @_coconut_tco  #383 (line in Coconut source)
    @_coconut_match_params('1 schema', {"schema": 'AnyObjectSchema', "return": 'T.List[T.List[_coconut.Union[Chunk, str]]]'})  #383 (line in Coconut source)
    def jsonObjectSchemaChunkLines(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #383 (line in Coconut source)
        """
    jsonObjectSchemaChunkLines :: ObjectSchema -> [[Chunk]]
    """  #383 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #383 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #383 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #383 (line in Coconut source)
        if not _coconut_match_check_5:  #388 (line in Coconut source)
            if _coconut_match_args_len == 1:  #388 (line in Coconut source)
                _coconut_match_temp_86 = _coconut_match_args[0]  #388 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_86, ObjectAnySchema if TYPE_CHECKING or _coconut_type(ObjectAnySchema) is _coconut_type else _coconut_checkable(ObjectAnySchema)):  #388 (line in Coconut source)
                    _coconut_match_temp_87 = _coconut_match_fields(_coconut_match_temp_86, ObjectAnySchema, 'ObjectAnySchema', 0)  # type: _coconut_matched_fields  #388 (line in Coconut source)
                    if _coconut_match_temp_87 is not None:  #388 (line in Coconut source)
                        if not _coconut_match_kwargs:  #388 (line in Coconut source)
                            _coconut_match_check_5 = True  #388 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_87 is None:  #388 (line in Coconut source)
                        _coconut_match_check_5 = None  #388 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_86, ObjectAnySchema, 'ObjectAnySchema', 0, ())  #388 (line in Coconut source)
            if _coconut_match_check_5:  #388 (line in Coconut source)

                return [["<object>",],]  #388 (line in Coconut source)

        if not _coconut_match_check_5:  #389 (line in Coconut source)
            if _coconut_match_args_len == 1:  #389 (line in Coconut source)
                _coconut_match_temp_88 = _coconut_match_args[0]  #389 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_88, ObjectKeySchema if TYPE_CHECKING or _coconut_type(ObjectKeySchema) is _coconut_type else _coconut_checkable(ObjectKeySchema)):  #389 (line in Coconut source)
                    _coconut_match_temp_89 = _coconut_match_fields(_coconut_match_temp_88, ObjectKeySchema, 'ObjectKeySchema', 4)  # type: _coconut_matched_fields  #389 (line in Coconut source)
                    if _coconut_match_temp_89 is not None:  #389 (line in Coconut source)
                        _coconut_match_set_name_key = _coconut_match_temp_89[0]  #389 (line in Coconut source)
                        _coconut_match_set_name_requirement = _coconut_match_temp_89[1]  #389 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_89[2]  #389 (line in Coconut source)
                        _coconut_match_set_name_doc = _coconut_match_temp_89[3]  #389 (line in Coconut source)
                        if not _coconut_match_kwargs:  #389 (line in Coconut source)
                            _coconut_match_check_5 = True  #389 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_89 is None:  #389 (line in Coconut source)
                        _coconut_match_check_5 = None  #389 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_88, ObjectKeySchema, 'ObjectKeySchema', 4, ())  #389 (line in Coconut source)
            if _coconut_match_check_5:  #389 (line in Coconut source)
                key = _coconut_match_set_name_key  #389 (line in Coconut source)
                requirement = _coconut_match_set_name_requirement  #389 (line in Coconut source)
                s = _coconut_match_set_name_s  #389 (line in Coconut source)
                doc = _coconut_match_set_name_doc  #389 (line in Coconut source)

                return _coconut_tail_call_of(_after)(  #389 (line in Coconut source)
                    [fore(white, key), ": "], [  #390 (line in Coconut source)
                        ["# ", _requirement(requirement)],  #392 (line in Coconut source)
                        *_default_lines(requirement),  #393 (line in Coconut source)
                        *_doc_lines(("" if doc is None else doc)),  #394 (line in Coconut source)
                        *jsonSchemaChunkLines(s)])  #395 (line in Coconut source)

        if not _coconut_match_check_5:  #398 (line in Coconut source)
            if _coconut_match_args_len == 1:  #398 (line in Coconut source)
                _coconut_match_temp_90 = _coconut_match_args[0]  #398 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_90, ObjectAllOfSchema if TYPE_CHECKING or _coconut_type(ObjectAllOfSchema) is _coconut_type else _coconut_checkable(ObjectAllOfSchema)):  #398 (line in Coconut source)
                    _coconut_match_temp_91 = _coconut_match_fields(_coconut_match_temp_90, ObjectAllOfSchema, 'ObjectAllOfSchema', 1)  # type: _coconut_matched_fields  #398 (line in Coconut source)
                    if _coconut_match_temp_91 is not None:  #398 (line in Coconut source)
                        _coconut_match_set_name_ss = _coconut_match_temp_91[0]  #398 (line in Coconut source)
                        if not _coconut_match_kwargs:  #398 (line in Coconut source)
                            _coconut_match_check_5 = True  #398 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_91 is None:  #398 (line in Coconut source)
                        _coconut_match_check_5 = None  #398 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_90, ObjectAllOfSchema, 'ObjectAllOfSchema', 1, ())  #398 (line in Coconut source)
            if _coconut_match_check_5:  #398 (line in Coconut source)
                ss = _coconut_match_set_name_ss  #398 (line in Coconut source)

                return [line for s in ss for line in jsonObjectSchemaChunkLines(s)]  #399 (line in Coconut source)

        if not _coconut_match_check_5:  #401 (line in Coconut source)
            if _coconut_match_args_len == 1:  #401 (line in Coconut source)
                _coconut_match_temp_92 = _coconut_match_args[0]  #401 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_92, ObjectAnyOfSchema if TYPE_CHECKING or _coconut_type(ObjectAnyOfSchema) is _coconut_type else _coconut_checkable(ObjectAnyOfSchema)):  #401 (line in Coconut source)
                    _coconut_match_temp_93 = _coconut_match_fields(_coconut_match_temp_92, ObjectAnyOfSchema, 'ObjectAnyOfSchema', 1)  # type: _coconut_matched_fields  #401 (line in Coconut source)
                    if _coconut_match_temp_93 is not None:  #401 (line in Coconut source)
                        _coconut_match_set_name_ss = _coconut_match_temp_93[0]  #401 (line in Coconut source)
                        if not _coconut_match_kwargs:  #401 (line in Coconut source)
                            _coconut_match_check_5 = True  #401 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_93 is None:  #401 (line in Coconut source)
                        _coconut_match_check_5 = None  #401 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_92, ObjectAnyOfSchema, 'ObjectAnyOfSchema', 1, ())  #401 (line in Coconut source)
            if _coconut_match_check_5:  #401 (line in Coconut source)
                ss = _coconut_match_set_name_ss  #401 (line in Coconut source)

                return _coconut_tail_call_of(_choices)("any of", map(jsonObjectSchemaChunkLines, ss))  #401 (line in Coconut source)

        if not _coconut_match_check_5:  #402 (line in Coconut source)
            if _coconut_match_args_len == 1:  #402 (line in Coconut source)
                _coconut_match_temp_94 = _coconut_match_args[0]  #402 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_94, ObjectOneOfSchema if TYPE_CHECKING or _coconut_type(ObjectOneOfSchema) is _coconut_type else _coconut_checkable(ObjectOneOfSchema)):  #402 (line in Coconut source)
                    _coconut_match_temp_95 = _coconut_match_fields(_coconut_match_temp_94, ObjectOneOfSchema, 'ObjectOneOfSchema', 1)  # type: _coconut_matched_fields  #402 (line in Coconut source)
                    if _coconut_match_temp_95 is not None:  #402 (line in Coconut source)
                        _coconut_match_set_name_ss = _coconut_match_temp_95[0]  #402 (line in Coconut source)
                        if not _coconut_match_kwargs:  #402 (line in Coconut source)
                            _coconut_match_check_5 = True  #402 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_95 is None:  #402 (line in Coconut source)
                        _coconut_match_check_5 = None  #402 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_94, ObjectOneOfSchema, 'ObjectOneOfSchema', 1, ())  #402 (line in Coconut source)
            if _coconut_match_check_5:  #402 (line in Coconut source)
                ss = _coconut_match_set_name_ss  #402 (line in Coconut source)

                return _coconut_tail_call_of(_choices)("one of", map(jsonObjectSchemaChunkLines, ss))  #402 (line in Coconut source)



        if not _coconut_match_check_5:  #383 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def jsonObjectSchemaChunkLines', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_5 is None and _coconut_match_left_out_3)  #383 (line in Coconut source)




if TYPE_CHECKING:  #405 (line in Coconut source)
    @_coconut_tco  #405 (line in Coconut source)
    def _requirement(requirement: KeyRequirement) -> Chunk:  #405 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_4() -> None:  #405 (line in Coconut source)
            if _coconut.isinstance(requirement, _coconut.unhandled_data_type(Required, 0)[0] or Required) or _coconut.isinstance(requirement, _coconut.unhandled_data_type(Optional, 1)[0] or Optional):  #405 (line in Coconut source)
                pass  #405 (line in Coconut source)
            else:  #405 (line in Coconut source)
                _coconut.match_must_be_total(requirement)  #405 (line in Coconut source)
        _coconut_case_fields_38 = _coconut_match_fields(None, Required, 'Required', 0)  # type: _coconut_matched_fields  #407 (line in Coconut source)
        _coconut_case_fields_39 = _coconut_match_fields(None, Optional, 'Optional', 1)  # type: _coconut_matched_fields  #408 (line in Coconut source)
        _coconut_case_instance_9 = _coconut.instance_of(Required, _coconut.typing.cast(Required, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #407 (line in Coconut source)
        if _coconut.is_instance(requirement, _coconut_case_instance_9):  #407 (line in Coconut source)
            return fore(red, "required")  #407 (line in Coconut source)
        if _coconut.isinstance(requirement, Optional):  #408 (line in Coconut source)
            return fore(blue, "optional")  #408 (line in Coconut source)


        raise _coconut.NotImplementedError  #405 (line in Coconut source)
else:  #405 (line in Coconut source)
    @_coconut_tco  #405 (line in Coconut source)
    @_coconut_match_params('1 requirement', {"requirement": 'KeyRequirement', "return": 'Chunk'})  #405 (line in Coconut source)
    def _requirement(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #405 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #405 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #405 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #405 (line in Coconut source)
        if not _coconut_match_check_6:  #407 (line in Coconut source)
            if _coconut_match_args_len == 1:  #407 (line in Coconut source)
                _coconut_match_temp_96 = _coconut_match_args[0]  #407 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_96, Required if TYPE_CHECKING or _coconut_type(Required) is _coconut_type else _coconut_checkable(Required)):  #407 (line in Coconut source)
                    _coconut_match_temp_97 = _coconut_match_fields(_coconut_match_temp_96, Required, 'Required', 0)  # type: _coconut_matched_fields  #407 (line in Coconut source)
                    if _coconut_match_temp_97 is not None:  #407 (line in Coconut source)
                        if not _coconut_match_kwargs:  #407 (line in Coconut source)
                            _coconut_match_check_6 = True  #407 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_97 is None:  #407 (line in Coconut source)
                        _coconut_match_check_6 = None  #407 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_96, Required, 'Required', 0, ())  #407 (line in Coconut source)
            if _coconut_match_check_6:  #407 (line in Coconut source)

                return _coconut_tail_call_of(fore)(red, "required")  #407 (line in Coconut source)

        if not _coconut_match_check_6:  #408 (line in Coconut source)
            if _coconut_match_args_len == 1:  #408 (line in Coconut source)
                _coconut_match_temp_98 = _coconut_match_args[0]  #408 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_98, Optional if TYPE_CHECKING or _coconut_type(Optional) is _coconut_type else _coconut_checkable(Optional)):  #408 (line in Coconut source)
                    _coconut_match_temp_99 = _coconut_match_fields(_coconut_match_temp_98, Optional, 'Optional', 1)  # type: _coconut_matched_fields  #408 (line in Coconut source)
                    if _coconut_match_temp_99 is not None:  #408 (line in Coconut source)
                        if not _coconut_match_kwargs:  #408 (line in Coconut source)
                            _coconut_match_check_6 = True  #408 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_99 is None:  #408 (line in Coconut source)
                        _coconut_match_check_6 = None  #408 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_98, Optional, 'Optional', 1, ())  #408 (line in Coconut source)
            if _coconut_match_check_6:  #408 (line in Coconut source)

                return _coconut_tail_call_of(fore)(blue, "optional")  #408 (line in Coconut source)



        if not _coconut_match_check_6:  #405 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _requirement', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_6 is None and _coconut_match_left_out_4)  #405 (line in Coconut source)




if TYPE_CHECKING:  #411 (line in Coconut source)
    def _default_lines(requirement: KeyRequirement) -> _Lines:  #411 (line in Coconut source)

        _coconut_case_fields_40 = _coconut_match_fields(None, Optional, 'Optional', 1)  # type: _coconut_matched_fields  #413 (line in Coconut source)
        if _coconut.isinstance(requirement, Optional):  #413 (line in Coconut source)
            default = _coconut.data_fields_tuple(_coconut.fields_of(Optional)(requirement))[0]  #413 (line in Coconut source)
            if default is not None:  #413 (line in Coconut source)
                _coconut_where_lines_0 = _value_lines(default)  #420 (line in Coconut source)
                return ([["# default: ", fore(magenta, T.cast(str, _coconut_where_lines_0[0][0]))],] if len(_coconut_where_lines_0) == 1  #414 (line in Coconut source)
                    else [  #415 (line in Coconut source)
                        ["# default: ",],  #416 (line in Coconut source)
                        *(["#   ", fore(magenta, T.cast(str, line))] for (line,) in _coconut_where_lines_0)])  #417 (line in Coconut source)

        return []  #421 (line in Coconut source)


else:  #411 (line in Coconut source)
    @_coconut_match_params('1 requirement', {"requirement": 'KeyRequirement', "return": '_Lines'})  #411 (line in Coconut source)
    def _default_lines(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #411 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #411 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #411 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #411 (line in Coconut source)
        if not _coconut_match_check_7:  #413 (line in Coconut source)
            if _coconut_match_args_len == 1:  #413 (line in Coconut source)
                _coconut_match_temp_100 = _coconut_match_args[0]  #413 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_100, Optional if TYPE_CHECKING or _coconut_type(Optional) is _coconut_type else _coconut_checkable(Optional)):  #413 (line in Coconut source)
                    _coconut_match_temp_101 = _coconut_match_fields(_coconut_match_temp_100, Optional, 'Optional', 1)  # type: _coconut_matched_fields  #413 (line in Coconut source)
                    if _coconut_match_temp_101 is not None:  #413 (line in Coconut source)
                        _coconut_match_set_name_default = _coconut_match_temp_101[0]  #413 (line in Coconut source)
                        if not _coconut_match_kwargs:  #413 (line in Coconut source)
                            _coconut_match_check_7 = True  #413 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_101 is None:  #413 (line in Coconut source)
                        _coconut_match_check_7 = None  #413 (line in Coconut source)
                        _coconut_match_left_out_5 = (_coconut_match_temp_100, Optional, 'Optional', 1, ())  #413 (line in Coconut source)
            if _coconut_match_check_7:  #413 (line in Coconut source)
                default = _coconut_match_set_name_default  #413 (line in Coconut source)
                if default is not None:  #413 (line in Coconut source)

                    _coconut_where_lines_0 = _value_lines(default)  #420 (line in Coconut source)
                    return ([["# default: ", fore(magenta, T.cast(str, _coconut_where_lines_0[0][0]))],] if len(_coconut_where_lines_0) == 1  #414 (line in Coconut source)
                        else [  #415 (line in Coconut source)
                            ["# default: ",],  #416 (line in Coconut source)
                            *(["#   ", fore(magenta, T.cast(str, line))] for (line,) in _coconut_where_lines_0)])  #417 (line in Coconut source)

                else:  #413 (line in Coconut source)
                    _coconut_match_check_7 = False  #413 (line in Coconut source)

        if not _coconut_match_check_7:  #421 (line in Coconut source)
            if _coconut_match_args_len == 1:  #421 (line in Coconut source)
                if not _coconut_match_kwargs:  #421 (line in Coconut source)
                    _coconut_match_check_7 = True  #421 (line in Coconut source)
            if _coconut_match_check_7:  #421 (line in Coconut source)

                return []  #421 (line in Coconut source)



        if not _coconut_match_check_7:  #411 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _default_lines', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_7 is None and _coconut_match_left_out_5)  #411 (line in Coconut source)




__all__ = [  #424 (line in Coconut source)
    "eitherDecodeYamlViaCodec",  #425 (line in Coconut source)
    "encodeYamlViaCodec",  #426 (line in Coconut source)
    "jsonObjectSchemaChunkLines",  #427 (line in Coconut source)
    "jsonObjectSchemaChunks",  #428 (line in Coconut source)
    "jsonSchemaChunkLines",  #429 (line in Coconut source)
    "jsonSchemaChunks",  #430 (line in Coconut source)
    "objectSchemaChunksVia",  #431 (line in Coconut source)
    "objectSchemaChunksViaCodec",  #432 (line in Coconut source)
    "readFirstYamlConfigFile",  #433 (line in Coconut source)
    "readYamlConfigFile",  #434 (line in Coconut source)
    "renderColouredObjectSchemaVia",  #435 (line in Coconut source)
    "renderColouredObjectSchemaViaCodec",  #436 (line in Coconut source)
    "renderColouredSchemaVia",  #437 (line in Coconut source)
    "renderColouredSchemaViaCodec",  #438 (line in Coconut source)
    "renderPlainObjectSchemaVia",  #439 (line in Coconut source)
    "renderPlainObjectSchemaViaCodec",  #440 (line in Coconut source)
    "renderPlainSchemaVia",  #441 (line in Coconut source)
    "renderPlainSchemaViaCodec",  #442 (line in Coconut source)
    "schemaChunksVia",  #443 (line in Coconut source)
    "schemaChunksViaCodec",  #444 (line in Coconut source)
    "toYamlVia",  #445 (line in Coconut source)
    "toYamlViaCodec"]  #446 (line in Coconut source)
