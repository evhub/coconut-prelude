#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc7a5b859

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_yaml.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType]
else:
    from __coconut__ import *
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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

import os  #1 (line in Coconut source)
if TYPE_CHECKING:  #2 (line in Coconut source)
    import typing as T  #2 (line in Coconut source)
else:  #2 (line in Coconut source)
    try:  #2 (line in Coconut source)
        T = _coconut.typing  #2 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #2 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #2 (line in Coconut source)

import pytest  #4 (line in Coconut source)

import prelude.Data.Yaml as Y  #6 (line in Coconut source)
import prelude.Data.Yaml.Builder as B  #7 (line in Coconut source)
import prelude.Data.Yaml.Include as Include  #8 (line in Coconut source)
import prelude.Data.Yaml.Pretty as Pretty  #9 (line in Coconut source)
import prelude.Text.Libyaml as L  #10 (line in Coconut source)
from prelude import Just  #11 (line in Coconut source)
from prelude import Left  #11 (line in Coconut source)
from prelude import Right  #11 (line in Coconut source)
from prelude import compare  #11 (line in Coconut source)
from prelude import nothing  #11 (line in Coconut source)
from prelude import unIO  #11 (line in Coconut source)
from prelude.Data.Aeson.Types import Index  #12 (line in Coconut source)
from prelude.Data.Aeson.Types import Key  #12 (line in Coconut source)
from prelude.Data.Conduit import runConduitRes  #13 (line in Coconut source)
from prelude.Data.Conduit import _coconut_op_U2e_U7c  #13 (line in Coconut source)
from prelude.Data.Conduit.Combinators import map  #14 (line in Coconut source)
from prelude.Data.Conduit.Combinators import sinkList  #14 (line in Coconut source)
from prelude.Data.Conduit.Combinators import yieldMany  #14 (line in Coconut source)
from prelude.Data.Scientific import Scientific  #15 (line in Coconut source)
from prelude.Data.Yaml.Config import applyEnvValue  #16 (line in Coconut source)
from prelude.Data.Yaml.Config import ignoreEnv  #16 (line in Coconut source)
from prelude.Data.Yaml.Config import loadYamlSettings  #16 (line in Coconut source)
from prelude.Data.Yaml.Config import requireCustomEnv  #16 (line in Coconut source)
from prelude.Data.Yaml.Config import useCustomEnv  #16 (line in Coconut source)
from prelude.Data.Yaml.Config import useEnv  #16 (line in Coconut source)
from prelude.Data.Yaml.Internal import objToEvents  #24 (line in Coconut source)
from prelude.Data.Yaml.TH import yamlQQ  #25 (line in Coconut source)
from prelude.tests.helpers import raised  #26 (line in Coconut source)


class Server(_coconut.NamedTuple("Server", [("host", 'str'), ("port", 'int')])):  #29 (line in Coconut source)
    __slots__ = ()  #29 (line in Coconut source)
    _coconut_is_data = True  #29 (line in Coconut source)
    __match_args__ = ('host', 'port')  #29 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #29 (line in Coconut source)
    def __eq__(self, other):  #29 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #29 (line in Coconut source)
    def __hash__(self):  #29 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #29 (line in Coconut source)
    if not TYPE_CHECKING:  #29 (line in Coconut source)
        host: str  #29 (line in Coconut source)
        port: int  #29 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #29 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #29 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #29 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #29 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #29 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (host, port,) = _coconut.data_field_getters(2)  #29 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #29 (line in Coconut source)
    def __new__(cls, host: str, port: int=80):  #29 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (host, port))  #29 (line in Coconut source)
    if not TYPE_CHECKING:  #29 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #29 (line in Coconut source)
        _field_defaults = {"port": __new__.__defaults__[0]}  #29 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('host', 'port'))  #29 (line in Coconut source)

class Settings(_coconut.NamedTuple("Settings", [("name", 'str'), ("servers", 'T.List[Server]')])):  #31 (line in Coconut source)
    __slots__ = ()  #31 (line in Coconut source)
    _coconut_is_data = True  #31 (line in Coconut source)
    __match_args__ = ('name', 'servers')  #31 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #31 (line in Coconut source)
    def __eq__(self, other):  #31 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #31 (line in Coconut source)
    def __hash__(self):  #31 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #31 (line in Coconut source)
    if not TYPE_CHECKING:  #31 (line in Coconut source)
        name: str  #31 (line in Coconut source)
        servers: T.List[Server]  #31 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #31 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #31 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #31 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #31 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #31 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, servers,) = _coconut.data_field_getters(2)  #31 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #31 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'servers'))  #31 (line in Coconut source)


@_coconut_tco  #34 (line in Coconut source)
def plain(document: _coconut.typing.Union[bytes, str]) -> T.Any:  #34 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(Y.decodeThrow(T.Any, document))  #34 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(plain)  #34 (line in Coconut source)


