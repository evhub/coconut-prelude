#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5dcb14a9

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/tests/test_autodocodec.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests of Autodocodec, a port of the autodocodec packages."""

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



if TYPE_CHECKING:  #3 (line in Coconut source)
    import typing as T  #3 (line in Coconut source)
else:  #3 (line in Coconut source)
    try:  #3 (line in Coconut source)
        T = _coconut.typing  #3 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #3 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #3 (line in Coconut source)

import pytest  #5 (line in Coconut source)

from prelude.base.types import Either  #7 (line in Coconut source)
from prelude.base.types import GT  #7 (line in Coconut source)
from prelude.base.types import Just  #7 (line in Coconut source)
from prelude.base.types import Left  #7 (line in Coconut source)
from prelude.base.types import Maybe  #7 (line in Coconut source)
from prelude.base.types import nothing  #7 (line in Coconut source)
from prelude.base.types import Ordering  #7 (line in Coconut source)
from prelude.base.types import Right  #7 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Autodocodec")  # NOQA (all of it is tested)  #8 (line in Coconut source)
from prelude.Autodocodec import *  # NOQA (all of it is tested)  #8 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (all of it is tested)  #8 (line in Coconut source)
from prelude.Autodocodec import _coconut_op_U3d_U2e  #9 (line in Coconut source)
from prelude.Autodocodec import _coconut_op_U3c_U3f_U3e  #9 (line in Coconut source)
from prelude.Autodocodec import _coconut_op_U3c_U3f_U3f_U3e  #9 (line in Coconut source)
from prelude.Autodocodec.OpenAPI import declareNamedSchemaVia  #10 (line in Coconut source)
from prelude.Autodocodec.Schema import AnyObjectSchema  #11 (line in Coconut source)
from prelude.Autodocodec.Schema import AnySchema  #11 (line in Coconut source)
from prelude.Autodocodec.Schema import BoolSchema  #11 (line in Coconut source)
from prelude.Autodocodec.Schema import CommentSchema  #11 (line in Coconut source)
from prelude.Autodocodec.Schema import jsonObjectSchemaViaCodec  #11 (line in Coconut source)
from prelude.Autodocodec.Schema import JSONSchema  #11 (line in Coconut source)
from prelude.Autodocodec.Schema import jsonSchemaVia  #11 (line in Coconut source)
from prelude.Autodocodec.Schema import jsonSchemaViaCodec  #11 (line in Coconut source)
from prelude.Autodocodec.Schema import NullSchema  #11 (line in Coconut source)
from prelude.Autodocodec.Schema import ObjectAllOfSchema  #11 (line in Coconut source)
from prelude.Autodocodec.Schema import ObjectKeySchema  #11 (line in Coconut source)
from prelude.Autodocodec.Schema import OneOfSchema  #11 (line in Coconut source)
from prelude.Autodocodec.Schema import Optional  #11 (line in Coconut source)
from prelude.Autodocodec.Schema import RefSchema  #11 (line in Coconut source)
from prelude.Autodocodec.Schema import Required  #11 (line in Coconut source)
from prelude.Autodocodec.Schema import StringSchema  #11 (line in Coconut source)
from prelude.Autodocodec.Schema import validateAccordingTo  #11 (line in Coconut source)
from prelude.Autodocodec.Schema import validateObjectAccordingTo  #11 (line in Coconut source)
from prelude.Autodocodec.Schema import WithDefSchema  #11 (line in Coconut source)
from prelude.Autodocodec.Yaml import eitherDecodeYamlViaCodec  #32 (line in Coconut source)
from prelude.Autodocodec.Yaml import encodeYamlViaCodec  #32 (line in Coconut source)
from prelude.Autodocodec.Yaml import readFirstYamlConfigFile  #32 (line in Coconut source)
from prelude.Autodocodec.Yaml import readYamlConfigFile  #32 (line in Coconut source)
from prelude.Autodocodec.Yaml import renderColouredSchemaViaCodec  #32 (line in Coconut source)
from prelude.Autodocodec.Yaml import renderPlainObjectSchemaViaCodec  #32 (line in Coconut source)
from prelude.Autodocodec.Yaml import renderPlainSchemaVia  #32 (line in Coconut source)
from prelude.Autodocodec.Yaml import renderPlainSchemaViaCodec  #32 (line in Coconut source)
from prelude.Data.Aeson import Array  #42 (line in Coconut source)
from prelude.Data.Aeson import Bool  #42 (line in Coconut source)
from prelude.Data.Aeson import decode as aeson_decode  #42 (line in Coconut source)
from prelude.Data.Aeson import eitherDecode  #42 (line in Coconut source)
from prelude.Data.Aeson import encode  #42 (line in Coconut source)
from prelude.Data.Aeson import Null  #42 (line in Coconut source)
from prelude.Data.Aeson import Number  #42 (line in Coconut source)
from prelude.Data.Aeson import Object  #42 (line in Coconut source)
from prelude.Data.Aeson import String  #42 (line in Coconut source)
from prelude.Data.Aeson import toJSON  #42 (line in Coconut source)
from prelude.Data.DList import DList  #54 (line in Coconut source)
from prelude.Data.Int import Int16  #55 (line in Coconut source)
from prelude.Data.List.NonEmpty import NonEmpty  #56 (line in Coconut source)
from prelude.Data.OpenApi import Ref  #57 (line in Coconut source)
from prelude.Data.OpenApi import toSchema  #57 (line in Coconut source)
from prelude.Data.OpenApi.Declare import runDeclare  #58 (line in Coconut source)
from prelude.Data.OpenApi.Schema.Validation import validateJSON  #59 (line in Coconut source)
from prelude.Data.Scientific import Scientific  #60 (line in Coconut source)
from prelude.Data.Sequence import fromList as seq_from_list  #61 (line in Coconut source)
from prelude.Data.Sequence import Seq  #61 (line in Coconut source)
from prelude.Data.Time import Day  #62 (line in Coconut source)
from prelude.Data.Time import NominalDiffTime  #62 (line in Coconut source)
from prelude.Data.Time import secondsToNominalDiffTime  #62 (line in Coconut source)
from prelude.Data.Time import UTCTime  #62 (line in Coconut source)
from prelude.Data.Word import Word8  #63 (line in Coconut source)
from prelude.Numeric.Natural import Natural  #64 (line in Coconut source)
from prelude.Test.QuickCheck import assertProperty  #65 (line in Coconut source)
from prelude.Test.QuickCheck import forAll  #65 (line in Coconut source)
from prelude.Test.QuickCheck import arbitrary  #66 (line in Coconut source)
from prelude.base.io import unIO  #67 (line in Coconut source)
from prelude.tests.helpers import raised  #68 (line in Coconut source)


@deriving(Autodocodec)  #71 (line in Coconut source)
class Example(_coconut.NamedTuple("Example", [("text", 'str'), ("bool_", 'bool'), ("requiredMaybe", 'Maybe[str]'), ("optional", 'Maybe[str]'), ("optionalOrNull", 'Maybe[str]'), ("withDefault", 'str'), ("withNullDefault", 'str'), ("single", '_coconut.typing.Sequence[str]'), ("fruit", 'str')])):  #72 (line in Coconut source)
    """(what autodocodec's own tests use)"""  #83 (line in Coconut source)

    __slots__ = ()  #72 (line in Coconut source)
    _coconut_is_data = True  #72 (line in Coconut source)
    __match_args__ = ('text', 'bool_', 'requiredMaybe', 'optional', 'optionalOrNull', 'withDefault', 'withNullDefault', 'single', 'fruit')  #72 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #72 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #72 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #72 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #72 (line in Coconut source)
    def __eq__(self, other):  #72 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #72 (line in Coconut source)
    def __hash__(self):  #72 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #72 (line in Coconut source)
    if not TYPE_CHECKING:  #72 (line in Coconut source)
        text: str  #72 (line in Coconut source)
        bool_: bool  #72 (line in Coconut source)
        requiredMaybe: Maybe[str]  #72 (line in Coconut source)
        optional: Maybe[str]  #72 (line in Coconut source)
        optionalOrNull: Maybe[str]  #72 (line in Coconut source)
        withDefault: str  #72 (line in Coconut source)
        withNullDefault: str  #72 (line in Coconut source)
        single: _coconut.typing.Sequence[str]  #72 (line in Coconut source)
        fruit: str  #72 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #72 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #72 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #72 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #72 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #72 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text, bool_, requiredMaybe, optional, optionalOrNull, withDefault, withNullDefault, single, fruit,) = _coconut.data_field_getters(9)  #72 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #72 (line in Coconut source)

    @staticmethod  #85 (line in Coconut source)
    @_coconut_tco  #86 (line in Coconut source)
    def __codec__() -> JSONCodec[Example]:  #86 (line in Coconut source)
        _coconut_type_expr_0 = lambda: not TYPE_CHECKING and Maybe[str]  #90 (line in Coconut source)
        return _coconut_tail_call_of(object)("Example", record(  #86 (line in Coconut source)
            Example,  #87 (line in Coconut source)
            requiredField("text", str, "a text"),  #88 (line in Coconut source)
            requiredField("bool", bool, "a bool"),  #89 (line in Coconut source)
            requiredField("maybe", _coconut.Annotated['Maybe[str]', _coconut_type_expr_0], "a maybe text"),  #90 (line in Coconut source)
            optionalField("optional", str, "an optional text"),  #91 (line in Coconut source)
            optionalFieldOrNull("optional-or-null", str, "an optional-or-null text"),  #92 (line in Coconut source)
            optionalFieldWithDefault(  #93 (line in Coconut source)
                "optional-with-default", str, "foobar", "an optional text with a default"),  #94 (line in Coconut source)
            optionalFieldOrNullWithDefault("optional-with-null-default", str, "foobar"),  #96 (line in Coconut source)
            optionalFieldWithOmittedDefaultWith(  #97 (line in Coconut source)
                "single-or-list",  #98 (line in Coconut source)
                singleOrListCodec(textCodec), [],  #99 (line in Coconut source)
                "an optional list that can also be specified as a single element"),  #101 (line in Coconut source)
            requiredFieldWith(  #103 (line in Coconut source)
                "fruit",  #104 (line in Coconut source)
                stringConstCodec([("Apple", "apple"), ("Orange", "orange")]),  #105 (line in Coconut source)
                "fruit!!")))  #106 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text', 'bool_', 'requiredMaybe', 'optional', 'optionalOrNull', 'withDefault', 'withNullDefault', 'single', 'fruit'))  #86 (line in Coconut source)

full = Example("t", True, Just("m"), Just("o"), nothing, "d", "foobar", ["one",], "Apple")  #111 (line in Coconut source)


def test_writing_an_object():  #114 (line in Coconut source)
    assert encodeJSONViaCodec(full) == (  #115 (line in Coconut source)
        b'{"text":"t","bool":true,"maybe":"m","optional":"o","optional-with-default":"d",'  #116 (line in Coconut source)
        + b'"optional-with-null-default":null,"single-or-list":"one","fruit":"apple"}')  #117 (line in Coconut source)
    assert encode(full._replace(single=[], optional=nothing, fruit="Orange")) == (  #119 (line in Coconut source)
        b'{"text":"t","bool":true,"maybe":"m","optional-with-default":"d",'  #120 (line in Coconut source)
        + b'"optional-with-null-default":null,"fruit":"orange"}')  #121 (line in Coconut source)



def test_reading_an_object():  #125 (line in Coconut source)
    assert eitherDecode(Example, encode(full)) == Right(full)  #126 (line in Coconut source)
    least = b'{"text": "", "bool": false, "maybe": null, "fruit": "orange"}'  #127 (line in Coconut source)
    assert eitherDecodeJSONViaCodec(Example, least) == Right(  #128 (line in Coconut source)
        Example("", False, nothing, nothing, nothing, "foobar", "foobar", [], "Orange"))  #129 (line in Coconut source)
    assert eitherDecodeJSONViaCodec(Example, least[:-1] + b', "optional-or-null": null}') == (  #131 (line in Coconut source)
        eitherDecodeJSONViaCodec(Example, least))  #132 (line in Coconut source)
    assert aeson_decode(Example, least[:-1] + b', "optional": null}') == nothing  #134 (line in Coconut source)



_coconut_type_expr_1 = lambda: not TYPE_CHECKING and NonEmpty[int]  #137 (line in Coconut source)
_coconut_type_expr_2 = lambda: not TYPE_CHECKING and Maybe[bool]  #137 (line in Coconut source)
@pytest.mark.parametrize("tp, text, message", [(  #137 (line in Coconut source)
        Example,  #139 (line in Coconut source)
        "[]",  #140 (line in Coconut source)
        "Error in $: parsing Example failed, expected Object, but encountered Array"),  #141 (line in Coconut source)
    (Example, "{}", 'Error in $: key "text" not found'), (  #143 (line in Coconut source)
        Example,  #145 (line in Coconut source)
        '{"text": 1}',  #146 (line in Coconut source)
        "Error in $.text: parsing Text failed, expected String, but encountered Number"),  #147 (line in Coconut source)
    (Word8, "256", "Error in $: Number 256 is bigger than the upper bound 255"),  #149 (line in Coconut source)
    (Word8, "-1", "Error in $: Number -1 is smaller than the lower bound 0"),  #150 (line in Coconut source)
    (int, "1.5", "Error in $: Number was not integer: 1.5"), (  #151 (line in Coconut source)
        int,  #153 (line in Coconut source)
        "1e5000",  #154 (line in Coconut source)
        "Error in $: Number 1.0e5000 is bigger than the upper bound 1.0e1024"), (  #155 (line in Coconut source)
        list[int],  #158 (line in Coconut source)
        '[1, "x"]',  #159 (line in Coconut source)
        "Error in $[1]: parsing Integer failed, expected Number, but encountered String"), (  #160 (line in Coconut source)
        dict[str, bool],  #163 (line in Coconut source)
        '{"a": {}}',  #164 (line in Coconut source)
        "Error in $.a: parsing Bool failed, expected Bool, but encountered Object"), (_coconut.Annotated['NonEmpty[int]', _coconut_type_expr_1],  #165 (line in Coconut source)
        "[]",  #169 (line in Coconut source)
        "Error in $: Expected a nonempty list, but got an empty list."), (_coconut.Annotated['Maybe[bool]', _coconut_type_expr_2]  #170 (line in Coconut source)
    , "1", (  #172 (line in Coconut source)
        "Error in $:   Previous branch failure: Error in $: expected Null, but encountered Number\n"  #173 (line in Coconut source)
        + "parsing Bool failed, expected Bool, but encountered Number")),  #174 (line in Coconut source)
    (int, "[", None)])  #176 (line in Coconut source)
def test_what_is_wrong(tp, text, message):  #178 (line in Coconut source)
    wrong = eitherDecodeJSONViaCodec(tp, text)  #179 (line in Coconut source)
    assert (isinstance)(wrong, Left)  #180 (line in Coconut source)
    assert message is None or wrong.x.replace("$: \n", "$: ") == message  #181 (line in Coconut source)



_coconut_type_expr_3 = lambda: not TYPE_CHECKING and _coconut.typing.Optional[int]  #184 (line in Coconut source)
_coconut_type_expr_4 = lambda: not TYPE_CHECKING and _coconut.typing.Optional[int]  #184 (line in Coconut source)
_coconut_type_expr_5 = lambda: not TYPE_CHECKING and _coconut.typing.Union[int, bool, str]  #184 (line in Coconut source)
_coconut_type_expr_6 = lambda: not TYPE_CHECKING and _coconut.typing.Union[int, bool, str]  #184 (line in Coconut source)
_coconut_type_expr_7 = lambda: not TYPE_CHECKING and _coconut.typing.Union[int, bool, str]  #184 (line in Coconut source)
_coconut_type_expr_8 = lambda: not TYPE_CHECKING and Maybe[int]  #184 (line in Coconut source)
_coconut_type_expr_9 = lambda: not TYPE_CHECKING and Maybe[int]  #184 (line in Coconut source)
_coconut_type_expr_10 = lambda: not TYPE_CHECKING and Either[int, str]  #184 (line in Coconut source)
_coconut_type_expr_11 = lambda: not TYPE_CHECKING and Either[int, str]  #184 (line in Coconut source)
_coconut_type_expr_12 = lambda: not TYPE_CHECKING and frozenset[int]  #184 (line in Coconut source)
_coconut_type_expr_13 = lambda: not TYPE_CHECKING and Seq[int]  #184 (line in Coconut source)
_coconut_type_expr_14 = lambda: not TYPE_CHECKING and NonEmpty[int]  #184 (line in Coconut source)
_coconut_type_expr_15 = lambda: not TYPE_CHECKING and DList[int]  #184 (line in Coconut source)
_coconut_type_expr_16 = lambda: not TYPE_CHECKING and frozendict[str, int]  #184 (line in Coconut source)
_coconut_type_expr_17 = lambda: not TYPE_CHECKING and T.Any  #184 (line in Coconut source)
@pytest.mark.parametrize("tp, x, written", [  #184 (line in Coconut source)
    (bool, True, Bool(True)),  #185 (line in Coconut source)
    (int, -5, Number(-5)),  #186 (line in Coconut source)
    (str, "é", String("é")),  #187 (line in Coconut source)
    (float, 1.5, Number(1.5)),  #188 (line in Coconut source)
    (Scientific, Scientific(1, 400), Number(Scientific(1, 400))),  #189 (line in Coconut source)
    (Natural, Natural(5), Number(5)),  #190 (line in Coconut source)
    (Int16, Int16(-5), Number(-5)),  #191 (line in Coconut source)
    (type(None), None, Null()),  #192 (line in Coconut source)
    (_coconut.Annotated['_coconut.typing.Optional[int]', _coconut_type_expr_3], None, Null()),  #193 (line in Coconut source)
    (_coconut.Annotated['_coconut.typing.Optional[int]', _coconut_type_expr_4], 1, Number(1)),  #194 (line in Coconut source)
    (_coconut.Annotated['_coconut.typing.Union[int, bool, str]', _coconut_type_expr_5], True, Bool(True)),  #195 (line in Coconut source)
    (_coconut.Annotated['_coconut.typing.Union[int, bool, str]', _coconut_type_expr_6], 1, Number(1)),  #196 (line in Coconut source)
    (_coconut.Annotated['_coconut.typing.Union[int, bool, str]', _coconut_type_expr_7], "1", String("1")),  #197 (line in Coconut source)
    (_coconut.Annotated['Maybe[int]', _coconut_type_expr_8], Just(1), Number(1)),  #198 (line in Coconut source)
    (_coconut.Annotated['Maybe[int]', _coconut_type_expr_9], nothing, Null()),  #199 (line in Coconut source)
    (_coconut.Annotated['Either[int, str]', _coconut_type_expr_10], Left(1), Object(_coconut_frozendict({"Left": Number(1)}))),  #200 (line in Coconut source)
    (_coconut.Annotated['Either[int, str]', _coconut_type_expr_11], Right("1"), Object(_coconut_frozendict({"Right": String("1")}))),  #201 (line in Coconut source)
    (Ordering, GT(), String("GT")),  #202 (line in Coconut source)
    (list[int], [1, 2], Array((Number(1), Number(2)))),  #203 (line in Coconut source)
    (tuple[int, ...], (1, 2), Array((Number(1), Number(2)))),  #204 (line in Coconut source)
    (_coconut.Annotated['frozenset[int]', _coconut_type_expr_12], frozenset({2, 1}), Array((Number(1), Number(2)))),  #205 (line in Coconut source)
    (_coconut.Annotated['Seq[int]', _coconut_type_expr_13], seq_from_list([1,]), Array((Number(1),))),  #206 (line in Coconut source)
    (_coconut.Annotated['NonEmpty[int]', _coconut_type_expr_14], NonEmpty(1, [2,]), Array((Number(1), Number(2)))),  #207 (line in Coconut source)
    (_coconut.Annotated['DList[int]', _coconut_type_expr_15], DList([1,]), Array((Number(1),))),  #208 (line in Coconut source)
    (dict[str, int], {"a": 1}, Object(_coconut_frozendict({"a": Number(1)}))),  #209 (line in Coconut source)
    (dict[int, bool], {1: True}, Object(_coconut_frozendict({"1": Bool(True)}))),  #210 (line in Coconut source)
    (_coconut.Annotated['frozendict[str, int]', _coconut_type_expr_16], frozendict(a=1), Object(_coconut_frozendict({"a": Number(1)}))),  #211 (line in Coconut source)
    (Day, Day(0), String("1858-11-17")),  #212 (line in Coconut source)
    (NominalDiffTime, secondsToNominalDiffTime(5), Number(5)),  #213 (line in Coconut source)
    (_coconut.Annotated['T.Any', _coconut_type_expr_17], {"a": [1, None]}, Object(_coconut_frozendict({"a": Array((Number(1), Null()))})))])  #214 (line in Coconut source)
def test_types_with_codecs(tp, x, written):  #216 (line in Coconut source)
    assert toJSONViaCodec(x, tp) == written  #217 (line in Coconut source)
    got = parseJSONViaCodec(tp, written)  #218 (line in Coconut source)
    assert got == Right(x)  #219 (line in Coconut source)
    assert type(got.x) is type(x)  #220 (line in Coconut source)
    assert (validateAccordingTo)(written, jsonSchemaViaCodec(tp))  #221 (line in Coconut source)
    assert eitherDecodeYamlViaCodec(tp, encodeYamlViaCodec(x, tp)) == Right(x)  #222 (line in Coconut source)



def test_keys_that_are_not_text():  #225 (line in Coconut source)
    written = Array((Array((Array((Number(1), Number(2))), Number(3))),))  #226 (line in Coconut source)
    tp = dict[tuple[int, int], int]  #227 (line in Coconut source)
    assert toJSONViaCodec({(1, 2): 3}, tp) == written  #228 (line in Coconut source)
    assert parseJSONViaCodec(tp, written) == Right({(1, 2): 3})  #229 (line in Coconut source)
    assert (isinstance)(parseJSONViaCodec(tp, toJSON([1,])), Left)  #230 (line in Coconut source)
    assert (isinstance)(parseJSONViaCodec(tp, toJSON([[1,],])), Left)  #231 (line in Coconut source)



def test_types_without_a_codec():  #234 (line in Coconut source)
    class Nobody(): pass  #235 (line in Coconut source)
    exc = raised(lambda: codec(Nobody))  #236 (line in Coconut source)
    assert (isinstance)(exc, TypeError)  #237 (line in Coconut source)
    assert "no HasCodec instance for Nobody (which a static __codec__ would be)" in str(  #238 (line in Coconut source)
        exc)  #239 (line in Coconut source)
    assert "HasObjectCodec" in str(raised(lambda: objectCodec(Nobody)))  #241 (line in Coconut source)



class Person(_coconut.NamedTuple("Person", [("name", 'str'), ("age", 'int')])):  #244 (line in Coconut source)
    __slots__ = ()  #244 (line in Coconut source)
    _coconut_is_data = True  #244 (line in Coconut source)
    __match_args__ = ('name', 'age')  #244 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #244 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #244 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #244 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #244 (line in Coconut source)
    def __eq__(self, other):  #244 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #244 (line in Coconut source)
    def __hash__(self):  #244 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #244 (line in Coconut source)
    if not TYPE_CHECKING:  #244 (line in Coconut source)
        name: str  #244 (line in Coconut source)
        age: int  #244 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #244 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #244 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #244 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #244 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #244 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, age,) = _coconut.data_field_getters(2)  #244 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #244 (line in Coconut source)

    @staticmethod  #245 (line in Coconut source)
    @_coconut_tco  #246 (line in Coconut source)
    def __objectCodec__() -> JSONObjectCodec[Person]:  #246 (line in Coconut source)
        return _coconut_tail_call_of(fields)(  #246 (line in Coconut source)
            Person, (_coconut_op_U3d_U2e)(  #247 (line in Coconut source)
            requiredField("name", str), ((lambda _coconut_obj: _coconut_obj.name) if TYPE_CHECKING else _coconut.operator.attrgetter("name"))), (_coconut_op_U3d_U2e)(  #248 (line in Coconut source)
            requiredField("age", int), ((lambda _coconut_obj: _coconut_obj.age) if TYPE_CHECKING else _coconut.operator.attrgetter("age"))))  #249 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'age'))  #246 (line in Coconut source)

class Employee(_coconut.NamedTuple("Employee", [("person", 'Person'), ("job", 'str')])):  #253 (line in Coconut source)
    __slots__ = ()  #253 (line in Coconut source)
    _coconut_is_data = True  #253 (line in Coconut source)
    __match_args__ = ('person', 'job')  #253 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #253 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #253 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #253 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #253 (line in Coconut source)
    def __eq__(self, other):  #253 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #253 (line in Coconut source)
    def __hash__(self):  #253 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #253 (line in Coconut source)
    if not TYPE_CHECKING:  #253 (line in Coconut source)
        person: Person  #253 (line in Coconut source)
        job: str  #253 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #253 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #253 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #253 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #253 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #253 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (person, job,) = _coconut.data_field_getters(2)  #253 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #253 (line in Coconut source)

    @staticmethod  #254 (line in Coconut source)
    @_coconut_tco  #255 (line in Coconut source)
    def __codec__() -> JSONCodec[Employee]:  #255 (line in Coconut source)
        return _coconut_tail_call_of(object)("Employee", fields(  #255 (line in Coconut source)
            Employee, (_coconut_op_U3d_U2e)(  #256 (line in Coconut source)
            objectCodec(Person), ((lambda _coconut_obj: _coconut_obj.person) if TYPE_CHECKING else _coconut.operator.attrgetter("person"))), (_coconut_op_U3d_U2e)(  #257 (line in Coconut source)
            requiredField("job", str), ((lambda _coconut_obj: _coconut_obj.job) if TYPE_CHECKING else _coconut.operator.attrgetter("job")))))  #258 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('person', 'job'))  #255 (line in Coconut source)

def test_objects_in_objects():  #262 (line in Coconut source)
    ada = Employee(Person("Ada", 36), "programmer")  #263 (line in Coconut source)
    written = b'{"name":"Ada","age":36,"job":"programmer"}'  #264 (line in Coconut source)
    assert encodeJSONViaCodec(ada) == written  #265 (line in Coconut source)
    assert eitherDecodeJSONViaCodec(Employee, written) == Right(ada)  #266 (line in Coconut source)
    obj = toJSONObjectViaCodec(ada.person)  #267 (line in Coconut source)
    assert obj == {"name": String("Ada"), "age": Number(36)}  #268 (line in Coconut source)
    assert parseJSONObjectViaCodec(Person, obj) == Right(ada.person)  #269 (line in Coconut source)
    assert (validateObjectAccordingTo)(obj, jsonObjectSchemaViaCodec(Person))  #270 (line in Coconut source)
    assert not ((validateObjectAccordingTo)({}, jsonObjectSchemaViaCodec(Person)))  #271 (line in Coconut source)
    assert renderPlainObjectSchemaViaCodec(Person) == (  #272 (line in Coconut source)
        "name: # required\n  <string>\nage: # required\n  <integer>\n")  #273 (line in Coconut source)



def test_codecs_are_functors():  #277 (line in Coconut source)
    pair = (  #278 (line in Coconut source)
        (_coconut_complex_partial(apCodec, {1: (_coconut_op_U3d_U2e)(requiredField("b", int), _coconut.operator.itemgetter((1)))}, 2, ()))(  #281 (line in Coconut source)
        (fmap)(lambda x: lambda y: (x, y), (_coconut_op_U3d_U2e)(  #280 (line in Coconut source)
        requiredField("a", int), _coconut.operator.itemgetter((0))))))  #279 (line in Coconut source)
    assert toJSONObjectVia(pair, (1, 2)) == {"a": Number(1), "b": Number(2)}  #283 (line in Coconut source)
    assert parseJSONObjectVia(pair, {"a": Number(1), "b": Number(2)}) == Right((1, 2))  #284 (line in Coconut source)
    assert toJSONObjectVia(pureCodec(5), ()) == {}  #285 (line in Coconut source)
    assert parseJSONObjectVia(pureCodec(5), {}) == Right(5)  #286 (line in Coconut source)
    assert toJSONObjectVia(fields(lambda: 5), ()) == {}  #287 (line in Coconut source)
    # the first of two fields with the same key is the one that's written
    twice = fields(  #289 (line in Coconut source)
        lambda x, y: (x, y), (_coconut_op_U3d_U2e)(  #290 (line in Coconut source)
        requiredField("a", int), _coconut.operator.itemgetter((0))), (_coconut_op_U3d_U2e)(  #291 (line in Coconut source)
        requiredField("a", int), _coconut.operator.itemgetter((1))))  #292 (line in Coconut source)
    assert toJSONObjectVia(twice, (1, 2)) == {"a": Number(1)}  #294 (line in Coconut source)



_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #298 (line in Coconut source)
if TYPE_CHECKING:  #298 (line in Coconut source)
    class _coconut_data_fields_Tree(_coconut.typing.Tuple['_coconut_typevar_A_0', 'list[Tree[_coconut_typevar_A_0]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #298 (line in Coconut source)
        __match_args__ = ('value', 'children')  #298 (line in Coconut source)
        def __new__(cls, value: '_coconut_typevar_A_0', children: 'list[Tree[_coconut_typevar_A_0]]'):  #298 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #298 (line in Coconut source)
        @_coconut.property  #298 (line in Coconut source)
        def value(self) -> '_coconut_typevar_A_0':  #298 (line in Coconut source)
            raise _coconut.NotImplementedError()  #298 (line in Coconut source)
        @_coconut.property  #298 (line in Coconut source)
        def children(self) -> 'list[Tree[_coconut_typevar_A_0]]':  #298 (line in Coconut source)
            raise _coconut.NotImplementedError()  #298 (line in Coconut source)
else:  #298 (line in Coconut source)
    class _coconut_data_fields_Tree(_coconut.NamedTuple("Tree", [("value", '_coconut_typevar_A_0'), ("children", 'list[Tree[_coconut_typevar_A_0]]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #298 (line in Coconut source)
        __slots__ = ()  #298 (line in Coconut source)
@deriving(Autodocodec)  #297 (line in Coconut source)
class Tree(_coconut_data_fields_Tree[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #298 (line in Coconut source)
    __slots__ = ()  #298 (line in Coconut source)
    _coconut_is_data = True  #298 (line in Coconut source)
    __match_args__ = ('value', 'children')  #298 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #298 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #298 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #298 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #298 (line in Coconut source)
    def __eq__(self, other):  #298 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #298 (line in Coconut source)
    def __hash__(self):  #298 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #298 (line in Coconut source)
    if not TYPE_CHECKING:  #298 (line in Coconut source)
        value: _coconut_typevar_A_0  #298 (line in Coconut source)
        children: list[Tree[_coconut_typevar_A_0]]  #298 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #298 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #298 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #298 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #298 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #298 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #298 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value, children,) = _coconut.data_field_getters(2)  #298 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #298 (line in Coconut source)

    @staticmethod  #299 (line in Coconut source)
    @_coconut_tco  #300 (line in Coconut source)
    def __codec__(  #300 (line in Coconut source)
        a: T.Any  #301 (line in Coconut source)
        ) -> JSONCodec[Tree[T.Any]]:  #302 (line in Coconut source)
        return _coconut_tail_call_of(named)("Tree", object("Tree", record(  #302 (line in Coconut source)
            Tree,  #303 (line in Coconut source)
            requiredField("value", a),  #304 (line in Coconut source)
            optionalFieldWithOmittedDefaultWith(  #305 (line in Coconut source)
                "children", listCodec(codec(T.cast(T.Any, Tree)[a])), []))))  #306 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value', 'children'))  #300 (line in Coconut source)

def test_types_with_themselves_inside():  #311 (line in Coconut source)
    tree = Tree(1, [Tree(2, []), Tree(3, [Tree(4, []),])])  #312 (line in Coconut source)
    written = (  #313 (line in Coconut source)
        b'{"value":1,"children":[{"value":2},{"value":3,"children":[{"value":4}]}]}')  #314 (line in Coconut source)
    _coconut_type_expr_18 = lambda: not TYPE_CHECKING and Tree[int]  #316 (line in Coconut source)
    assert encodeJSONViaCodec(tree, _coconut.Annotated['Tree[int]', _coconut_type_expr_18]) == written  #316 (line in Coconut source)
    _coconut_type_expr_19 = lambda: not TYPE_CHECKING and Tree[int]  #317 (line in Coconut source)
    assert eitherDecode(_coconut.Annotated['Tree[int]', _coconut_type_expr_19], written) == Right(tree)  #317 (line in Coconut source)
    _coconut_type_expr_20 = lambda: not TYPE_CHECKING and Tree[int]  #318 (line in Coconut source)
    schema = jsonSchemaViaCodec(_coconut.Annotated['Tree[int]', _coconut_type_expr_20])  #318 (line in Coconut source)
    assert (isinstance)(schema, WithDefSchema) and schema.schema == RefSchema("Tree")  #319 (line in Coconut source)
    _coconut_type_expr_21 = lambda: not TYPE_CHECKING and T.Any  #320 (line in Coconut source)
    assert (  #320 (line in Coconut source)
        (validateAccordingTo)(  #322 (line in Coconut source)
        toJSON(eitherDecodeJSONViaCodec(_coconut.Annotated['T.Any', _coconut_type_expr_21], written).x),  #321 (line in Coconut source)
        schema))  #322 (line in Coconut source)
    assert not ((validateAccordingTo)(toJSON({"value": 1, "children": [{},]}), schema))  #324 (line in Coconut source)
    _coconut_type_expr_22 = lambda: not TYPE_CHECKING and Tree[int]  #325 (line in Coconut source)
    assert renderPlainSchemaViaCodec(_coconut.Annotated['Tree[int]', _coconut_type_expr_22]) == "\n".join([  #325 (line in Coconut source)
        "def: Tree",  #326 (line in Coconut source)
        "# Tree",  #327 (line in Coconut source)
        "value: # required",  #328 (line in Coconut source)
        "  <integer>",  #329 (line in Coconut source)
        "children: # optional",  #330 (line in Coconut source)
        "  # default: []",  #331 (line in Coconut source)
        "  - ref: Tree",  #332 (line in Coconut source)
        ""])  #333 (line in Coconut source)



def test_a_name_used_twice():  #337 (line in Coconut source)
    """A schema is defined where it's first used, which isn't around the second place."""  #338 (line in Coconut source)
    _coconut_type_expr_23 = lambda: not TYPE_CHECKING and Tree[int]  #339 (line in Coconut source)
    _coconut_type_expr_24 = lambda: not TYPE_CHECKING and Tree[int]  #339 (line in Coconut source)
    c = object("Two", fields(  #339 (line in Coconut source)
        lambda x, y: (x, y), (_coconut_op_U3d_U2e)(  #340 (line in Coconut source)
        requiredField("a", _coconut.Annotated['Tree[int]', _coconut_type_expr_23]), _coconut.operator.itemgetter((0))), (_coconut_op_U3d_U2e)(  #341 (line in Coconut source)
        requiredField("b", _coconut.Annotated['Tree[int]', _coconut_type_expr_24]), _coconut.operator.itemgetter((1)))))  #342 (line in Coconut source)
    value = toJSONVia(c, (Tree(1, []), Tree(2, [])))  #344 (line in Coconut source)
    assert (validateAccordingTo)(value, jsonSchemaVia(c))  #345 (line in Coconut source)



@deriving(Autodocodec)  #348 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('Shape'))  #349 (line in Coconut source)
class _coconut_union_Shape(_coconut.union_base):  #349 (line in Coconut source)
    __slots__ = ()  #349 (line in Coconut source)
    if TYPE_CHECKING:  #349 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Circle], _coconut.typing.Type[Rectangle], _coconut.typing.Type[Dot]], ...]]'  #349 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Shape]]'  #349 (line in Coconut source)
    else:  #349 (line in Coconut source)
        _coconut_union_variants = ('Circle', 'Rectangle', 'Dot')  #349 (line in Coconut source)

    @staticmethod  #355 (line in Coconut source)
    @_coconut_tco  #356 (line in Coconut source)
    def __codec__() -> JSONCodec[Shape]:  #356 (line in Coconut source)
        return _coconut_tail_call_of(object)("Shape", variantsCodec("type", {  #356 (line in Coconut source)
            "circle": (Circle, record(Circle, requiredField("radius", float))),  #357 (line in Coconut source)
            "rectangle": (Rectangle, record(  #358 (line in Coconut source)
                Rectangle, requiredField("width", float), requiredField("height", float))),  #359 (line in Coconut source)
            "dot": (Dot, record(Dot))}))  #361 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #349 (line in Coconut source)
class Circle(_coconut_union_Shape, _coconut.NamedTuple("Circle", [("radius", 'float')]), _coconut.union_variant):  #350 (line in Coconut source)
    __slots__ = ()  #350 (line in Coconut source)
    _coconut_is_data = True  #350 (line in Coconut source)
    __match_args__ = ('radius',)  #350 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #350 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #350 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #350 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #350 (line in Coconut source)
    def __eq__(self, other):  #350 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #350 (line in Coconut source)
    def __hash__(self):  #350 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #350 (line in Coconut source)
    if not TYPE_CHECKING:  #350 (line in Coconut source)
        radius: float  #350 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #350 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #350 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #350 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #350 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #350 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (radius,) = _coconut.data_field_getters(1)  #350 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #350 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('radius',))  #350 (line in Coconut source)
class Rectangle(_coconut_union_Shape, _coconut.NamedTuple("Rectangle", [("width", 'float'), ("height", 'float')]), _coconut.union_variant):  #351 (line in Coconut source)
    __slots__ = ()  #351 (line in Coconut source)
    _coconut_is_data = True  #351 (line in Coconut source)
    __match_args__ = ('width', 'height')  #351 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #351 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #351 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #351 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #351 (line in Coconut source)
    def __eq__(self, other):  #351 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #351 (line in Coconut source)
    def __hash__(self):  #351 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #351 (line in Coconut source)
    if not TYPE_CHECKING:  #351 (line in Coconut source)
        width: float  #351 (line in Coconut source)
        height: float  #351 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #351 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #351 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #351 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #351 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #351 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (width, height,) = _coconut.data_field_getters(2)  #351 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #351 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('width', 'height'))  #351 (line in Coconut source)
class Dot(_coconut_union_Shape, _coconut.collections.namedtuple("Dot", ()), _coconut.union_variant):  #352 (line in Coconut source)
    __slots__ = ()  #352 (line in Coconut source)
    _coconut_is_data = True  #352 (line in Coconut source)
    __match_args__ = ()  #352 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #352 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #352 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #352 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #352 (line in Coconut source)
    def __eq__(self, other):  #352 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #352 (line in Coconut source)
    def __hash__(self):  #352 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #352 (line in Coconut source)
    if not TYPE_CHECKING:  #352 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #352 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #352 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #352 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #352 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #352 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #352 (line in Coconut source)


if TYPE_CHECKING:  #349 (line in Coconut source)
    Shape: _coconut.typing.TypeAlias = Circle | Rectangle | Dot  #349 (line in Coconut source)
else:  #349 (line in Coconut source)
    _coconut_union_Shape.__union_variants__ = (Circle, Rectangle, Dot)  #349 (line in Coconut source)
    _coconut_union_Shape.__union__ = _coconut_union_Shape  #349 (line in Coconut source)
    Shape = _coconut_union_Shape  #349 (line in Coconut source)

def test_unions_by_a_property():  #365 (line in Coconut source)
    shapes = [Circle(1.0), Rectangle(1.0, 2.0), Dot()]  #366 (line in Coconut source)
    written = [  #367 (line in Coconut source)
        b'{"type":"circle","radius":1.0}',  #368 (line in Coconut source)
        b'{"type":"rectangle","width":1.0,"height":2.0}',  #369 (line in Coconut source)
        b'{"type":"dot"}']  #370 (line in Coconut source)
    assert [encode(x) for x in shapes] == written  #372 (line in Coconut source)
    assert [eitherDecode(Shape, s) for s in written] == [Right(x) for x in shapes]  #373 (line in Coconut source)
    schema = jsonSchemaViaCodec(Shape)  #374 (line in Coconut source)
    assert all(((validateAccordingTo)(toJSON(x), schema) for x in shapes))  #375 (line in Coconut source)
    assert not ((validateAccordingTo)(toJSON({"type": "circle"}), schema))  #376 (line in Coconut source)
    assert eitherDecode(Shape, '{"type": "oval"}') == Left(  #377 (line in Coconut source)
        'Error in $: Unexpected discriminator value: "oval"')  #378 (line in Coconut source)
    assert eitherDecode(Shape, "{}") == Left('Error in $: key "type" not found')  #380 (line in Coconut source)



class _coconut_union_Ainur(_coconut.union_base):  #383 (line in Coconut source)
    __slots__ = ()  #383 (line in Coconut source)
    if TYPE_CHECKING:  #383 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Valar], _coconut.typing.Type[Maiar]], ...]]'  #383 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Ainur]]'  #383 (line in Coconut source)
    else:  #383 (line in Coconut source)
        _coconut_union_variants = ('Valar', 'Maiar')  #383 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Ainur = _coconut.class_named(_coconut_py_str('Ainur'))(_coconut_union_Ainur)  #383 (line in Coconut source)
class Valar(_coconut_union_Ainur, _coconut.NamedTuple("Valar", [("domain", 'str'), ("name", 'str')]), _coconut.union_variant):  #384 (line in Coconut source)
    __slots__ = ()  #384 (line in Coconut source)
    _coconut_is_data = True  #384 (line in Coconut source)
    __match_args__ = ('domain', 'name')  #384 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #384 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #384 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #384 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #384 (line in Coconut source)
    def __eq__(self, other):  #384 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #384 (line in Coconut source)
    def __hash__(self):  #384 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #384 (line in Coconut source)
    if not TYPE_CHECKING:  #384 (line in Coconut source)
        domain: str  #384 (line in Coconut source)
        name: str  #384 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #384 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #384 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #384 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #384 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #384 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (domain, name,) = _coconut.data_field_getters(2)  #384 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #384 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('domain', 'name'))  #384 (line in Coconut source)
class Maiar(_coconut_union_Ainur, _coconut.NamedTuple("Maiar", [("name", 'str')]), _coconut.union_variant):  #385 (line in Coconut source)
    __slots__ = ()  #385 (line in Coconut source)
    _coconut_is_data = True  #385 (line in Coconut source)
    __match_args__ = ('name',)  #385 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #385 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #385 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #385 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #385 (line in Coconut source)
    def __eq__(self, other):  #385 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #385 (line in Coconut source)
    def __hash__(self):  #385 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #385 (line in Coconut source)
    if not TYPE_CHECKING:  #385 (line in Coconut source)
        name: str  #385 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #385 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #385 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #385 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #385 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #385 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #385 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #385 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #385 (line in Coconut source)


if TYPE_CHECKING:  #383 (line in Coconut source)
    Ainur: _coconut.typing.TypeAlias = Valar | Maiar  #383 (line in Coconut source)
else:  #383 (line in Coconut source)
    _coconut_union_Ainur.__union_variants__ = (Valar, Maiar)  #383 (line in Coconut source)
    _coconut_union_Ainur.__union__ = _coconut_union_Ainur  #383 (line in Coconut source)
    Ainur = _coconut_union_Ainur  #383 (line in Coconut source)

@_coconut_tco  #388 (line in Coconut source)
@_coconut_match_params('1 _coconut_match_arg_0')  #388 (line in Coconut source)
def _which(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #388 (line in Coconut source)

    _coconut_match_check_0 = False  # type: _coconut.bool  #388 (line in Coconut source)
    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #388 (line in Coconut source)

    if TYPE_CHECKING:  #388 (line in Coconut source)
        _coconut_match_args_orig = _coconut_match_args  #388 (line in Coconut source)
    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #388 (line in Coconut source)
    if not _coconut_match_check_0:  #389 (line in Coconut source)
        if TYPE_CHECKING:  #389 (line in Coconut source)
            _coconut_match_set_name_domain = _coconut.unmatched  #389 (line in Coconut source)
            _coconut_match_set_name_name = _coconut.unmatched  #389 (line in Coconut source)
            domain = _coconut.unmatched  #389 (line in Coconut source)
            name = _coconut.unmatched  #389 (line in Coconut source)
        if _coconut_match_args_len == 1:  #389 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #389 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_0, Valar if TYPE_CHECKING or _coconut_type(Valar) is _coconut_type else _coconut_checkable(Valar)):  #389 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is Valar and _coconut.len(_coconut_match_temp_0) == 2 else _coconut_match_data_fields(_coconut_match_temp_0, Valar, 'Valar', 2)  #389 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #389 (line in Coconut source)
                    _coconut_match_set_name_domain = _coconut_match_temp_1[0]  #389 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_1[1]  #389 (line in Coconut source)
                    if not _coconut_match_kwargs:  #389 (line in Coconut source)
                        _coconut_match_check_0 = True  #389 (line in Coconut source)
        if _coconut_match_check_0:  #389 (line in Coconut source)
            domain = _coconut_match_set_name_domain  #389 (line in Coconut source)
            name = _coconut_match_set_name_name  #389 (line in Coconut source)

            return _coconut_tail_call_of(Left)((domain, name))  #389 (line in Coconut source)

    if not _coconut_match_check_0:  #390 (line in Coconut source)
        if TYPE_CHECKING:  #390 (line in Coconut source)
            _coconut_match_args = _coconut_match_args_orig  #390 (line in Coconut source)
            _coconut_match_set_name_name = _coconut.unmatched  #390 (line in Coconut source)
            name = _coconut.unmatched  #390 (line in Coconut source)
        if _coconut_match_args_len == 1:  #390 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_args[0]  #390 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_2, Maiar if TYPE_CHECKING or _coconut_type(Maiar) is _coconut_type else _coconut_checkable(Maiar)):  #390 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is Maiar and _coconut.len(_coconut_match_temp_2) == 1 else _coconut_match_data_fields(_coconut_match_temp_2, Maiar, 'Maiar', 1)  #390 (line in Coconut source)
                if _coconut_match_temp_3 is not None:  #390 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_3[0]  #390 (line in Coconut source)
                    if not _coconut_match_kwargs:  #390 (line in Coconut source)
                        _coconut_match_check_0 = True  #390 (line in Coconut source)
        if _coconut_match_check_0:  #390 (line in Coconut source)
            name = _coconut_match_set_name_name  #390 (line in Coconut source)

            return _coconut_tail_call_of(Right)(name)  #390 (line in Coconut source)



    if _coconut_match_check_0 is False:  #388 (line in Coconut source)
        raise _coconut_FunctionMatchError('case def _which', _coconut_match_args, _coconut_match_kwargs)  #388 (line in Coconut source)



def test_unions_by_what_can_be_read():  #393 (line in Coconut source)
    valar = fields(  #394 (line in Coconut source)
        lambda d, n: (d, n), (_coconut_op_U3d_U2e)(  #395 (line in Coconut source)
        requiredField("domain", str), _coconut.operator.itemgetter((0))), (_coconut_op_U3d_U2e)(  #396 (line in Coconut source)
        requiredField("name", str), _coconut.operator.itemgetter((1))))  #397 (line in Coconut source)
    maiar = requiredField("name", str)  #399 (line in Coconut source)
    c = (object)("Ainur", dimapCodec(  #400 (line in Coconut source)
        lambda x: Valar(*x.x) if (isinstance)(x, Left) else Maiar(x.x),  #401 (line in Coconut source)
        _which,  #402 (line in Coconut source)
        possiblyJointEitherCodec(valar, maiar)))  #403 (line in Coconut source)
    assert toJSONVia(c, Valar("Stars", "Varda")) == toJSON(  #405 (line in Coconut source)
        {"domain": "Stars", "name": "Varda"})  #406 (line in Coconut source)
    assert parseJSONVia(c, toJSON({"name": "Olorin"})) == Right(Maiar("Olorin"))  #408 (line in Coconut source)
    assert parseJSONVia(c, toJSON({"domain": "Stars", "name": "Varda"})) == Right(  #409 (line in Coconut source)
        Valar("Stars", "Varda"))  #410 (line in Coconut source)



def test_choices():  #414 (line in Coconut source)
    c = disjointEitherCodec(codec(int), codec(int))  #415 (line in Coconut source)
    assert toJSONVia(c, Left(5)) == Number(5) == toJSONVia(c, Right(5))  #416 (line in Coconut source)
    assert parseJSONVia(c, Number(5)) == Left(  #417 (line in Coconut source)
        "Both branches of a disjoint union succeeded.")  #418 (line in Coconut source)
    assert str(parseJSONVia(c, Null()).x).startswith(  #420 (line in Coconut source)
        "\nBoth branches of a disjoint union failed: \nLeft:   Error in $:")  #421 (line in Coconut source)
    old = parseAlternatives(codec(int), [  #423 (line in Coconut source)
        rmapCodec(int, codec(str)), rmapCodec(len, codec(list[int]))])  #424 (line in Coconut source)
    assert toJSONVia(old, 5) == Number(5)  #426 (line in Coconut source)
    assert [parseJSONVia(old, toJSON(x)) for x in (5, "6", [1, 2])] == list(  #427 (line in Coconut source)
        map(Right, (5, 6, 2)))  #428 (line in Coconut source)
    assert parseAlternatives(textCodec, []) is textCodec  #430 (line in Coconut source)
    even = matchChoicesCodec([(  #431 (line in Coconut source)
                lambda x: Just(x) if x % 2 == 0 else nothing,  #434 (line in Coconut source)
                lmapCodec(str, rmapCodec(int, textCodec))),],  #435 (line in Coconut source)
        integerCodec)  #438 (line in Coconut source)
    assert [toJSONVia(even, x) for x in (1, 2)] == [Number(1), String("2")]  #440 (line in Coconut source)
    assert [parseJSONVia(even, v) for v in (Number(1), String("2"))] == [  #441 (line in Coconut source)
        Right(1),  #442 (line in Coconut source)
        Right(2)]  #443 (line in Coconut source)



def test_enumerations():  #447 (line in Coconut source)
    c = shownBoundedEnumCodec(Ordering)  #448 (line in Coconut source)
    assert renderPlainSchemaVia(c) == "# one of\n[ LT\n, EQ\n, GT\n]\n"  #449 (line in Coconut source)
    assert (isinstance)(parseJSONVia(c, String("no")), Left)  #450 (line in Coconut source)
    assert (isinstance)(jsonSchemaVia(c), OneOfSchema)  #451 (line in Coconut source)
    assert toSchema_of(c).enum_ == [String("LT"), String("EQ"), String("GT")]  #452 (line in Coconut source)



def toSchema_of(c):  #455 (line in Coconut source)
    return runDeclare(declareNamedSchemaVia(c))[1].schema  #455 (line in Coconut source)



def test_lists_or_singles():  #458 (line in Coconut source)
    c = singleOrNonEmptyCodec(codec(int))  #459 (line in Coconut source)
    assert toJSONVia(c, NonEmpty(5, [])) == Number(5)  #460 (line in Coconut source)
    assert toJSONVia(c, NonEmpty(5, [6,])) == toJSON([5, 6])  #461 (line in Coconut source)
    assert parseJSONVia(c, Number(5)) == Right(NonEmpty(5, []))  #462 (line in Coconut source)
    assert parseJSONVia(c, toJSON([5, 6])) == Right(NonEmpty(5, [6,]))  #463 (line in Coconut source)
    many = singleOrListCodec(codec(int))  #464 (line in Coconut source)
    assert [toJSONVia(many, xs) for xs in ([], [5,], [5, 6])] == [  #465 (line in Coconut source)
        toJSON([]), Number(5), toJSON([5, 6])]  #466 (line in Coconut source)



def test_bounds():  #470 (line in Coconut source)
    short = textWithBoundsCodec(StringBounds(1, 3))  #471 (line in Coconut source)
    assert [parseJSONVia(short, String(s)) for s in ("", "ab", "abcd")] == [  #472 (line in Coconut source)
        Left('String "" is shorter than the lower bound 1'),  #473 (line in Coconut source)
        Right("ab"),  #474 (line in Coconut source)
        Left('String "abcd" is longer than the upper bound 3')]  #475 (line in Coconut source)
    assert renderPlainSchemaVia(short) == "<string> # between 1 and 3 characters\n"  #477 (line in Coconut source)
    cases = [  #478 (line in Coconut source)
        (Bounds(), "<integer>"),  #479 (line in Coconut source)
        (Bounds(0, 255), "<integer> # 8 bit unsigned integer"),  #480 (line in Coconut source)
        (Bounds(-(2**31), 2**31 - 1), "<integer> # 32 bit signed integer"),  #481 (line in Coconut source)
        (Bounds(0), "<integer> # 0 or more"),  #482 (line in Coconut source)
        (Bounds(None, 1024), "<integer> # 2^10 or less"),  #483 (line in Coconut source)
        (Bounds(-7, 100), "<integer> # between - (2^3-1) and 100"),  #484 (line in Coconut source)
        (Bounds(-8, 100), "<integer> # between -2^3 and 100")]  #485 (line in Coconut source)
    assert [renderPlainSchemaVia(integerWithBoundsCodec(b)).strip() for b, _ in cases] == (  #487 (line in Coconut source)
        [s for _, s in cases])  #488 (line in Coconut source)



def test_guessing_integers():  #492 (line in Coconut source)
    def same(n: int) -> bool:  #493 (line in Coconut source)
        _coconut_case_match_to_0 = guessIntegerSymbolic(n)  #494 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #495 (line in Coconut source)
        if TYPE_CHECKING:  #495 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #495 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Zero if TYPE_CHECKING or _coconut_type(Zero) is _coconut_type else _coconut_checkable(Zero)):  #495 (line in Coconut source)
            _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_0, Zero, 'Zero', 0)  # type: _coconut_matched_fields  #495 (line in Coconut source)
            if _coconut_match_temp_4 is not None:  #495 (line in Coconut source)
                _coconut_case_match_check_0 = True  #495 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #495 (line in Coconut source)
            return n == 0  #495 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #496 (line in Coconut source)
            if TYPE_CHECKING:  #496 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #496 (line in Coconut source)
                _coconut_match_set_name_w = _coconut.unmatched  #496 (line in Coconut source)
                w = _coconut.unmatched  #496 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, PowerOf2 if TYPE_CHECKING or _coconut_type(PowerOf2) is _coconut_type else _coconut_checkable(PowerOf2)):  #496 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_0, PowerOf2, 'PowerOf2', 1)  # type: _coconut_matched_fields  #496 (line in Coconut source)
                if _coconut_match_temp_5 is not None:  #496 (line in Coconut source)
                    _coconut_match_set_name_w = _coconut_match_temp_5[0]  #496 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #496 (line in Coconut source)
            if _coconut_case_match_check_0:  #496 (line in Coconut source)
                w = _coconut_match_set_name_w  #496 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #496 (line in Coconut source)
                return n == 2**w  #496 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #497 (line in Coconut source)
            if TYPE_CHECKING:  #497 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #497 (line in Coconut source)
                _coconut_match_set_name_w = _coconut.unmatched  #497 (line in Coconut source)
                w = _coconut.unmatched  #497 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, PowerOf2MinusOne if TYPE_CHECKING or _coconut_type(PowerOf2MinusOne) is _coconut_type else _coconut_checkable(PowerOf2MinusOne)):  #497 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_fields(_coconut_case_match_to_0, PowerOf2MinusOne, 'PowerOf2MinusOne', 1)  # type: _coconut_matched_fields  #497 (line in Coconut source)
                if _coconut_match_temp_6 is not None:  #497 (line in Coconut source)
                    _coconut_match_set_name_w = _coconut_match_temp_6[0]  #497 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #497 (line in Coconut source)
            if _coconut_case_match_check_0:  #497 (line in Coconut source)
                w = _coconut_match_set_name_w  #497 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #497 (line in Coconut source)
                return n == 2**w - 1  #497 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #498 (line in Coconut source)
            if TYPE_CHECKING:  #498 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #498 (line in Coconut source)
                _coconut_match_set_name_w = _coconut.unmatched  #498 (line in Coconut source)
                w = _coconut.unmatched  #498 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, MinusPowerOf2 if TYPE_CHECKING or _coconut_type(MinusPowerOf2) is _coconut_type else _coconut_checkable(MinusPowerOf2)):  #498 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_fields(_coconut_case_match_to_0, MinusPowerOf2, 'MinusPowerOf2', 1)  # type: _coconut_matched_fields  #498 (line in Coconut source)
                if _coconut_match_temp_7 is not None:  #498 (line in Coconut source)
                    _coconut_match_set_name_w = _coconut_match_temp_7[0]  #498 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #498 (line in Coconut source)
            if _coconut_case_match_check_0:  #498 (line in Coconut source)
                w = _coconut_match_set_name_w  #498 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #498 (line in Coconut source)
                return n == -(2**w)  #498 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #499 (line in Coconut source)
            if TYPE_CHECKING:  #499 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #499 (line in Coconut source)
                _coconut_match_set_name_w = _coconut.unmatched  #499 (line in Coconut source)
                w = _coconut.unmatched  #499 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, MinusPowerOf2MinusOne if TYPE_CHECKING or _coconut_type(MinusPowerOf2MinusOne) is _coconut_type else _coconut_checkable(MinusPowerOf2MinusOne)):  #499 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_fields(_coconut_case_match_to_0, MinusPowerOf2MinusOne, 'MinusPowerOf2MinusOne', 1)  # type: _coconut_matched_fields  #499 (line in Coconut source)
                if _coconut_match_temp_8 is not None:  #499 (line in Coconut source)
                    _coconut_match_set_name_w = _coconut_match_temp_8[0]  #499 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #499 (line in Coconut source)
            if _coconut_case_match_check_0:  #499 (line in Coconut source)
                w = _coconut_match_set_name_w  #499 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #499 (line in Coconut source)
                return n == 1 - 2**w  #499 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #500 (line in Coconut source)
            if TYPE_CHECKING:  #500 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #500 (line in Coconut source)
                _coconut_match_set_name_m = _coconut.unmatched  #500 (line in Coconut source)
                m = _coconut.unmatched  #500 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, OtherInteger if TYPE_CHECKING or _coconut_type(OtherInteger) is _coconut_type else _coconut_checkable(OtherInteger)):  #500 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_fields(_coconut_case_match_to_0, OtherInteger, 'OtherInteger', 1)  # type: _coconut_matched_fields  #500 (line in Coconut source)
                if _coconut_match_temp_9 is not None:  #500 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_9[0]  #500 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #500 (line in Coconut source)
            if _coconut_case_match_check_0:  #500 (line in Coconut source)
                m = _coconut_match_set_name_m  #500 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #500 (line in Coconut source)
                return n == m  #500 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #494 (line in Coconut source)
            if TYPE_CHECKING:  #494 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #494 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Zero, 0)[0] or Zero) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(PowerOf2, 1)[0] or PowerOf2) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(PowerOf2MinusOne, 1)[0] or PowerOf2MinusOne) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(MinusPowerOf2, 1)[0] or MinusPowerOf2) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(MinusPowerOf2MinusOne, 1)[0] or MinusPowerOf2MinusOne) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(OtherInteger, 1)[0] or OtherInteger):  #494 (line in Coconut source)
                    _coconut.match_already_handled()  #494 (line in Coconut source)
                else:  #494 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #494 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #494 (line in Coconut source)

        raise _coconut_MatchError('match guessIntegerSymbolic(n):', _coconut_case_match_to_0)  #494 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(same, None, lambda: {"int": lambda: int, "bool": lambda: bool})  #493 (line in Coconut source)


    assert all(map(same, range(-300, 300)))  #502 (line in Coconut source)
    assert not any(  #503 (line in Coconut source)
        ((isinstance)(guessIntegerSymbolic(sign * (2**w - d)), OtherInteger)  #504 (line in Coconut source)
        for sign in (1, -1) for w in range(70) for d in (0, 1)))  #505 (line in Coconut source)



def test_literals_and_comments():  #509 (line in Coconut source)
    c = (_coconut_op_U3c_U3f_U3e)(literalTextValueCodec(5, "five"), "always five")  #510 (line in Coconut source)
    assert toJSONVia(c, 7) == String("five")  #511 (line in Coconut source)
    assert parseJSONVia(c, String("five")) == Right(5)  #512 (line in Coconut source)
    assert parseJSONVia(c, String("six")) == Left('Expected "five" but got "six"')  #513 (line in Coconut source)
    assert renderPlainSchemaVia(c) == "# always five\nfive\n"  #514 (line in Coconut source)
    lines = (_coconut_op_U3c_U3f_U3f_U3e)(boolCodec, ["one", "two"])  #515 (line in Coconut source)
    assert jsonSchemaVia(lines) == CommentSchema("one\ntwo\n", BoolSchema())  #516 (line in Coconut source)
    assert renderPlainSchemaVia(lines) == "# one\n# two\n<boolean>\n"  #517 (line in Coconut source)



def test_via_aeson():  #520 (line in Coconut source)
    _coconut_type_expr_25 = lambda: not TYPE_CHECKING and Either[int, str]  #521 (line in Coconut source)
    c = codecViaAeson(_coconut.Annotated['Either[int, str]', _coconut_type_expr_25], "either")  #521 (line in Coconut source)
    assert toJSONVia(c, Left(1)) == toJSON(Left(1))  #522 (line in Coconut source)
    assert parseJSONVia(c, toJSON(Left(1))) == Right(Left(1))  #523 (line in Coconut source)
    assert jsonSchemaVia(c) == CommentSchema("either", AnySchema())  #524 (line in Coconut source)



def test_showing_codecs():  #527 (line in Coconut source)
    assert showCodecABit(maybeCodec(boolCodec)) == (  #528 (line in Coconut source)
        "BimapCodec _ _ (EitherCodec PossiblyJointUnion NullCodec (BoolCodec Nothing))")  #529 (line in Coconut source)
    assert repr(named("N", nullCodec)) == 'ReferenceCodec "N" NullCodec'  #531 (line in Coconut source)
    assert "DiscriminatedUnionCodec \"type\" _ [(\"circle\"," in repr(codec(Shape))  #532 (line in Coconut source)
    _coconut_type_expr_26 = lambda: not TYPE_CHECKING and Tree[int]  #533 (line in Coconut source)
    assert 'ReferenceCodec "Tree"))' in repr(codec(_coconut.Annotated['Tree[int]', _coconut_type_expr_26]))  #533 (line in Coconut source)
    assert str(raised(lambda: toJSONVia(requiredField("a", int), 1))).startswith(  #534 (line in Coconut source)
        "RequiredKeyCodec isn't a codec for a value: RequiredKeyCodec \"a\"")  #535 (line in Coconut source)



def test_schemas_of_objects():  #539 (line in Coconut source)
    schema: T.Any = jsonSchemaViaCodec(Example)  #540 (line in Coconut source)
    assert schema.comment == "Example", TYPE_CHECKING or _coconut_assert_msg('schema.comment == "Example"', 'schema.comment', schema.comment)  #541 (line in Coconut source)
    keys = {s.key: s for s in schema.schema.schema.schemas}  #542 (line in Coconut source)
    assert keys["text"] == ObjectKeySchema(  #543 (line in Coconut source)
        "text", Required(), StringSchema(StringBounds()), "a text")  #544 (line in Coconut source)
    assert keys["optional"].requirement == Optional()  #546 (line in Coconut source)
    assert keys["optional-with-default"].requirement == Optional(String("foobar"))  #547 (line in Coconut source)
    assert (validateAccordingTo)(toJSON(full), schema)  #548 (line in Coconut source)
    assert not ((validateAccordingTo)(toJSON({"text": "a"}), schema))  #549 (line in Coconut source)
    assert validateAccordingTo(Null(), NullSchema())  #550 (line in Coconut source)



def test_schemas_in_json():  #553 (line in Coconut source)
    """A schema is read back, but for defaults, which aren't written (in Haskell either)."""  #554 (line in Coconut source)
    _coconut_type_expr_27 = lambda: not TYPE_CHECKING and Tree[int]  #555 (line in Coconut source)
    _coconut_type_expr_28 = lambda: not TYPE_CHECKING and Maybe[int]  #555 (line in Coconut source)
    _coconut_type_expr_29 = lambda: not TYPE_CHECKING and Either[int, str]  #555 (line in Coconut source)
    types: _coconut.typing.Sequence[T.Any] = (  #555 (line in Coconut source)
        Word8, _coconut.Annotated['Tree[int]', _coconut_type_expr_27],  #556 (line in Coconut source)
        Shape,  #558 (line in Coconut source)
        Employee, _coconut.Annotated['Maybe[int]', _coconut_type_expr_28], _coconut.Annotated['Either[int, str]', _coconut_type_expr_29],  #559 (line in Coconut source)
        Ordering,  #562 (line in Coconut source)
        dict[str, Day])  #563 (line in Coconut source)
    schemas = [jsonSchemaViaCodec(T.cast(T.Any, tp)) for tp in types]  #565 (line in Coconut source)
    assert [_without_defaults(s) == _without_defaults(eitherDecode(JSONSchema, encode(s)).x) for s in schemas] == (  #566 (line in Coconut source)
        [True,] * len(types))  #567 (line in Coconut source)
    assert eitherDecode(JSONSchema, '{"type": "what"}') == Left(  #569 (line in Coconut source)
        "Error in $: unknown schema type: what")  #570 (line in Coconut source)
    assert eitherDecode(JSONSchema, "{}") == Right(AnySchema())  #572 (line in Coconut source)
    person = jsonObjectSchemaViaCodec(Person)  #573 (line in Coconut source)
    assert (isinstance)(person, ObjectAllOfSchema)  #574 (line in Coconut source)
    assert eitherDecode(AnyObjectSchema, encode(person)) == Right(person)  #575 (line in Coconut source)



@_coconut_tco  #578 (line in Coconut source)
@_coconut_match_params(('1 _coconut_match_arg_0', '0 x'))  #578 (line in Coconut source)
def _without_defaults(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #578 (line in Coconut source)

    _coconut_match_check_1 = False  # type: _coconut.bool  #578 (line in Coconut source)
    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #578 (line in Coconut source)

    if TYPE_CHECKING:  #578 (line in Coconut source)
        _coconut_match_args_orig = _coconut_match_args  #578 (line in Coconut source)
    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #578 (line in Coconut source)
    _coconut_match_kwargs_store = _coconut_match_kwargs  #578 (line in Coconut source)
    if not _coconut_match_check_1:  #579 (line in Coconut source)
        if _coconut_match_args_len == 1:  #579 (line in Coconut source)
            _coconut_match_temp_10 = _coconut_match_args[0]  #579 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_10, Optional if TYPE_CHECKING or _coconut_type(Optional) is _coconut_type else _coconut_checkable(Optional)):  #579 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, Optional, 'Optional', 1)  # type: _coconut_matched_fields  #579 (line in Coconut source)
                if _coconut_match_temp_11 is not None:  #579 (line in Coconut source)
                    if not _coconut_match_kwargs:  #579 (line in Coconut source)
                        _coconut_match_check_1 = True  #579 (line in Coconut source)
                elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #579 (line in Coconut source)
                    _coconut_match_check_1 = None  #579 (line in Coconut source)
                    _coconut_match_left_out_0 = (_coconut_match_temp_10, Optional, 'Optional', 1, ())  #579 (line in Coconut source)
        if _coconut_match_check_1:  #579 (line in Coconut source)

            return _coconut_tail_call_of(Optional)()  #579 (line in Coconut source)

    if not _coconut_match_check_1:  #580 (line in Coconut source)
        _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #580 (line in Coconut source)
        if TYPE_CHECKING:  #580 (line in Coconut source)
            _coconut_match_args = _coconut_match_args_orig  #580 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #580 (line in Coconut source)
            x = _coconut.unmatched  #580 (line in Coconut source)
        if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #580 (line in Coconut source)
            _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #580 (line in Coconut source)
            if (isinstance)(_coconut_match_temp_12, T.Mapping):  #580 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_12  #580 (line in Coconut source)
                if not _coconut_match_kwargs:  #580 (line in Coconut source)
                    _coconut_match_check_1 = True  #580 (line in Coconut source)
        if _coconut_match_check_1:  #580 (line in Coconut source)
            x = _coconut_match_set_name_x  #580 (line in Coconut source)

            return {key: _without_defaults(y) for key, y in x.items()}  #580 (line in Coconut source)

    if not _coconut_match_check_1:  #581 (line in Coconut source)
        _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #581 (line in Coconut source)
        if TYPE_CHECKING:  #581 (line in Coconut source)
            _coconut_match_args = _coconut_match_args_orig  #581 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #581 (line in Coconut source)
            x = _coconut.unmatched  #581 (line in Coconut source)
        if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #581 (line in Coconut source)
            _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #581 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_13  #581 (line in Coconut source)
            if not _coconut_match_kwargs:  #581 (line in Coconut source)
                _coconut_match_check_1 = True  #581 (line in Coconut source)
        if _coconut_match_check_1:  #581 (line in Coconut source)
            x = _coconut_match_set_name_x  #581 (line in Coconut source)
            if (isinstance)(x, tuple) and type(x) is not tuple:  #581 (line in Coconut source)

                return _coconut_tail_call_of(type(x))(*map(_without_defaults, x))  #582 (line in Coconut source)
            else:  #581 (line in Coconut source)
                _coconut_match_check_1 = False  #581 (line in Coconut source)

    if not _coconut_match_check_1:  #584 (line in Coconut source)
        _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #584 (line in Coconut source)
        if TYPE_CHECKING:  #584 (line in Coconut source)
            _coconut_match_args = _coconut_match_args_orig  #584 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #584 (line in Coconut source)
            x = _coconut.unmatched  #584 (line in Coconut source)
        if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #584 (line in Coconut source)
            _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #584 (line in Coconut source)
            if (isinstance)(_coconut_match_temp_14, tuple):  #584 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_14  #584 (line in Coconut source)
                if not _coconut_match_kwargs:  #584 (line in Coconut source)
                    _coconut_match_check_1 = True  #584 (line in Coconut source)
        if _coconut_match_check_1:  #584 (line in Coconut source)
            x = _coconut_match_set_name_x  #584 (line in Coconut source)

            return _coconut_tail_call_of(tuple)(map(_without_defaults, x))  #584 (line in Coconut source)

    if not _coconut_match_check_1:  #585 (line in Coconut source)
        _coconut_match_kwargs = _coconut_match_kwargs_store  #585 (line in Coconut source)
        if TYPE_CHECKING:  #585 (line in Coconut source)
            _coconut_match_args = _coconut_match_args_orig  #585 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #585 (line in Coconut source)
            x = _coconut.unmatched  #585 (line in Coconut source)
        if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #585 (line in Coconut source)
            _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #585 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_15  #585 (line in Coconut source)
            if not _coconut_match_kwargs:  #585 (line in Coconut source)
                _coconut_match_check_1 = True  #585 (line in Coconut source)
        if _coconut_match_check_1:  #585 (line in Coconut source)
            x = _coconut_match_set_name_x  #585 (line in Coconut source)

            return x  #585 (line in Coconut source)



    if not _coconut_match_check_1:  #578 (line in Coconut source)
        raise _coconut_FunctionMatchError('case def _without_defaults', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_0)  #578 (line in Coconut source)



def test_documentation():  #588 (line in Coconut source)
    assert renderPlainSchemaViaCodec(Example) == """
# Example
text: # required
  # a text
  <string>
bool: # required
  # a bool
  <boolean>
maybe: # required
  # a maybe text
  # or null
  <string>
optional: # optional
  # an optional text
  <string>
optional-or-null: # optional
  # an optional-or-null text
  # or null
  <string>
optional-with-default: # optional
  # default: foobar
  # an optional text with a default
  <string>
optional-with-null-default: # optional
  # default: foobar
  # or null
  <string>
single-or-list: # optional
  # default: []
  # an optional list that can also be specified as a single element
  # any of
  [ <string>
  , - <string>
  ]
fruit: # required
  # fruit!!
  # one of
  [ apple
  , orange
  ]
"""[1:]  #629 (line in Coconut source)
    assert (  #630 (line in Coconut source)
        "\x1b[37mtext\x1b[m: # \x1b[31mrequired\x1b[m\n  # a text\n"  #631 (line in Coconut source)
        in renderColouredSchemaViaCodec(Example))  #632 (line in Coconut source)
    assert renderPlainSchemaViaCodec(dict[str, int]) == "<key>: \n  <integer>\n"  #634 (line in Coconut source)



def test_yaml_files(tmp_path, capfd):  #637 (line in Coconut source)
    good = tmp_path / "good.yaml"  #638 (line in Coconut source)
    good.write_text("name: Ada\nage: 36\njob: programmer\n", encoding="utf-8")  #639 (line in Coconut source)
    bad = tmp_path / "bad.yaml"  #640 (line in Coconut source)
    bad.write_text("name: Ada\nage: old\n", encoding="utf-8")  #641 (line in Coconut source)
    ada = Employee(Person("Ada", 36), "programmer")  #642 (line in Coconut source)
    missing = tmp_path / "missing.yaml"  #643 (line in Coconut source)
    assert unIO(readYamlConfigFile(Employee, good)) == Just(ada)  #644 (line in Coconut source)
    assert unIO(readYamlConfigFile(Employee, str(missing))) == nothing  #645 (line in Coconut source)
    assert unIO(readFirstYamlConfigFile(Employee, [missing, good, bad])) == Just(ada)  #646 (line in Coconut source)
    assert (  #647 (line in Coconut source)
        (isinstance)(  #649 (line in Coconut source)
        raised(lambda: unIO(readFirstYamlConfigFile(Employee, [missing, bad]))),  #648 (line in Coconut source)
        SystemExit))  #649 (line in Coconut source)
    err = capfd.readouterr().err  #651 (line in Coconut source)
    assert "Error in $.age: parsing Integer failed, expected Number" in err, TYPE_CHECKING or _coconut_assert_msg('"Error in $.age: parsing Integer failed, expected Number" in err', 'err', err)  #652 (line in Coconut source)
    assert f"While parsing files:\n* {missing}\n* {bad}\n" in err, TYPE_CHECKING or _coconut_assert_msg('f"While parsing files:\\n* {missing}\\n* {bad}\\n" in err', 'err', err)  #653 (line in Coconut source)
    assert "\x1b[37mjob\x1b[m: " in err, TYPE_CHECKING or _coconut_assert_msg('"\\x1b[37mjob\\x1b[m: " in err', 'err', err)  #654 (line in Coconut source)



def test_openapi():  #657 (line in Coconut source)
    schema: T.Any = toSchema(Example)  #658 (line in Coconut source)
    assert schema.required == ["text", "bool", "maybe", "fruit"]  #659 (line in Coconut source)
    assert schema.properties["text"].description == "a text", TYPE_CHECKING or _coconut_assert_msg('schema.properties["text"].description == "a text"', 'schema.properties["text"].description', schema.properties["text"].description)  #660 (line in Coconut source)
    assert schema.properties["maybe"].nullable is True, TYPE_CHECKING or _coconut_assert_msg('schema.properties["maybe"].nullable is True', 'schema.properties["maybe"].nullable', schema.properties["maybe"].nullable)  #661 (line in Coconut source)
    assert schema.properties["optional-with-default"].default_ == String("foobar")  #662 (line in Coconut source)
    assert schema.properties["fruit"].enum_ == [String("apple"), String("orange")]  #663 (line in Coconut source)
    assert len(schema.properties["single-or-list"].anyOf) == 2  #664 (line in Coconut source)
    assert validateJSON({}, schema, toJSON(full)) == []  #665 (line in Coconut source)
    small = toSchema(Word8_)  #666 (line in Coconut source)
    assert (small.minimum_, small.maximum_) == (0, 255)  #667 (line in Coconut source)



@deriving(Autodocodec)  #670 (line in Coconut source)
class Word8_(_coconut.NamedTuple("Word8_", [("n", 'Word8')])):  #671 (line in Coconut source)
    __slots__ = ()  #671 (line in Coconut source)
    _coconut_is_data = True  #671 (line in Coconut source)
    __match_args__ = ('n',)  #671 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #671 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #671 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #671 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #671 (line in Coconut source)
    def __eq__(self, other):  #671 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #671 (line in Coconut source)
    def __hash__(self):  #671 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #671 (line in Coconut source)
    if not TYPE_CHECKING:  #671 (line in Coconut source)
        n: Word8  #671 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #671 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #671 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #671 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #671 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #671 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (n,) = _coconut.data_field_getters(1)  #671 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #671 (line in Coconut source)

    @staticmethod  #672 (line in Coconut source)
    @_coconut_tco  #673 (line in Coconut source)
    def __codec__() -> JSONCodec[Word8_]:  #673 (line in Coconut source)
        return _coconut_tail_call_of(dimapCodec)(Word8_, ((lambda _coconut_obj: _coconut_obj.n) if TYPE_CHECKING else _coconut.operator.attrgetter("n")), codec(Word8))  #673 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('n',))  #673 (line in Coconut source)

def test_openapi_definitions():  #676 (line in Coconut source)
    _coconut_type_expr_30 = lambda: not TYPE_CHECKING and Tree[int]  #677 (line in Coconut source)
    definitions, named_schema = runDeclare(declareNamedSchemaVia(codec(_coconut.Annotated['Tree[int]', _coconut_type_expr_30])))  #677 (line in Coconut source)
    assert named_schema.name == "Tree", TYPE_CHECKING or _coconut_assert_msg('named_schema.name == "Tree"', 'named_schema.name', named_schema.name)  #678 (line in Coconut source)
    tree = definitions["Tree"]  #679 (line in Coconut source)
    assert tree == named_schema.schema, TYPE_CHECKING or _coconut_assert_msg('tree == named_schema.schema', 'tree', tree, 'named_schema.schema', named_schema.schema)  #680 (line in Coconut source)
    assert tree.properties["children"].items == Ref("Tree")  #681 (line in Coconut source)
    assert (  #682 (line in Coconut source)
        validateJSON(definitions, tree, toJSON({"value": 1, "children": [{"value": 2},]}))  #683 (line in Coconut source)
        == [])  #684 (line in Coconut source)
    assert validateJSON(definitions, tree, toJSON({"value": 1, "children": [{},]})) != []  #686 (line in Coconut source)



def test_openapi_of_unions():  #689 (line in Coconut source)
    found_: T.Any = runDeclare(declareNamedSchemaVia(codec(Shape)))  #690 (line in Coconut source)
    definitions, named_schema = found_  #691 (line in Coconut source)
    assert set(definitions) == {"Circle", "Rectangle", "Dot"}  #692 (line in Coconut source)
    assert named_schema.schema.oneOf == [Ref("Circle"), Ref("Rectangle"), Ref("Dot")]  #693 (line in Coconut source)
    assert named_schema.schema.discriminator.mapping["circle"] == "#/components/schemas/Circle", TYPE_CHECKING or _coconut_assert_msg('named_schema.schema.discriminator.mapping["circle"] == "#/components/schemas/Circle"', 'named_schema.schema.discriminator.mapping["circle"]',  #694 (line in Coconut source)
        named_schema.schema.discriminator.mapping["circle"])  #695 (line in Coconut source)



_coconut_type_expr_31 = lambda: not TYPE_CHECKING and Maybe[int]  #700 (line in Coconut source)
_coconut_type_expr_32 = lambda: not TYPE_CHECKING and Either[int, _coconut.typing.Sequence[str]]  #700 (line in Coconut source)
_coconut_type_expr_33 = lambda: not TYPE_CHECKING and Maybe[bool]  #700 (line in Coconut source)
_coconut_type_expr_34 = lambda: not TYPE_CHECKING and NonEmpty[str]  #700 (line in Coconut source)
@pytest.mark.parametrize("tp", [  #700 (line in Coconut source)
    int,  #701 (line in Coconut source)
    str,  #702 (line in Coconut source)
    bool,  #703 (line in Coconut source)
    Word8,  #704 (line in Coconut source)
    Ordering, _coconut.Annotated['Maybe[int]', _coconut_type_expr_31], _coconut.Annotated['Either[int, _coconut.typing.Sequence[str]]', _coconut_type_expr_32],  #705 (line in Coconut source)
    dict[str, _coconut.Annotated['Maybe[bool]', _coconut_type_expr_33]], _coconut.Annotated['NonEmpty[str]', _coconut_type_expr_34],  #708 (line in Coconut source)
    UTCTime])  #710 (line in Coconut source)
def test_whatever_is_written_is_read(tp):  #712 (line in Coconut source)
    schema = jsonSchemaViaCodec(tp)  #713 (line in Coconut source)

    @_coconut_tco  #715 (line in Coconut source)
    def right(x) -> bool:  #715 (line in Coconut source)
        value = toJSONViaCodec(x, tp)  #716 (line in Coconut source)
        if TYPE_CHECKING:  #717 (line in Coconut source)
            return (parseJSONViaCodec(tp, value) == Right(x)  #718 (line in Coconut source)
                and (validateAccordingTo)(value, schema))  #719 (line in Coconut source)
        else:  #718 (line in Coconut source)
            _coconut_tail_operand_0 = parseJSONViaCodec(tp, value) == Right(x)  #718 (line in Coconut source)
            if not _coconut_tail_operand_0:  #719 (line in Coconut source)
                return _coconut_tail_operand_0  #719 (line in Coconut source)
            return _coconut_tail_call_of((validateAccordingTo))(value, schema)  #719 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(right, None, lambda: {"bool": lambda: bool})  #715 (line in Coconut source)


    assertProperty(forAll(arbitrary(tp), right))  #722 (line in Coconut source)
