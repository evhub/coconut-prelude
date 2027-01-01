#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9a3cf05d

# Compiled with Coconut version 3.4.0-post_dev140
# This file was compiled from ../../prelude-source/tests/test_bencode.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Tests for Data.BEncode and Data.BEncode.Reader.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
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



from prelude.base.classes import pure  #5 (line in Coconut source)
from prelude.base.do_notation import do  #6 (line in Coconut source)
from prelude.base.types import Just  #7 (line in Coconut source)
from prelude.base.types import Left  #7 (line in Coconut source)
from prelude.base.types import nothing  #7 (line in Coconut source)
from prelude.base.types import Right  #7 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Data.BEncode")  # NOQA (all of it is tested)  #8 (line in Coconut source)
from prelude.Data.BEncode import *  # NOQA (all of it is tested)  #8 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (all of it is tested)  #8 (line in Coconut source)
_coconut_star_import_1 = _coconut_star_import(_coconut.globals(), "prelude.Data.BEncode.Reader")  # NOQA (all of it is tested)  #9 (line in Coconut source)
from prelude.Data.BEncode.Reader import *  # NOQA (all of it is tested)  #9 (line in Coconut source)
_coconut_star_import_1.finish()  # NOQA (all of it is tested)  #9 (line in Coconut source)


_pairs = [  #12 (line in Coconut source)
    (b"i42e", BInt(42)),  #13 (line in Coconut source)
    (b"i0e", BInt(0)),  #14 (line in Coconut source)
    (b"i-42e", BInt(-42)),  #15 (line in Coconut source)
    (b"3:foo", BString(b"foo")),  #16 (line in Coconut source)
    (b"0:", BString(b"")),  #17 (line in Coconut source)
    ("5:caf\u00e9".encode(), BString("caf\u00e9".encode())),  #18 (line in Coconut source)
    (b"li1ei2ei3ee", BList([BInt(1), BInt(2), BInt(3)])),  #19 (line in Coconut source)
    (b"lli1eei1ee", BList([BList([BInt(1),]), BInt(1)])),  #20 (line in Coconut source)
    (b"le", BList([])),  #21 (line in Coconut source)
    (b"de", BDict({})),  #22 (line in Coconut source)
    (b"d3:baz3:moo3:foo3:bare", BDict({"foo": BString(b"bar"), "baz": BString(b"moo")})), (  #23 (line in Coconut source)
        b"l5:helloi42eli-1ei0ei1ei2ei3e4:fouree",  #25 (line in Coconut source)
        BList([  #26 (line in Coconut source)
            BString(b"hello"),  #27 (line in Coconut source)
            BInt(42),  #28 (line in Coconut source)
            BList([*map(BInt, range(-1, 4)), BString(b"four")])]))]  #29 (line in Coconut source)


def test_pack() -> None:  #35 (line in Coconut source)
    assert [bPack(x) for _, x in _pairs] == [s for s, _ in _pairs]  #36 (line in Coconut source)
    assert bShow(BInt(3))("!") == "i3e!"  #37 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_pack)  #35 (line in Coconut source)


def test_read() -> None:  #40 (line in Coconut source)
    assert [bRead(s) for s, _ in _pairs] == [Just(x) for _, x in _pairs]  #41 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_read)  #40 (line in Coconut source)


def test_bad_input() -> None:  #44 (line in Coconut source)
    bad = [b"", b"i42", b"5:abc", b"x", b"d3:foo1:a3:bar1:be", b"li1e", b"ie", b"d1:ae"]  #45 (line in Coconut source)
    assert [bRead(s) for s in bad] == [nothing,] * len(bad)  #46 (line in Coconut source)
    # as in Haskell, whatever is after the value is ignored
    assert bRead(b"i1ei2e") == Just(BInt(1))  #48 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_bad_input)  #44 (line in Coconut source)


def test_binary_keys() -> None:  #51 (line in Coconut source)
    value = BDict({"\xff": BInt(1)})  #52 (line in Coconut source)
    assert bPack(value) == b"d1:\xffi1ee" and bRead(bPack(value)) == Just(value)  #53 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_binary_keys)  #51 (line in Coconut source)


_example = BDict(  #56 (line in Coconut source)
    {"baz": BInt(1), "foo": BString(b"bar"), "xs": BList([BInt(1), BInt(2)])})  #57 (line in Coconut source)


@do  #61 (line in Coconut source)
@_coconut_lazy_annotated  #62 (line in Coconut source)
async def reader() -> BReader[object]:  #62 (line in Coconut source)
    baz = await dict_("baz", bint)  #63 (line in Coconut source)
    foo = await dict_("foo", bstring)  #64 (line in Coconut source)
    missing = await optional(dict_("optionalKey", bint))  #65 (line in Coconut source)
    xs = await dict_("xs", list_(bint))  #66 (line in Coconut source)
    return pure((foo, baz, missing, xs))  #67 (line in Coconut source)



def test_reader() -> None:  #70 (line in Coconut source)
    assert runBReader(reader(), _example) == Right(("bar", 1, nothing, [1, 2]))  #71 (line in Coconut source)
    assert runBReader(list_(bint), BList([])) == Right([])  #72 (line in Coconut source)
    assert runBReader(bint.__alt__(bstring), BString(b"a")) == Right("a")  #73 (line in Coconut source)
    assert runBReader(bbytestring, BString(b"a")) == Right(b"a")  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_reader)  #70 (line in Coconut source)


def test_reader_errors() -> None:  #77 (line in Coconut source)
    assert [  #78 (line in Coconut source)
        runBReader(bint, BString(b"a")),  #79 (line in Coconut source)
        runBReader(bstring, BInt(1)),  #80 (line in Coconut source)
        runBReader(dict_("a", bint), _example),  #81 (line in Coconut source)
        runBReader(dict_("a", bint), BInt(1)),  #82 (line in Coconut source)
        runBReader(list_(bint), BInt(1)),  #83 (line in Coconut source)
        runBReader(list_(bint), BList([BInt(1), BList([])]))  #84 (line in Coconut source)
        ] == [  #85 (line in Coconut source)
        Left('Expected BInt, found: BString "a"'),  #86 (line in Coconut source)
        Left("Expected BString, found: BInt 1"),  #87 (line in Coconut source)
        Left("Name not found in dictionary: a"),  #88 (line in Coconut source)
        Left("Not a dictionary: BInt 1"),  #89 (line in Coconut source)
        Left("Not a list: BInt 1"),  #90 (line in Coconut source)
        Left("Expected BInt, found: BList []")]  #91 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_reader_errors)  #77 (line in Coconut source)