@_coconut_tco  #37 (line in Coconut source)
def events_of(document: _coconut.typing.Union[bytes, str]) -> T.List[L.Event]:  #37 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(  #37 (line in Coconut source)
        runConduitRes((_coconut_op_U2e_U7c)(L.decode(document), sinkList)))  #38 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(events_of)  #37 (line in Coconut source)


@_coconut_tco  #42 (line in Coconut source)
def written(options: L.FormatOptions, events: _coconut.typing.Sequence[L.Event]) -> bytes:  #42 (line in Coconut source)
    whole = [  #43 (line in Coconut source)
        L.EventStreamStart(),  #44 (line in Coconut source)
        L.EventDocumentStart(),  #45 (line in Coconut source)
        *events,  #46 (line in Coconut source)
        L.EventDocumentEnd(),  #47 (line in Coconut source)
        L.EventStreamEnd()]  #48 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(runConduitRes((_coconut_op_U2e_U7c)(yieldMany(whole), L.encodeWith(options))))  #50 (line in Coconut source)


# Decoding:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(written)  #42 (line in Coconut source)


def test_types():  #56 (line in Coconut source)
    document = """
    name: example
    servers:
      - host: localhost
        port: 8080
      - {host: example.com}
    """  #63 (line in Coconut source)
    settings = Settings(  #64 (line in Coconut source)
        "example", [Server("localhost", 8080), Server("example.com", 80)])  #65 (line in Coconut source)
    assert Y.decodeEither_(Settings, document) == Right(settings)  #67 (line in Coconut source)
    assert unIO(Y.decodeThrow(Settings, Y.encode(settings))) == settings  #68 (line in Coconut source)



def test_collections():  #71 (line in Coconut source)
    assert plain("- a\n- b: 1\n  c: [x, {y: z}]\n-\n  - nested\n") == [  #72 (line in Coconut source)
        "a", {"b": 1, "c": ["x", {"y": "z"}]}, ["nested",]]  #73 (line in Coconut source)
    assert plain("a:\n- 1\n- 2\nb: {}\nc: []\n") == {"a": [1, 2], "b": {}, "c": []}  #75 (line in Coconut source)
    assert plain("? complex\n: value\n? other\n") == {"complex": "value", "other": None}  #76 (line in Coconut source)
    assert plain('{"json": [1, 2.5, true, null, "x"]}') == {  #77 (line in Coconut source)
        "json": [1, 2.5, True, None, "x"]}  #78 (line in Coconut source)
    assert plain("[a: 1, b]") == [{"a": 1}, "b"]  #80 (line in Coconut source)



SCALARS = [  #83 (line in Coconut source)
    ("null", None),  #84 (line in Coconut source)
    ("Null", None),  #85 (line in Coconut source)
    ("~", None),  #86 (line in Coconut source)
    ("", None),  #87 (line in Coconut source)
    ("yes", True),  #88 (line in Coconut source)
    ("Y", True),  #89 (line in Coconut source)
    ("On", True),  #90 (line in Coconut source)
    ("TRUE", True),  #91 (line in Coconut source)
    ("no", False),  #92 (line in Coconut source)
    ("Off", False),  #93 (line in Coconut source)
    ("12345", 12345),  #94 (line in Coconut source)
    ("+12345", 12345),  #95 (line in Coconut source)
    ("-7", -7),  #96 (line in Coconut source)
    ("0o14", 12),  #97 (line in Coconut source)
    ("0xdeadBEEF", 3735928559),  #98 (line in Coconut source)
    ("1.23015e+3", 1230.15),  #99 (line in Coconut source)
    ("9.78159610558926e-5", 9.78159610558926e-5),  #100 (line in Coconut source)
    ("12345a", "12345a"),  #101 (line in Coconut source)
    ("1234-foo", "1234-foo"),  #102 (line in Coconut source)
    ('"1234"', "1234"),  #103 (line in Coconut source)
    ("'yes'", "yes"),  #104 (line in Coconut source)
    ("!!str 1234", "1234"),  #105 (line in Coconut source)
    ("a b  c", "a b  c"),  #106 (line in Coconut source)
    ("it''s", "it''s"),  #107 (line in Coconut source)
    ("'it''s'", "it's"),  #108 (line in Coconut source)
    ("http://example.com/#x", "http://example.com/#x"),  #109 (line in Coconut source)
    ("x # comment", "x"),  #110 (line in Coconut source)
    (r'"\x41\u00e9\U0001F600\t\\\"\/"', "Aé😀\t\\\"/")]  #111 (line in Coconut source)


@pytest.mark.parametrize("text, value", SCALARS)  #115 (line in Coconut source)
def test_scalars(text: str, value: T.Any):  #116 (line in Coconut source)
    assert plain(f"key: {text}") == {"key": value}  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_scalars)  #115 (line in Coconut source)


def test_exact_numbers():  #120 (line in Coconut source)
    assert Y.decodeEither_(Y.Value, "x: 1e-100000") == Right(  #121 (line in Coconut source)
        Y.Object(frozendict({"x": Y.Number(Scientific(1, -100000))})))  #122 (line in Coconut source)
    assert Y.decodeEither_(Y.Value, Y.encode(Scientific(123, 4000))) == Right(  #124 (line in Coconut source)
        Y.Number(Scientific(123, 4000)))  #125 (line in Coconut source)



