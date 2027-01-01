#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd6491de2

# Compiled with Coconut version 3.4.0-post_dev140
# This file was compiled from ../../prelude-source/tests/email_examples.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""E-mail addresses, whether they're valid, and a part of what's wrong, from email-validate's tests."""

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



EXAMPLES: _coconut.typing.Sequence[((_coconut.typing.Tuple[bytes, bool, _coconut.typing.Optional[str]]))] = [  #3 (line in Coconut source)
    (b'first.last@example.com', True, None),  #4 (line in Coconut source)
    (b'first.last@example.com.', True, None),  #5 (line in Coconut source)
    (b'local@exam_ple.com', False, None), (  #6 (line in Coconut source)
        b'1234567890123456789012345678901234567890123456789012345678901234@example.com',  #8 (line in Coconut source)
        True,  #9 (line in Coconut source)
        None),  #10 (line in Coconut source)
    (b'"first last"@example.com', True, None),  #12 (line in Coconut source)
    (b'"first\\"last"@example.com', True, None),  #13 (line in Coconut source)
    (b'first\\@last@example.com', False, None),  #14 (line in Coconut source)
    (b'"first@last"@example.com', True, None),  #15 (line in Coconut source)
    (b'"first\\\\last"@example.com', True, None),  #16 (line in Coconut source)
    (b'first.last@[12.34.56.78]', True, None),  #17 (line in Coconut source)
    (b'first.last@[IPv6:::12.34.56.78]', True, None),  #18 (line in Coconut source)
    (b'first.last@[IPv6:1111:2222:3333::4444:12.34.56.78]', True, None),  #19 (line in Coconut source)
    (b'first.last@[IPv6:1111:2222:3333:4444:5555:6666:12.34.56.78]', True, None),  #20 (line in Coconut source)
    (b'first.last@[IPv6:::1111:2222:3333:4444:5555:6666]', True, None),  #21 (line in Coconut source)
    (b'first.last@[IPv6:1111:2222:3333::4444:5555:6666]', True, None),  #22 (line in Coconut source)
    (b'first.last@[IPv6:1111:2222:3333:4444:5555:6666::]', True, None),  #23 (line in Coconut source)
    (b'first.last@[IPv6:1111:2222:3333:4444:5555:6666:7777:8888]', True, None), (  #24 (line in Coconut source)
        b'first.last@x23456789012345678901234567890123456789012345678901234567890123.example.com',  #26 (line in Coconut source)
        True,  #27 (line in Coconut source)
        None),  #28 (line in Coconut source)
    (b'first.last@1xample.com', True, None),  #30 (line in Coconut source)
    (b'first.last@123.example.com', True, None),  #31 (line in Coconut source)
    (b'first.last', False, 'at sign'),  #32 (line in Coconut source)
    (b'.first.last@example.com', False, None),  #33 (line in Coconut source)
    (b'first.last.@example.com', False, None),  #34 (line in Coconut source)
    (b'first..last@example.com', False, None),  #35 (line in Coconut source)
    (b'"first"last"@example.com', False, None),  #36 (line in Coconut source)
    (b'"first\\last"@example.com', True, None),  #37 (line in Coconut source)
    (b'"""@example.com', False, None),  #38 (line in Coconut source)
    (b'"\\"@example.com', False, None),  #39 (line in Coconut source)
    (b'first\\\\@last@example.com', False, None),  #40 (line in Coconut source)
    (b'first.last@', False, None),  #41 (line in Coconut source)
    (b'"Abc\\@def"@example.com', True, None),  #42 (line in Coconut source)
    (b'"Fred\\ Bloggs"@example.com', True, None),  #43 (line in Coconut source)
    (b'"Joe.\\\\Blow"@example.com', True, None),  #44 (line in Coconut source)
    (b'"Abc@def"@example.com', True, None),  #45 (line in Coconut source)
    (b'"Fred Bloggs"@example.com', True, None),  #46 (line in Coconut source)
    (b'user+mailbox@example.com', True, None),  #47 (line in Coconut source)
    (b'customer/department=shipping@example.com', True, None),  #48 (line in Coconut source)
    (b'$A12345@example.com', True, None),  #49 (line in Coconut source)
    (b'!def!xyz%abc@example.com', True, None),  #50 (line in Coconut source)
    (b'_somename@example.com', True, None),  #51 (line in Coconut source)
    (b'dclo@us.ibm.com', True, None),  #52 (line in Coconut source)
    (b'abc\\@def@example.com', False, None),  #53 (line in Coconut source)
    (b'abc\\\\@example.com', False, None),  #54 (line in Coconut source)
    (b'peter.piper@example.com', True, None),  #55 (line in Coconut source)
    (b'Doug\\ \\"Ace\\"\\ Lovell@example.com', False, None),  #56 (line in Coconut source)
    (b'"Doug \\"Ace\\" L."@example.com', True, None),  #57 (line in Coconut source)
    (b'abc@def@example.com', False, None),  #58 (line in Coconut source)
    (b'abc\\\\@def@example.com', False, None),  #59 (line in Coconut source)
    (b'abc\\@example.com', False, None),  #60 (line in Coconut source)
    (b'@example.com', False, None),  #61 (line in Coconut source)
    (b'doug@', False, None),  #62 (line in Coconut source)
    (b'"qu@example.com', False, None),  #63 (line in Coconut source)
    (b'ote"@example.com', False, None),  #64 (line in Coconut source)
    (b'.dot@example.com', False, None),  #65 (line in Coconut source)
    (b'dot.@example.com', False, None),  #66 (line in Coconut source)
    (b'two..dot@example.com', False, None),  #67 (line in Coconut source)
    (b'"Doug "Ace" L."@example.com', False, None),  #68 (line in Coconut source)
    (b'Doug\\ \\"Ace\\"\\ L\\.@example.com', False, None),  #69 (line in Coconut source)
    (b'hello world@example.com', False, None),  #70 (line in Coconut source)
    (b'gatsby@f.sc.ot.t.f.i.tzg.era.l.d.', True, None),  #71 (line in Coconut source)
    (b'test@example.com', True, None),  #72 (line in Coconut source)
    (b'TEST@example.com', True, None),  #73 (line in Coconut source)
    (b'1234567890@example.com', True, None),  #74 (line in Coconut source)
    (b'test+test@example.com', True, None),  #75 (line in Coconut source)
    (b'test-test@example.com', True, None),  #76 (line in Coconut source)
    (b't*est@example.com', True, None),  #77 (line in Coconut source)
    (b'+1~1+@example.com', True, None),  #78 (line in Coconut source)
    (b'{_test_}@example.com', True, None),  #79 (line in Coconut source)
    (b'"[[ test ]]"@example.com', True, None),  #80 (line in Coconut source)
    (b'test.test@example.com', True, None),  #81 (line in Coconut source)
    (b'"test.test"@example.com', True, None),  #82 (line in Coconut source)
    (b'test."test"@example.com', True, None),  #83 (line in Coconut source)
    (b'"test@test"@example.com', True, None),  #84 (line in Coconut source)
    (b'test@123.123.123.x123', True, None),  #85 (line in Coconut source)
    (b'test@[123.123.123.123]', True, None),  #86 (line in Coconut source)
    (b'test@example.example.com', True, None),  #87 (line in Coconut source)
    (b'test@example.example.example.com', True, None),  #88 (line in Coconut source)
    (b'test.example.com', False, None),  #89 (line in Coconut source)
    (b'test.@example.com', False, None),  #90 (line in Coconut source)
    (b'test..test@example.com', False, None),  #91 (line in Coconut source)
    (b'.test@example.com', False, None),  #92 (line in Coconut source)
    (b'test@test@example.com', False, None),  #93 (line in Coconut source)
    (b'test@@example.com', False, None),  #94 (line in Coconut source)
    (b'-- test --@example.com', False, None),  #95 (line in Coconut source)
    (b'[test]@example.com', False, None),  #96 (line in Coconut source)
    (b'"test\\test"@example.com', True, None),  #97 (line in Coconut source)
    (b'"test"test"@example.com', False, None),  #98 (line in Coconut source)
    (b'()[]\\;:,><@example.com', False, None),  #99 (line in Coconut source)
    (b'test@.', False, None),  #100 (line in Coconut source)
    (b'test@example.', True, None),  #101 (line in Coconut source)
    (b'test@.org', False, None),  #102 (line in Coconut source)
    (b'test@[123.123.123.123', False, None),  #103 (line in Coconut source)
    (b'test@123.123.123.123]', False, None),  #104 (line in Coconut source)
    (b'NotAnEmail', False, None),  #105 (line in Coconut source)
    (b'@NotAnEmail', False, None),  #106 (line in Coconut source)
    (b'"test\\\\blah"@example.com', True, None),  #107 (line in Coconut source)
    (b'"test\\blah"@example.com', True, None),  #108 (line in Coconut source)
    (b'"test\\\rblah"@example.com', True, None),  #109 (line in Coconut source)
    (b'"test\rblah"@example.com', False, None),  #110 (line in Coconut source)
    (b'"test\\"blah"@example.com', True, None),  #111 (line in Coconut source)
    (b'"test"blah"@example.com', False, None),  #112 (line in Coconut source)
    (b'customer/department@example.com', True, None),  #113 (line in Coconut source)
    (b'_Yosemite.Sam@example.com', True, None),  #114 (line in Coconut source)
    (b'~@example.com', True, None),  #115 (line in Coconut source)
    (b'.wooly@example.com', False, None),  #116 (line in Coconut source)
    (b'wo..oly@example.com', False, None),  #117 (line in Coconut source)
    (b'pootietang.@example.com', False, None),  #118 (line in Coconut source)
    (b'.@example.com', False, None),  #119 (line in Coconut source)
    (b'"Austin@Powers"@example.com', True, None),  #120 (line in Coconut source)
    (b'Ima.Fool@example.com', True, None),  #121 (line in Coconut source)
    (b'"Ima.Fool"@example.com', True, None),  #122 (line in Coconut source)
    (b'"Ima Fool"@example.com', True, None),  #123 (line in Coconut source)
    (b'Ima Fool@example.com', False, None),  #124 (line in Coconut source)
    (b'phil.h\\@\\@ck@haacked.com', False, None),  #125 (line in Coconut source)
    (b'"first"."last"@example.com', True, None),  #126 (line in Coconut source)
    (b'"first".middle."last"@example.com', True, None),  #127 (line in Coconut source)
    (b'"first\\\\"last"@example.com', False, None),  #128 (line in Coconut source)
    (b'"first".last@example.com', True, None),  #129 (line in Coconut source)
    (b'first."last"@example.com', True, None),  #130 (line in Coconut source)
    (b'"first"."middle"."last"@example.com', True, None),  #131 (line in Coconut source)
    (b'"first.middle"."last"@example.com', True, None),  #132 (line in Coconut source)
    (b'"first.middle.last"@example.com', True, None),  #133 (line in Coconut source)
    (b'"first..last"@example.com', True, None),  #134 (line in Coconut source)
    (b'foo@[\\1.2.3.4]', False, None),  #135 (line in Coconut source)
    (b'"first\\\\\\"last"@example.com', True, None),  #136 (line in Coconut source)
    (b'first."mid\\dle"."last"@example.com', True, None),  #137 (line in Coconut source)
    (b'Test.\r\n Folding.\r\n Whitespace@example.com', True, None),  #138 (line in Coconut source)
    (b'first\\last@example.com', False, None),  #139 (line in Coconut source)
    (b'Abc\\@def@example.com', False, None),  #140 (line in Coconut source)
    (b'Fred\\ Bloggs@example.com', False, None),  #141 (line in Coconut source)
    (b'Joe.\\\\Blow@example.com', False, None),  #142 (line in Coconut source)
    (b'"test\\\r\n blah"@example.com', False, None),  #143 (line in Coconut source)
    (b'"test\r\n blah"@example.com', True, None),  #144 (line in Coconut source)
    (b'{^c\\@**Dog^}@cartoon.com', False, None),  #145 (line in Coconut source)
    (b'(foo)cal(bar)@(baz)iamcal.com(quux)', True, None),  #146 (line in Coconut source)
    (b'cal@iamcal(woo).(yay)com', True, None),  #147 (line in Coconut source)
    (b'cal(woo(yay)hoopla)@iamcal.com', True, None),  #148 (line in Coconut source)
    (b'cal(foo\\@bar)@iamcal.com', True, None),  #149 (line in Coconut source)
    (b'cal(foo\\)bar)@iamcal.com', True, None),  #150 (line in Coconut source)
    (b'cal(foo(bar)@iamcal.com', False, None),  #151 (line in Coconut source)
    (b'cal(foo)bar)@iamcal.com', False, None),  #152 (line in Coconut source)
    (b'cal(foo\\)@iamcal.com', False, None),  #153 (line in Coconut source)
    (b'first().last@example.com', True, None),  #154 (line in Coconut source)
    (b'first.(\r\n middle\r\n )last@example.com', True, None), (  #155 (line in Coconut source)
        b'first(12345678901234567890123456789012345678901234567890)last@(1234567890123456789012345678901234567890123456789012345678901234567890123456789012345678901234567890123456789012345678901234567890123456789012345678901234567890123456789012345678901234567890123456789012345678901234567890123456789012345678901234567890)example.com',  #157 (line in Coconut source)
        False,  #158 (line in Coconut source)
        None), (  #159 (line in Coconut source)
        b'first(Welcome to\r\n the ("wonderful" (!)) world\r\n of email)@example.com',  #162 (line in Coconut source)
        True,  #163 (line in Coconut source)
        None),  #164 (line in Coconut source)
    (b'pete(his account)@silly.test(his host)', True, None),  #166 (line in Coconut source)
    (b"c@(Chris's host.)public.example", True, None),  #167 (line in Coconut source)
    (b'jdoe@machine(comment).  example', True, None),  #168 (line in Coconut source)
    (b'1234   @   local(blah)  .machine .example', True, None),  #169 (line in Coconut source)
    (b'first(middle)last@example.com', False, None),  #170 (line in Coconut source)
    (b'first(abc.def).last@example.com', True, None),  #171 (line in Coconut source)
    (b'first(a"bc.def).last@example.com', True, None),  #172 (line in Coconut source)
    (b'first.(")middle.last(")@example.com', True, None), (  #173 (line in Coconut source)
        b'first(abc("def".ghi).mno)middle(abc("def".ghi).mno).last@(abc("def".ghi).mno)example(abc("def".ghi).mno).(abc("def".ghi).mno)com(abc("def".ghi).mno)',  #175 (line in Coconut source)
        False,  #176 (line in Coconut source)
        None),  #177 (line in Coconut source)
    (b'first(abc\\(def)@example.com', True, None), (  #179 (line in Coconut source)
        b'first.last@x(1234567890123456789012345678901234567890123456789012345678901234567890).com',  #181 (line in Coconut source)
        True,  #182 (line in Coconut source)
        None),  #183 (line in Coconut source)
    (b'a(a(b(c)d(e(f))g)h(i)j)@example.com', True, None),  #185 (line in Coconut source)
    (b'a(a(b(c)d(e(f))g)(h(i)j)@example.com', False, None),  #186 (line in Coconut source)
    (b'name.lastname@domain.com', True, None),  #187 (line in Coconut source)
    (b'.@', False, None),  #188 (line in Coconut source)
    (b'@bar.com', False, None),  #189 (line in Coconut source)
    (b'@@bar.com', False, None),  #190 (line in Coconut source)
    (b'a@bar.com', True, None),  #191 (line in Coconut source)
    (b'aaa.com', False, None),  #192 (line in Coconut source)
    (b'aaa@.com', False, None),  #193 (line in Coconut source)
    (b'aaa@.123', False, None),  #194 (line in Coconut source)
    (b'aaa@[123.123.123.123]', True, None),  #195 (line in Coconut source)
    (b'aaa@[123.123.123.123]a', False, None),  #196 (line in Coconut source)
    (b'a@bar.com.', True, None),  #197 (line in Coconut source)
    (b'a-b@bar.com', True, None),  #198 (line in Coconut source)
    (b'+@b.c', True, None),  #199 (line in Coconut source)
    (b'+@b.com', True, None),  #200 (line in Coconut source)
    (b'-@..com', False, None),  #201 (line in Coconut source)
    (b'-@a..com', False, None),  #202 (line in Coconut source)
    (b'a@b.co-foo.uk', True, None),  #203 (line in Coconut source)
    (b'"hello my name is"@stutter.com', True, None),  #204 (line in Coconut source)
    (b'"Test \\"Fail\\" Ing"@example.com', True, None),  #205 (line in Coconut source)
    (b'valid@special.museum', True, None),  #206 (line in Coconut source)
    (b'shaitan@my-domain.thisisminekthx', True, None),  #207 (line in Coconut source)
    (b'test@...........com', False, None),  #208 (line in Coconut source)
    (b'"Joe\\\\Blow"@example.com', True, None),  #209 (line in Coconut source)
    (b'Invalid \\\n Folding \\\n Whitespace@example.com', False, None),  #210 (line in Coconut source)
    (b'HM2Kinsists@(that comments are allowed)this.is.ok', True, None),  #211 (line in Coconut source)
    (b'user%uucp!path@somehost.edu', True, None),  #212 (line in Coconut source)
    (b'"first(last)"@example.com', True, None), (  #213 (line in Coconut source)
        b' \r\n (\r\n x \r\n ) \r\n first\r\n ( \r\n x\r\n ) \r\n .\r\n ( \r\n x) \r\n last \r\n (  x \r\n ) \r\n @example.com',  #215 (line in Coconut source)
        True,  #216 (line in Coconut source)
        None),  #217 (line in Coconut source)
    (b'test.\r\n \r\n obs@syntax.com', True, None),  #219 (line in Coconut source)
    (b'test. \r\n \r\n obs@syntax.com', True, None),  #220 (line in Coconut source)
    (b'test.\r\n\r\n obs@syntax.com', False, None),  #221 (line in Coconut source)
    (b'"null \\\x00"@char.com', True, None),  #222 (line in Coconut source)
    (b'"null \x00"@char.com', False, None),  #223 (line in Coconut source)
    (b'a@b', True, None),  #224 (line in Coconut source)
    (b'a@bar', True, None),  #225 (line in Coconut source)
    (b'invalid@special.museum-', False, None),  #226 (line in Coconut source)
    (b'a@-b.com', False, None),  #227 (line in Coconut source)
    (b'a@b-.com', False, None), (  #228 (line in Coconut source)
        b'x@x23456789.x23456789.x23456789.x23456789.x23456789.x23456789.x23456789.x23456789.x23456789.x23456789.x23456789.x23456789.x23456789.x23456789.x23456789.x23456789.x23456789.x23456789.x23456789.x23456789.x23456789.x23456789.x23456789.x23456789.x23456789.x23456',  #230 (line in Coconut source)
        False,  #231 (line in Coconut source)
        None), (  #232 (line in Coconut source)
        b'test@123456789012345678901234567890123456789012345678901234567890123456789012345678901234567890123456789012345678901234567890123456789012345678901234567890123456789012345678901234567890123456789012345678901234567890123456789012345678901234567890123456789012.com',  #235 (line in Coconut source)
        False,  #236 (line in Coconut source)
        None), (  #237 (line in Coconut source)
        b'123456789012345678901234567890123456789012345678901234567890@12345678901234567890123456789012345678901234567890123456789.12345678901234567890123456789012345678901234567890123456789.12345678901234567890123456789012345678901234567890123456789.1234.example.com',  #240 (line in Coconut source)
        False,  #241 (line in Coconut source)
        None), (  #242 (line in Coconut source)
        b'123456789012345678901234567890123456789012345678901234567890@12345678901234567890123456789012345678901234567890123456789.12345678901234567890123456789012345678901234567890123456789.12345678901234567890123456789012345678901234567890123456789.123.example.com',  #245 (line in Coconut source)
        False,  #246 (line in Coconut source)
        None), (  #247 (line in Coconut source)
        b'123456789012345678901234567890123456789012345678901234567890@12345678901234567890123456789012345678901234567890123456789.12345678901234567890123456789012345678901234567890123456789.12345678901234567890123456789012345678901234567890123456789.12.example.com',  #250 (line in Coconut source)
        False,  #251 (line in Coconut source)
        None), (  #252 (line in Coconut source)
        b'123456789012345678901234567890123456789012345678901234567890@12345678901234567890123456789012345678901234567890123456789.12345678901234567890123456789012345678901234567890123456789.12345678901234567890123456789012345678901234567890123456789.1.example.com',  #255 (line in Coconut source)
        True,  #256 (line in Coconut source)
        None), (  #257 (line in Coconut source)
        b'first.last@x234567890123456789012345678901234567890123456789012345678901234.example.com',  #260 (line in Coconut source)
        False,  #261 (line in Coconut source)
        None),  #262 (line in Coconut source)
    (b'first.last@e.-xample.com', False, None),  #264 (line in Coconut source)
    (b'first.last@exampl-.e.com', False, None)]  #265 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #3 (line in Coconut source)