def test_multiline_scalars():  #129 (line in Coconut source)
    assert plain("a: one\n  two\n\n  three\n") == {"a": "one two\nthree"}  #130 (line in Coconut source)
    assert plain("a: 'one\n  two\n\n\n  three'\n") == {"a": "one two\n\nthree"}  #131 (line in Coconut source)
    assert plain('a: "one \\\n  two\\n\n  three"\n') == {"a": "one two\n three"}  #132 (line in Coconut source)
    assert plain("a: |\n  one\n   two\n\n  three\n\n\nb: 1") == {  #133 (line in Coconut source)
        "a": "one\n two\n\nthree\n", "b": 1}  #134 (line in Coconut source)
    assert plain("a: |-\n  one\n") == {"a": "one"}  #136 (line in Coconut source)
    assert plain("a: |+\n  one\n\nb: 1") == {"a": "one\n\n", "b": 1}  #137 (line in Coconut source)
    assert plain("a: |2\n    one\n  two\n") == {"a": "  one\ntwo\n"}  #138 (line in Coconut source)
    assert plain("a: >\n  one\n  two\n\n  three\n   more\n  four\n") == {  #139 (line in Coconut source)
        "a": "one two\nthree\n more\nfour\n"}  #140 (line in Coconut source)



def test_line_breaks():  #144 (line in Coconut source)
    assert plain("a: 1\r\nb: |\r\n  x\r\n  y\r\n") == {"a": 1, "b": "x\ny\n"}  #145 (line in Coconut source)
    assert plain(b"\xef\xbb\xbfa: \xc3\xa9") == {"a": "é"}  #146 (line in Coconut source)
    assert plain("a: é".encode("utf-16")) == {"a": "é"}  #147 (line in Coconut source)



def test_aliases():  #150 (line in Coconut source)
    assert plain("- &anch foo\n- baz\n- *anch\n- &anch boo\n- *anch") == [  #151 (line in Coconut source)
        "foo", "baz", "foo", "boo", "boo"]  #152 (line in Coconut source)
    assert plain("seq: &a\n  - foo\nseq2: *a") == {"seq": ["foo",], "seq2": ["foo",]}  #154 (line in Coconut source)
    assert plain("a:\n  &id5 value: 1.0\nb:\n  *id5: 1.2") == {  #155 (line in Coconut source)
        "a": {"value": 1.0}, "b": {"value": 1.2}}  #156 (line in Coconut source)
    assert Y.decodeEither_(T.Any, "map: *anch") == Left(Y.UnknownAlias("anch"))  #158 (line in Coconut source)
    assert Y.decodeEither_(T.Any, "map: &anch\n  key: *anch") == Left(  #159 (line in Coconut source)
        Y.UnknownAlias("anch"))  #160 (line in Coconut source)



def test_merging():  #164 (line in Coconut source)
    assert plain("foo1: foo\nfoo2: baz\nfoo1: buz") == {"foo1": "buz", "foo2": "baz"}  #165 (line in Coconut source)
    assert plain("foo1: foo\n<<:\n  foo1: buz\n  foo3: fuz") == {  #166 (line in Coconut source)
        "foo1": "foo", "foo3": "fuz"}  #167 (line in Coconut source)
    assert plain("m1: &m1\n  k1: 1\n  k2: 2\nm2: &m2\n  k1: 3\n  k3: 4\nm3:\n  <<: [*m1, *m2]\n  k2: 5")["m3"] == {  #169 (line in Coconut source)
        "k1": 1,  #170 (line in Coconut source)
        "k2": 5,  #171 (line in Coconut source)
        "k3": 4}  #172 (line in Coconut source)



def test_documents():  #176 (line in Coconut source)
    decoded = [  #177 (line in Coconut source)
        Y.decodeAllEither_(T.Any, text)  #178 (line in Coconut source)
        for text in ["", "# foo\n# bar", "foo: true", "--- 1\n--- 2", "1\n...\n---\n2"]]  #179 (line in Coconut source)
    assert decoded == [  #181 (line in Coconut source)
        Right([]), Right([]), Right([{"foo": True},]), Right([1, 2]), Right([1, 2])]  #182 (line in Coconut source)
    assert Y.decodeEither_(T.Any, "--- 1\n--- 2") == Left(Y.MultipleDocuments())  #184 (line in Coconut source)
    assert Y.decodeEither_(Y.Value, "# comment\n") == Right(Y.Null())  #185 (line in Coconut source)



def problem(tp: T.Any, document: _coconut.typing.Union[str, bytes]) -> str:  #188 (line in Coconut source)
    return str(  #188 (line in Coconut source)
        T.cast(Left, Y.decodeEither_(tp, document)).x)  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(problem)  #188 (line in Coconut source)


def test_errors():  #193 (line in Coconut source)
    assert problem(T.Any, "\tthis is 'not' valid :-)") == (  #194 (line in Coconut source)
        "YAML parse exception at line 0, column 0,\n"  #195 (line in Coconut source)
        + "while scanning for the next token:\nfound character that cannot start any token")  #196 (line in Coconut source)
    assert problem(T.Any, "a: 1\nb") == (  #198 (line in Coconut source)
        "YAML parse exception at line 2, column 0,\nwhile scanning a simple key:\ncould not find expected ':'")  #199 (line in Coconut source)
    assert problem(T.Any, "[1, 2") == (  #201 (line in Coconut source)
        "YAML parse exception at line 1, column 0,\nwhile parsing a flow sequence:\ndid not find expected ',' or ']'")  #202 (line in Coconut source)
    assert problem(T.Any, "a: b: c") == (  #204 (line in Coconut source)
        "YAML parse exception at line 0, column 4:\nmapping values are not allowed in this context")  #205 (line in Coconut source)
    assert problem(T.Any, "  - foo\n  - baz\nbuz").endswith(  #207 (line in Coconut source)
        "did not find expected <document start>")  #208 (line in Coconut source)
    assert problem(T.Any, "a: 'x") == (  #210 (line in Coconut source)
        "YAML parse exception at line 0, column 5,\nwhile scanning a quoted scalar:\nfound unexpected end of stream")  #211 (line in Coconut source)
    assert problem(T.Any, "a: %").endswith("found character that cannot start any token")  #213 (line in Coconut source)
    assert problem(T.Any, "a: \x01").endswith("control characters are not allowed")  #214 (line in Coconut source)
    assert (  #215 (line in Coconut source)
        problem(T.Any, b"a: 1\nb: \xff")  #216 (line in Coconut source)
        == "YAML parse exception at line 1, column 3:\ninvalid UTF-8 in the document")  #217 (line in Coconut source)
    assert (  #219 (line in Coconut source)
        problem(T.Any, "- a\n- {[1]: 2}")  #220 (line in Coconut source)
        == "Error in $[1]: Non-string keys are not supported")  #221 (line in Coconut source)
    assert problem(T.List[int], "- 1\n- x").startswith(  #223 (line in Coconut source)
        "Aeson exception:\nError in $[1]: parsing Int failed")  #224 (line in Coconut source)



def test_deep_nesting():  #228 (line in Coconut source)
    deep = "[" * 3000 + "]" * 3000  #229 (line in Coconut source)
    value = T.cast(Right, Y.decodeEither_(Y.Value, deep)).x  #230 (line in Coconut source)
    assert len(events_of(deep)) == 6004  #231 (line in Coconut source)
    assert unIO(runConduitRes((_coconut_op_U2e_U7c)(yieldMany(events_of(deep)), L.encodeWith(L.setWidth(nothing, L.defaultFormatOptions))))) == (  #232 (line in Coconut source)
        deep.encode() + b"\n")  #233 (line in Coconut source)
    assert len(list(objToEvents(Y.defaultStringStyle, value))) == 6000  #235 (line in Coconut source)


# Encoding:



def test_encode():  #241 (line in Coconut source)
    assert Y.encode({"foo": None}) == b"foo: null\n"  #242 (line in Coconut source)
    assert (  #243 (line in Coconut source)
        Y.encode({"foo": 4, "bar": 0.5, "baz": True}) == b"foo: 4\nbar: 0.5\nbaz: true\n")  #244 (line in Coconut source)
    assert Y.encode({"foo": "*"}) == b"foo: '*'\n"  #246 (line in Coconut source)
    assert (  #247 (line in Coconut source)
        Y.encode({"xs": [1, [2, 3], {"a": []}], "o": {}})  #248 (line in Coconut source)
        == b"xs:\n- 1\n- - 2\n  - 3\n- a: []\no: {}\n")  #249 (line in Coconut source)
    assert Y.encode(".") == b".\n"  #251 (line in Coconut source)
    assert Y.encode("") == b"''\n"  #252 (line in Coconut source)
    assert Y.encode("one\ntwo\n") == b"|\n  one\n  two\n"  #253 (line in Coconut source)
    assert Y.encode({"text": "one\n\n two"}) == b"text: |-\n  one\n\n   two\n"  #254 (line in Coconut source)
    assert (  #255 (line in Coconut source)
        Y.encode({"true": 1, "1.2": 2, "x": "123"}) == b"'true': 1\n'1.2': 2\nx: '123'\n")  #256 (line in Coconut source)
    assert Y.encode({"é": "😀\x07"}) == '"é": "😀\\a"\n'.replace('"é"', "é").encode()  #258 (line in Coconut source)



ROUND_TRIPS = [  #261 (line in Coconut source)
    'fo"o',  #262 (line in Coconut source)
    "fo'o",  #263 (line in Coconut source)
    "fo\\'o",  #264 (line in Coconut source)
    "fo: o",  #265 (line in Coconut source)
    "foo\nbar\nbaz\n",  #266 (line in Coconut source)
    "\nfoo",  #267 (line in Coconut source)
    "foo\n\n\n",  #268 (line in Coconut source)
    " leading",  #269 (line in Coconut source)
    "trailing ",  #270 (line in Coconut source)
    "trailing \n",  #271 (line in Coconut source)
    "tab\there",  #272 (line in Coconut source)
    "- not a list",  #273 (line in Coconut source)
    "# not a comment",  #274 (line in Coconut source)
    "x #y",  #275 (line in Coconut source)
    "---",  #276 (line in Coconut source)
    "--- x",  #277 (line in Coconut source)
    "...",  #278 (line in Coconut source)
    "&a",  #279 (line in Coconut source)
    "%x",  #280 (line in Coconut source)
    "@x",  #281 (line in Coconut source)
    "`x",  #282 (line in Coconut source)
    "[x",  #283 (line in Coconut source)
    "x]",  #284 (line in Coconut source)
    "?",  #285 (line in Coconut source)
    "? x",  #286 (line in Coconut source)
    "\x85\u2028\u2029\xa0\ufeff",  #287 (line in Coconut source)
    "a long line " * 20,  #288 (line in Coconut source)
    "two\nlong lines " * 20,  #289 (line in Coconut source)
    "y",  #290 (line in Coconut source)
    "On",  #291 (line in Coconut source)
    "12e3",  #292 (line in Coconut source)
    "+123",  #293 (line in Coconut source)
    "0x1f",  #294 (line in Coconut source)
    "null",  #295 (line in Coconut source)
    "~",  #296 (line in Coconut source)
    "",  #297 (line in Coconut source)
    "\r\n",  #298 (line in Coconut source)
    "<<"]  #299 (line in Coconut source)


@pytest.mark.parametrize("text", ROUND_TRIPS)  #303 (line in Coconut source)
def test_strings_round_trip(text: str):  #304 (line in Coconut source)
    values = [text, [text,], {text: text}, {"x": [text, {"y": text}]}]  #305 (line in Coconut source)
    assert [plain(Y.encode(value)) for value in values] == values  #306 (line in Coconut source)
    folded = Y.setStringStyle(lambda s: (L.NoTag(), L.Folded()), Y.defaultEncodeOptions)  #307 (line in Coconut source)
    quoted = Y.setStringStyle(lambda s: (L.NoTag(), L.SingleQuoted()), Y.defaultEncodeOptions)  #308 (line in Coconut source)
    doubled = Y.setStringStyle(  #309 (line in Coconut source)
        lambda s: (L.NoTag(), L.DoubleQuoted()), Y.defaultEncodeOptions)  #310 (line in Coconut source)
    assert (  #312 (line in Coconut source)
        [plain(Y.encodeWith(options, values)) for options in [folded, quoted, doubled]]  #313 (line in Coconut source)
        == [values,] * 3)  #314 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_strings_round_trip)  #303 (line in Coconut source)


def test_width():  #318 (line in Coconut source)
    words = {"text": "some words " * 12 + "end"}  #319 (line in Coconut source)
    assert Y.encode(words) == (  #320 (line in Coconut source)
        b"text: some words some words some words some words some words some words some words\n"  #321 (line in Coconut source)
        + b"  some words some words some words some words some words end\n")  #322 (line in Coconut source)
    wide = Y.setFormat(  #324 (line in Coconut source)
        Y.setWidth(nothing, Y.defaultFormatOptions), Y.defaultEncodeOptions)  #325 (line in Coconut source)
    assert Y.encodeWith(wide, words) == f"text: {words['text']}\n".encode()  #327 (line in Coconut source)



def test_files(tmp_path: T.Any):  #330 (line in Coconut source)
    path = str(tmp_path / "accenté.yaml")  #331 (line in Coconut source)
    unIO(Y.encodeFile(path, Server("localhost", 1)))  #332 (line in Coconut source)
    assert unIO(Y.decodeFileThrow(Server, path)) == Server("localhost", 1)  #333 (line in Coconut source)
    assert unIO(Y.decodeFile(int, path)) == nothing  #334 (line in Coconut source)
    missing = Y.InvalidYaml(Just(Y.YamlException("Yaml file not found: ./no.yaml")))  #335 (line in Coconut source)
    assert unIO(Y.decodeFileEither(Server, "./no.yaml")) == Left(missing)  #336 (line in Coconut source)
    assert raised(lambda: unIO(Y.decodeFileThrow(Server, "./no.yaml"))) == missing  #337 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_files)  #330 (line in Coconut source)


def test_warnings(tmp_path: T.Any):  #340 (line in Coconut source)
    @_coconut_tco  #341 (line in Coconut source)
    def warnings(name: str, text: str) -> T.Any:  #341 (line in Coconut source)
        (tmp_path / name).write_text(text)  #342 (line in Coconut source)
        return _coconut_tail_call_of(unIO)(Y.decodeFileWithWarnings(T.Any, str(tmp_path / name)))  #343 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(warnings, None, lambda: {"str": lambda: str, "T": lambda: T})  #341 (line in Coconut source)


    assert warnings("a", "foo: 23\nfoo: bar\n") == Right(  #345 (line in Coconut source)
        ([Y.DuplicateKey([Key("foo"),]),], {"foo": "bar"}))  #346 (line in Coconut source)
    assert warnings("b", "foo:\n  - 42\n  - bar: 23\n    bar: baz\n") == Right((  #348 (line in Coconut source)
        [Y.DuplicateKey([Key("foo"), Index(1), Key("bar")]),],  #349 (line in Coconut source)
        {"foo": [42, {"bar": "baz"}]}))  #350 (line in Coconut source)
    merged = "a: &ref\n  bar: 23\nb:\n  <<: *ref\n  bar: 42\n"  #352 (line in Coconut source)
    assert warnings("c", merged) == Right(([], {"a": {"bar": 23}, "b": {"bar": 42}}))  #353 (line in Coconut source)
    assert warnings("d", merged + "  bar: 65\n") == Right((  #354 (line in Coconut source)
        [Y.DuplicateKey([Key("b"), Key("bar")]),],  #355 (line in Coconut source)
        {"a": {"bar": 23}, "b": {"bar": 65}}))  #356 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_warnings)  #340 (line in Coconut source)


def test_include(tmp_path: T.Any):  #360 (line in Coconut source)
    (tmp_path / "sub").mkdir()  #361 (line in Coconut source)
    (tmp_path / "foo.yaml").write_text("foo: 23\nbar: !include sub/bar.yaml\nbaz: 42\n")  #362 (line in Coconut source)
    (tmp_path / "sub" / "bar.yaml").write_text("one: 1\ntwo: !include ../two.yaml\n")  #363 (line in Coconut source)
    (tmp_path / "two.yaml").write_text("2")  #364 (line in Coconut source)
    (tmp_path / "loop.yaml").write_text("x: !include loop2.yaml")  #365 (line in Coconut source)
    (tmp_path / "loop2.yaml").write_text("- !include loop.yaml")  #366 (line in Coconut source)
    assert unIO(Include.decodeFileEither(T.Any, str(tmp_path / "foo.yaml"))) == Right(  #367 (line in Coconut source)
        {"foo": 23, "bar": {"one": 1, "two": 2}, "baz": 42})  #368 (line in Coconut source)
    assert unIO(Include.decodeFile(T.Any, str(tmp_path / "two.yaml"))) == Just(2)  #370 (line in Coconut source)
    assert unIO(Include.decodeFileEither(T.Any, str(tmp_path / "loop.yaml"))) == Left(  #371 (line in Coconut source)
        Y.CyclicIncludes())  #372 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_include)  #360 (line in Coconut source)


def test_pretty():  #376 (line in Coconut source)
    value = {"b": None, "a": {"d": 1.5, "c": [True, "no"]}}  #377 (line in Coconut source)
    ordered = Pretty.setConfCompare(compare, Pretty.defConfig)  #378 (line in Coconut source)
    assert Pretty.encodePretty(Pretty.defConfig, value) == Y.encode(value)  #379 (line in Coconut source)
    assert (  #380 (line in Coconut source)
        Pretty.encodePretty(ordered, value)  #381 (line in Coconut source)
        == b"a:\n  c:\n  - true\n  - 'no'\n  d: 1.5\nb: null\n")  #382 (line in Coconut source)
    assert (  #384 (line in Coconut source)
        Pretty.encodePretty(Pretty.setConfDropNull(True, ordered), value)  #385 (line in Coconut source)
        == b"a:\n  c:\n  - true\n  - 'no'\n  d: 1.5\n")  #386 (line in Coconut source)



def test_builder():  #390 (line in Coconut source)
    document = B.mapping([  #391 (line in Coconut source)
        ("base", B.namedMapping("base", [("retries", B.toYaml(3)),])),  #392 (line in Coconut source)
        ("other", B.alias("base")),  #393 (line in Coconut source)
        B.pair("list", ["x", 1.5, None, Just(True), {"k": "v"}, [("a", 1),]])])  #394 (line in Coconut source)
    assert B.toByteString(document) == (  #396 (line in Coconut source)
        b"base: &base\n  retries: 3\nother: *base\n"  #397 (line in Coconut source)
        + b"list:\n- x\n- 1.5\n- null\n- true\n- k: v\n- a: 1\n")  #398 (line in Coconut source)
    keyed = B.mappingComplex(  #400 (line in Coconut source)
        [(B.mapping([B.pair("foo", 1), B.pair("bar", 2)]), B.bool(True)),])  #401 (line in Coconut source)
    assert B.toByteString(keyed) == b"? foo: 1\n  bar: 2\n: true\n"  #403 (line in Coconut source)
    assert str(raised(lambda: B.toYaml(object()))).startswith("no instance ToYaml object")  #404 (line in Coconut source)



def test_yamlQQ():  #407 (line in Coconut source)
    assert yamlQQ("""
        port: 3000
        hosts: [localhost]
    """) == Y.toJSON({"port": 3000, "hosts": ["localhost",]})  #411 (line in Coconut source)
    assert raised(lambda: yamlQQ("*x")) == Y.UnknownAlias("x")  #412 (line in Coconut source)


# Settings:



def test_environment():  #418 (line in Coconut source)
    env = {"PORT": "8080", "PASSWORD": "1234"}  #419 (line in Coconut source)
    value = Y.toJSON({  #420 (line in Coconut source)
            "port": "_env:PORT:3000",  #422 (line in Coconut source)
            "password": "_env:PASSWORD:secret",  #423 (line in Coconut source)
            "list": ["_env:HOME2:/root", "_env:X"]})  #424 (line in Coconut source)
    assert applyEnvValue(False, env, value) == Y.toJSON(  #427 (line in Coconut source)
        {"port": 8080, "password": "1234", "list": ["/root", None]})  #428 (line in Coconut source)
    assert applyEnvValue(True, env, value) == Y.toJSON(  #430 (line in Coconut source)
        {"port": 8080, "password": "1234", "list": [None, None]})  #431 (line in Coconut source)



def test_loadYamlSettings(tmp_path: T.Any, monkeypatch: T.Any):  #435 (line in Coconut source)
    (tmp_path / "local.yaml").write_text("name: local\nextra: {a: 1}\n")  #436 (line in Coconut source)
    (tmp_path / "main.yaml").write_text(  #437 (line in Coconut source)
        'name: main\nservers: [{host: h, port: "_env:TEST_YAML_PORT:1"}]\nextra: {a: 2, b: 3}\n')  #438 (line in Coconut source)
    paths = [str(tmp_path / "local.yaml"), str(tmp_path / "main.yaml")]  #440 (line in Coconut source)
    monkeypatch.setitem(os.environ, "TEST_YAML_PORT", "99")  #441 (line in Coconut source)
    usages = [ignoreEnv, useEnv, useCustomEnv({"TEST_YAML_PORT": "5"})]  #442 (line in Coconut source)
    loaded = [unIO(loadYamlSettings(Settings, paths, [], usage)) for usage in usages]  #443 (line in Coconut source)
    assert loaded == [Settings("local", [Server("h", port),]) for port in [1, 99, 5]]  #444 (line in Coconut source)
    assert (  #445 (line in Coconut source)
        unIO(loadYamlSettings(T.Any, paths, [{"extra": {"c": 4}},], ignoreEnv))["extra"]  #446 (line in Coconut source)
        == {"a": 1, "b": 3, "c": 4})  #447 (line in Coconut source)
    assert str(raised(lambda: unIO(loadYamlSettings(Settings, paths, [], requireCustomEnv({}))))).startswith(  #449 (line in Coconut source)
        "Could not convert to expected type: Error in $.servers[0].port")  #450 (line in Coconut source)
    assert str(raised(lambda: unIO(loadYamlSettings(Settings, ["no.yaml",], [], useEnv)))) == (  #452 (line in Coconut source)
        "Could not parse file as YAML: no.yaml\nYAML exception:\nYaml file not found: "  #453 (line in Coconut source)
        + os.path.realpath("no.yaml"))  #454 (line in Coconut source)


# Events:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_loadYamlSettings)  #435 (line in Coconut source)


def test_events():  #461 (line in Coconut source)
    document = "foo: &anchor !bar\n  - 'bin1'\n  - *anchor\nbaz: ! {}"  #462 (line in Coconut source)
    assert events_of(document) == [  #463 (line in Coconut source)
        L.EventStreamStart(),  #464 (line in Coconut source)
        L.EventDocumentStart(),  #465 (line in Coconut source)
        L.EventMappingStart(L.NoTag(), L.BlockMapping(), nothing),  #466 (line in Coconut source)
        L.EventScalar("foo", L.NoTag(), L.Plain(), nothing),  #467 (line in Coconut source)
        L.EventSequenceStart(L.UriTag("!bar"), L.BlockSequence(), Just("anchor")),  #468 (line in Coconut source)
        L.EventScalar("bin1", L.NoTag(), L.SingleQuoted(), nothing),  #469 (line in Coconut source)
        L.EventAlias("anchor"),  #470 (line in Coconut source)
        L.EventSequenceEnd(),  #471 (line in Coconut source)
        L.EventScalar("baz", L.NoTag(), L.Plain(), nothing),  #472 (line in Coconut source)
        L.EventMappingStart(L.UriTag("!"), L.FlowMapping(), nothing),  #473 (line in Coconut source)
        L.EventMappingEnd(),  #474 (line in Coconut source)
        L.EventMappingEnd(),  #475 (line in Coconut source)
        L.EventDocumentEnd(),  #476 (line in Coconut source)
        L.EventStreamEnd()]  #477 (line in Coconut source)



def test_marks():  #481 (line in Coconut source)
    marked = unIO(runConduitRes((_coconut_op_U2e_U7c)(L.decodeMarked("a:\n  - bc"), sinkList)))  #482 (line in Coconut source)
    places = [  #483 (line in Coconut source)
        (m.yamlEvent.text, m.yamlStartMark, m.yamlEndMark)  #484 (line in Coconut source)
        for m in marked  #485 (line in Coconut source)
        if (isinstance)(m.yamlEvent, L.EventScalar)]  #486 (line in Coconut source)
    assert places == [  #488 (line in Coconut source)
        ("a", L.YamlMark(0, 0, 0), L.YamlMark(1, 0, 1)),  #489 (line in Coconut source)
        ("bc", L.YamlMark(7, 1, 4), L.YamlMark(9, 1, 6))]  #490 (line in Coconut source)



def test_tag_directives():  #494 (line in Coconut source)
    assert [  #495 (line in Coconut source)
        event.tag  #496 (line in Coconut source)
        for event in events_of(  #497 (line in Coconut source)
            "%YAML 1.1\n%TAG !e! tag:example.com,2000:\n--- [!e!a%21b x, !<tag:x> y, !!int 3]")  #498 (line in Coconut source)
        if (isinstance)(event, L.EventScalar)  #500 (line in Coconut source)
        ] == [L.UriTag("tag:example.com,2000:a!b"), L.UriTag("tag:x"), L.IntTag()]  #501 (line in Coconut source)
    assert problem(T.Any, "!e!x y").endswith("found undefined tag handle")  #502 (line in Coconut source)
    assert problem(T.Any, "%YAML 2.0\n--- x").endswith(  #503 (line in Coconut source)
        "found incompatible YAML document")  #504 (line in Coconut source)



def test_restyled():  #508 (line in Coconut source)
    restyle = map(  #509 (line in Coconut source)
        lambda e: e._replace(style=L.DoubleQuoted()) if (isinstance)(e, L.EventScalar) else e)  #510 (line in Coconut source)
    assert (  #512 (line in Coconut source)
        unIO(runConduitRes((_coconut_op_U2e_U7c)((_coconut_op_U2e_U7c)(L.decode(b"greeting: 'hi'"), restyle), L.encode)))  #513 (line in Coconut source)
        == b'"greeting": "hi"\n')  #514 (line in Coconut source)



SAMPLE = [  #518 (line in Coconut source)
    L.EventMappingStart(L.NoTag(), L.BlockMapping(), Just("a")),  #519 (line in Coconut source)
    L.EventScalar("foo", L.UriTag("bar"), L.Plain(), Just("b")),  #520 (line in Coconut source)
    L.EventSequenceStart(L.UriTag("!baz"), L.FlowSequence(), Just("c")),  #521 (line in Coconut source)
    L.EventScalar("", L.NullTag(), L.Plain(), Just("d")),  #522 (line in Coconut source)
    L.EventSequenceEnd(),  #523 (line in Coconut source)
    L.EventMappingEnd()]  #524 (line in Coconut source)


def test_tag_rendering():  #528 (line in Coconut source)
    @_coconut_tco  #529 (line in Coconut source)
    def rendered(render: _coconut.typing.Callable[[L.Event], T.Any]) -> bytes:  #529 (line in Coconut source)
        return _coconut_tail_call_of(written)(  #529 (line in Coconut source)
            L.setTagRendering(render, L.defaultFormatOptions), SAMPLE)  #530 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(rendered, None, lambda: {"_coconut": lambda: _coconut, "L": lambda: L, "T": lambda: T, "bytes": lambda: bytes})  #529 (line in Coconut source)


    assert (  #533 (line in Coconut source)
        written(L.defaultFormatOptions, SAMPLE)  #534 (line in Coconut source)
        == b"&a\n&b !<bar> foo: &c [&d !!null '']\n")  #535 (line in Coconut source)
    assert rendered(L.renderAllTags) == b"&a\n&b !<bar> foo: &c !baz [&d !!null '']\n"  #537 (line in Coconut source)
    assert rendered(L.renderUriTags) == b"&a\n&b !<bar> foo: &c !baz [&d '']\n"  #538 (line in Coconut source)
    assert rendered(L.renderNoTags) == b"&a\n&b foo: &c [&d '']\n"  #539 (line in Coconut source)
    styles = [  #540 (line in Coconut source)
        L.DoubleQuoted(), L.SingleQuoted(), L.Literal(), L.Folded(), L.PlainNoTag()]  #541 (line in Coconut source)
    assert [written(L.defaultFormatOptions, [L.EventScalar("foo", L.StrTag(), style, nothing),]) for style in styles] == [  #543 (line in Coconut source)
        b'!!str "foo"\n',  #544 (line in Coconut source)
        b"!!str 'foo'\n",  #545 (line in Coconut source)
        b"!!str |-\n  foo\n",  #546 (line in Coconut source)
        b"!!str >-\n  foo\n",  #547 (line in Coconut source)
        b"foo\n"]  #548 (line in Coconut source)
    assert str(  #550 (line in Coconut source)
        raised(lambda: written(L.defaultFormatOptions, [L.EventSequenceEnd(),]))  #551 (line in Coconut source)
        ).startswith("expected SCALAR")  #552 (line in Coconut source)
